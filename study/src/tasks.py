"""Prompts, answer extraction and ground-truth scoring for the four benchmarks.

Scoring is fixed before any run and is the same for every method:
  GSM8K     numeric match of the final answer
  HotpotQA  exact match after SQuAD-style normalisation (F1 also kept)
  MMLU      option letter match
  HumanEval the official unit tests run in a subprocess with a time limit (pass@1)
"""
from __future__ import annotations

import ast
import collections
import json
import os
import pathlib
import re
import string
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATASETS = ["gsm8k", "hotpotqa", "mmlu", "humaneval"]


def load(name):
    return [json.loads(l) for l in open(ROOT / "data" / f"{name}.jsonl", encoding="utf8")]


# ---------------------------------------------------------------- prompts
def task_text(ds, it):
    if ds == "gsm8k":
        return it["question"]
    if ds == "mmlu":
        opts = "\n".join(f"{l}. {c}" for l, c in zip("ABCD", it["choices"]))
        return f"{it['question']}\n\n{opts}"
    if ds == "hotpotqa":
        ctx = "\n".join(f"[{t}] {s}" for t, s in it["context"])
        return f"Context paragraphs:\n{ctx}\n\nQuestion: {it['question']}"
    if ds == "humaneval":
        return f"Complete this Python function.\n\n```python\n{it['prompt']}```"
    raise ValueError(ds)


FORMAT = {
    "gsm8k": "End with a line of the form 'Final answer: <number>'.",
    "mmlu": "End with a line of the form 'Final answer: <letter>' where the letter is A, B, C or D.",
    "hotpotqa": "End with a line of the form 'Final answer: <short answer>'. The short answer is a few words "
                "(an entity, a date, a number, or yes/no), not a sentence.",
    "humaneval": "Return the complete function (signature and body) in one ```python code block.",
}


def direct_msgs(ds, it):
    return [{"role": "user", "content": f"{task_text(ds, it)}\n\nGive only the answer, with no explanation. {FORMAT[ds]}"}]


def cot_msgs(ds, it):
    return [{"role": "user", "content": f"{task_text(ds, it)}\n\nThink step by step, then give the answer. {FORMAT[ds]}"}]


def review_msgs(ds, it, candidate):
    return [{"role": "user", "content":
             f"You are reviewing another assistant's solution.\n\nTask:\n{task_text(ds, it)}\n\n"
             f"Proposed solution:\n{candidate}\n\n"
             "Check the solution carefully. On the first line write exactly 'VERDICT: CORRECT' or "
             "'VERDICT: INCORRECT'. If it is incorrect, explain the error briefly and give a corrected "
             f"solution. {FORMAT[ds]}"}]


def retry_msgs(ds, it, previous):
    return [{"role": "user", "content":
             f"{task_text(ds, it)}\n\nAn earlier attempt at this task was flagged as possibly wrong:\n"
             f"---\n{previous}\n---\nSolve the task again from scratch, checking each step. {FORMAT[ds]}"}]


def debate_msgs(ds, it, own, other):
    return [{"role": "user", "content":
             f"{task_text(ds, it)}\n\nYour earlier solution:\n{own}\n\nAnother agent's solution:\n{other}\n\n"
             "Consider both solutions critically. Then give your updated answer, keeping yours if you are "
             f"confident it is right. {FORMAT[ds]}"}]


# ---------------------------------------------------------------- extraction
def _final_line(text):
    m = re.findall(r"final answer\s*[:：]\s*(.+)", text, flags=re.I)
    return m[-1].strip().strip("*").strip() if m else None


def extract(ds, text, it=None):
    """Normalised answer string, or None if nothing could be extracted."""
    if not text:
        return None
    if ds == "gsm8k":
        s = _final_line(text) or text
        nums = re.findall(r"-?\d[\d,]*\.?\d*", s.replace("$", ""))
        if not nums:
            return None
        n = nums[-1 if s is text else 0].replace(",", "").rstrip(".")
        try:
            v = float(n)
            return str(int(v)) if v == int(v) else str(v)
        except ValueError:
            return None
    if ds == "mmlu":
        s = _final_line(text)
        m = re.search(r"\b([ABCD])\b", s or "") or re.findall(r"\b([ABCD])\b[.)]?", text[-200:])
        if isinstance(m, list):
            return m[-1] if m else None
        return m.group(1) if m else None
    if ds == "hotpotqa":
        s = _final_line(text)
        if s is None:
            lines = [l for l in text.strip().splitlines() if l.strip()]
            s = lines[-1] if lines else ""
        return normalize(s) or None
    if ds == "humaneval":
        return extract_code(text, it)
    raise ValueError(ds)


def extract_code(text, it):
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.S)
    code = max(blocks, key=len) if blocks else text
    if f"def {it['entry_point']}" not in code:
        code = it["prompt"] + code  # model returned only the body
    else:
        # keep the imports from the prompt in case the model dropped them
        imports = "\n".join(l for l in it["prompt"].splitlines() if l.startswith(("import ", "from ")))
        code = imports + "\n" + code
    return code


def normalize(s):
    s = s.lower()
    s = "".join(ch for ch in s if ch not in set(string.punctuation))
    s = re.sub(r"\b(a|an|the)\b", " ", s)
    return " ".join(s.split())


def f1(pred, gold):
    p, g = normalize(pred or "").split(), normalize(gold).split()
    common = collections.Counter(p) & collections.Counter(g)
    k = sum(common.values())
    if k == 0:
        return 0.0
    pr, rc = k / len(p), k / len(g)
    return 2 * pr * rc / (pr + rc)


# ---------------------------------------------------------------- scoring
def _run(code, timeout=10):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "prog.py"
        f.write_text(code, encoding="utf8")
        try:
            r = subprocess.run([sys.executable, "-I", str(f)], cwd=d, capture_output=True, text=True,
                               timeout=timeout, env={"PYTHONHASHSEED": "0", "SYSTEMROOT": os.environ.get("SYSTEMROOT", "")})
            return r.returncode, r.stdout
        except subprocess.TimeoutExpired:
            return -1, ""


def score(ds, it, ans):
    """1 if the extracted answer is correct against the ground truth, else 0."""
    if ans is None:
        return 0
    if ds == "gsm8k":
        try:
            return int(abs(float(ans) - float(it["answer"])) < 1e-6)
        except ValueError:
            return 0
    if ds == "mmlu":
        return int(ans == it["answer"])
    if ds == "hotpotqa":
        return int(ans == normalize(it["answer"]))
    if ds == "humaneval":
        rc, _ = _run(f"{ans}\n\n{it['test']}\n\ncheck({it['entry_point']})\n")
        return int(rc == 0)
    raise ValueError(ds)


# ---------------------------------------------------------------- agreement keys
def signature(ds, it, ans):
    """Key used to group answers for self-consistency voting.

    For HumanEval, two programs agree when they print the same outputs on the
    example calls written in the prompt's docstring (public inputs only; the
    hidden unit tests are never used here). If the prompt has no examples the
    normalised AST is used instead.
    """
    if ans is None:
        return None
    if ds != "humaneval":
        return ans
    calls = re.findall(r">>>\s*(" + re.escape(it["entry_point"]) + r"\(.*\))", it["prompt"])
    if not calls:
        try:
            return ast.dump(ast.parse(ans))
        except SyntaxError:
            return None
    probe = ans + "\n\n" + "\n".join(
        f"try:\n    print(repr({c}))\nexcept Exception as e:\n    print('ERR', type(e).__name__)" for c in calls)
    rc, out = _run(probe, timeout=10)
    return f"rc={rc}|{out.strip()}"


def review_verdict(text):
    """'correct', 'incorrect' or None (unparseable)."""
    m = re.search(r"verdict\s*[:：]\s*\**\s*(correct|incorrect)", text or "", flags=re.I)
    return m.group(1).lower() if m else None
