"""
Build the paper from source/paper.md:
  latex/main.tex          (IEEEtran journal source; compile with pdflatex + bibtex, e.g. on Overleaf)
  build/doc_model.json    (structured model consumed by build_docx.js to make the Word file)
Tables marked ::table-auto are filled from analysis/output/results.json, so no result is retyped.

Run: python build_paper.py <journal_paper folder>
"""
import json, os, re, sys

JP = sys.argv[1]
SRC = os.path.join(JP, "source", "paper.md")
RES = json.load(open(os.path.join(JP, "analysis", "output", "results.json"), encoding="utf-8"))
# v2: tables of the large evaluation are read directly from the CSVs written by dils_v2_q1/analysis
# (copied into journal_paper_v2/data/tables by sync_results.py), so no number is retyped.
V2TAB = os.path.join(JP, "data", "tables")
V2MODEL = {"nemotron-3.5-lightning-30b": "Lightning", "nemotron-3-ultra": "Ultra",
           "minimax-m3.1-flash": "MiniMax", "step-5-preview": "Step 5", "ALL": "All"}
V2HEAD = {"model": "Model", "dataset": "Bench.", "single": "Single", "cot": "CoT", "self_consistency": "Self-cons.",
          "debate": "Debate", "worker_reviewer": "Worker-rev.", "group": "Model", "baseline": "Baseline",
          "DILS %": "DILS %", "baseline %": "Base. %", "diff (pp)": "Diff (pp)", "95% CI (pp)": "95% CI (pp)",
          "McNemar p": "p", "Holm p": "Holm p", "CoT acc %": "CoT acc. %", "ECE raw": "ECE raw",
          "ECE calibrated": "ECE cal.", "Brier raw": "Brier raw", "Brier calibrated": "Brier cal.",
          "decision": "Route", "share %": "Share %", "final acc % in this bucket": "Accuracy %",
          "variant": "Variant", "acc %": "Acc. %", "vs full (pp)": "vs full (pp)", "McNemar p vs full": "p vs full",
          "calls/item": "Calls", "tokens/item": "Tokens", "latency s/item": "Latency (s)", "flagged %": "Flagged %",
          "method": "Method", "worker": "Worker", "reviewer (hetero)": "Hetero reviewer", "n test": "n",
          "homogeneous %": "Homo. %", "heterogeneous %": "Hetero. %",
          "configuration": "Configuration", "accepted %": "Accepted %", "acc. of accepted %": "Acc. of accepted %",
          "vs SC-5 (pp)": "vs SC-5 (pp)", "95% CI vs SC-5": "95% CI (pp)", "p vs SC-5": "p",
          "answer and score": "Released answer, ranked by", "acc. at 25% coverage": "25%", "acc. at 50%": "50%",
          "acc. at 75%": "75%", "acc. at 100%": "100%"}
V2METHOD = {"dils_full": "DILS (full)", "no_trust": "No trust", "no_confidence": "No confidence",
            "no_verification": "No verification", "no_retry": "No re-solve", "decision_rule_based": "Rule-based decision",
            "decision_weighted": "Weighted decision", "trust_bayesian": "Bayesian trust", "single": "Single", "cot": "CoT", "self_consistency": "Self-consistency", "debate": "Debate",
            "worker_reviewer": "Worker-reviewer", "DILS": "DILS"}
BIB = open(os.path.join(JP, "latex", "references.bib"), encoding="utf-8").read()
os.makedirs(os.path.join(JP, "build"), exist_ok=True)

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
SUITE = {"homogeneous_llama11b": "Llama-11B", "homogeneous_nemotron30b": "Nemotron-30B", "heterogeneous_mixed": "Mixed"}
BENCH = {"gsm8k": "GSM8K", "hotpotqa": "HotpotQA", "humaneval": "HumanEval", "mmlu": "MMLU"}
MODEL = {"meta/llama-3.2-11b-vision-instruct": "Llama-11B", "nvidia/nemotron-3.5-lightning-30b-a3b": "Nemotron-30B", "None": "not recorded"}
MODE = {"supervise_baseline_output": "supervise", "independent_candidate": "independent"}


def pct(x):
    return f"{100 * x:.1f}%"


def pv(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


# ---------------- auto tables from results.json ----------------
def v2_table(spec):
    """spec = 'v2:<csv name>[:col1,col2,...][:col=value]'. Columns whose header mentions ECE, Brier,
    AUROC or p get three decimals, other numbers one; model, method and benchmark ids get display names."""
    import csv
    parts = spec.split(":")
    rows = list(csv.reader(open(os.path.join(V2TAB, parts[1] + ".csv"), encoding="utf-8")))
    head, body = rows[0], rows[1:]
    if len(parts) > 3 and parts[3]:
        col, val = parts[3].split("=", 1)
        body = [r for r in body if r[head.index(col)] == val]
    if len(parts) > 2 and parts[2]:
        idx = [head.index(c) for c in parts[2].split(",")]
        head = [head[i] for i in idx]
        body = [[r[i] for i in idx] for r in body]
    three = [bool(re.search(r"ECE|Brier|AUROC|AURC|\bp\b", h)) for h in head]

    def fmt(v, j):
        for d in (V2MODEL, V2METHOD, BENCH):
            if v in d:
                return d[v]
        try:
            f = float(v)
        except ValueError:
            return v
        if re.fullmatch(r"-?\d+", v):
            return v
        if three[j]:
            return "<0.001" if 0 <= f < 0.001 else f"{f:.3f}"
        return f"{f:.1f}"
    head = [V2HEAD.get(h, h) for h in head]
    return head, [[fmt(v, j) for j, v in enumerate(r)] for r in body]


def auto_table(name):
    if name.startswith("v2:"):
        return v2_table(name)
    cells = list(RES["cells"].values())
    if name == "config":
        head = ["Configuration", "Benchmark", "Worker", "DILS verifier", "Baseline reviewer"]
        rows = [[SUITE[c["suite"]], BENCH[c["benchmark"]], MODEL[c["worker_model"][0]],
                 MODEL[c["verifier_model"][0]], MODEL[c["baseline_reviewer_model"][0]]] for c in cells]
        return head, rows
    if name == "main":
        head = ["Configuration", "Benchmark", "DILS mode", "Baseline", "DILS", "Gains", "Losses", "p"]
        rows = []
        for c in cells:
            rows.append([SUITE[c["suite"]], BENCH[c["benchmark"]], MODE[c["dils_mode"]],
                         f'{c["baseline_correct"]}/20', f'{c["dils_correct"]}/20',
                         str(c["gain_wrong_to_right"]), str(c["loss_right_to_wrong"]), pv(c["mcnemar_exact_p"])])
        o = RES["overall"]
        rows.append(["All cells", "", "", f'{o["baseline_correct"]}/{o["n_pairs"]}', f'{o["dils_correct"]}/{o["n_pairs"]}',
                     str(o["gain"]), str(o["loss"]), pv(o["mcnemar_exact_p_pooled"]) + "*"])
        return head, rows
    if name == "pooled":
        head = ["Benchmark", "Configs", "Pairs", "Baseline accuracy [95% CI]", "DILS accuracy [95% CI]", "Gains / losses", "p (pooled)"]
        rows = []
        for b, v in RES["pooled_by_benchmark"].items():
            ci = lambda t: f"[{100 * t[0]:.1f}, {100 * t[1]:.1f}]"
            rows.append([BENCH[b], str(v["suites"]), str(v["n_pairs"]),
                         f'{pct(v["baseline_acc"])} {ci(v["baseline_wilson95"])}',
                         f'{pct(v["dils_acc"])} {ci(v["dils_wilson95"])}',
                         f'{v["gain"]} / {v["loss"]}', pv(v["mcnemar_exact_p_pooled"])])
        return head, rows
    if name == "gate":
        head = ["Benchmark", "Verifier type", "Rejected", "Rejected, initial wrong", "Rejected, initial right", "Accepted", "Accepted, initial wrong"]
        g = RES["gate_supervision_mode"]
        rows = []
        vt = {"humaneval": "docstring examples, else LLM", "mmlu": "LLM judge"}
        for b in ["humaneval", "mmlu"]:
            x = g["by_benchmark"][b]
            rows.append([BENCH[b], vt[b], str(x["gate_rejected"]), str(x["gate_rejected_initial_wrong"]),
                         str(x["gate_rejected_initial_right"]), str(x["gate_accepted"]), str(x["gate_accepted_initial_wrong"])])
        rows.append(["Total", "", str(g["gate_rejected"]), str(g["gate_rejected_initial_wrong"]),
                     str(g["gate_rejected_initial_right"]), str(g["gate_accepted"]), str(g["gate_accepted_initial_wrong"])])
        return head, rows
    if name == "conf":
        d = RES["dils_confidence_diagnostics"]
        head = ["Scope", "Runs", "Mean score", "Accuracy", "ECE", "Brier", "AUROC"]
        rows = [["All", str(d["n"]), f'{d["mean_conf"]:.3f}', f'{d["accuracy"]:.3f}', f'{d["ece_10bin"]:.3f}', f'{d["brier"]:.3f}', f'{d["auroc"]:.3f}']]
        for b in ["gsm8k", "hotpotqa", "humaneval", "mmlu"]:
            x = d["per_benchmark"][b]
            rows.append([BENCH[b], str(x["n"]), f'{x["mean_conf"]:.3f}', f'{x["acc"]:.3f}', f'{x["ece_10bin"]:.3f}', f'{x["brier"]:.3f}', f'{x["auroc"]:.3f}'])
        return head, rows
    if name == "cost":
        head = ["Benchmark", "DILS mode", "Baseline latency (s)", "DILS latency (s)", "Baseline calls", "DILS logged calls", "Retry rate"]
        rows = []
        for b, x in RES["cost_by_benchmark"].items():
            rows.append([BENCH[b], MODE[x["mode"][0]], f'{x["baseline_latency_s"]:.1f}', f'{x["dils_latency_s"]:.1f}',
                         f'{x["baseline_calls"]:.2f}', f'{x["dils_logged_calls"]:.2f}', pct(x["retry_rate"])])
        return head, rows
    raise KeyError(name)


AUTO_NOTES = {"main": "* Pooled over non-independent pairs; descriptive only."}

# ---------------- parse paper.md into blocks ----------------
lines = open(SRC, encoding="utf-8").read().split("\n")
meta, blocks = {}, []
i = 0
para = []


def flush():
    global para
    if para:
        blocks.append({"t": "p", "text": " ".join(x.strip() for x in para)})
        para = []


while i < len(lines):
    ln = lines[i]
    if ln.startswith("%"):
        i += 1; continue
    if ln.startswith("@abstract"):
        flush(); j = i + 1; buf = []
        while not lines[j].startswith("@endabstract"):
            buf.append(lines[j].strip()); j += 1
        meta["abstract"] = " ".join(x for x in buf if x)
        i = j + 1; continue
    if ln.startswith("@section-unnumbered"):
        flush(); blocks.append({"t": "h1", "text": ln.split(" ", 1)[1].strip(), "label": None, "numbered": False}); i += 1; continue
    if ln.startswith("@"):
        k, v = ln[1:].split(" ", 1); meta[k] = v.strip(); i += 1; continue
    m = re.match(r"^(#{1,2}) (.*?)(?:\s*\{#(\S+)\})?\s*$", ln)
    if m:
        flush(); blocks.append({"t": "h1" if m.group(1) == "#" else "h2", "text": m.group(2), "label": m.group(3), "numbered": True}); i += 1; continue
    if ln.startswith("::figure"):
        flush(); f = [x.strip() for x in ln[len("::figure"):].split("|")]
        blocks.append({"t": "fig", "file": f[0], "label": f[1], "caption": f[2], "width": float(f[3])}); i += 1; continue
    if ln.startswith("::table-auto"):
        flush(); parts = [x.strip() for x in ln[len("::table-auto"):].split("|")]
        name, cap = parts[0], parts[1]
        label = parts[2] if len(parts) > 2 else "tab:" + name
        head, rows = auto_table(name)
        blocks.append({"t": "table", "label": label, "caption": cap, "head": head, "rows": rows, "note": AUTO_NOTES.get(name)}); i += 1; continue
    if ln.startswith("::table"):
        flush(); label, cap = [x.strip() for x in ln[len("::table"):].split("|", 1)]
        j = i + 1; head = [c.strip() for c in lines[j].split(" | ")]; j += 2; rows = []
        while not lines[j].startswith("::end"):
            rows.append([c.strip() for c in lines[j].split(" | ")]); j += 1
        blocks.append({"t": "table", "label": label, "caption": cap, "head": head, "rows": rows, "note": None}); i = j + 1; continue
    if ln.startswith("$$"):
        flush(); lab = re.search(r"\{#(\S+)\}", ln); j = i + 1; latex = word = ""
        while not lines[j].startswith("$$"):
            if lines[j].startswith("latex:"): latex = lines[j][6:].strip()
            if lines[j].startswith("word:"): word = lines[j][5:].strip()
            j += 1
        blocks.append({"t": "eq", "label": lab.group(1) if lab else None, "latex": latex, "word": word}); i = j + 1; continue
    if ln.startswith("- "):
        flush(); items = []
        while i < len(lines) and lines[i].startswith("- "):
            items.append(lines[i][2:].strip()); i += 1
        blocks.append({"t": "list", "items": items}); continue
    if not ln.strip():
        flush(); i += 1; continue
    para.append(ln); i += 1
flush()

# ---------------- numbering ----------------
refnum = {}
h1n = h2n = 0
fign = tabn = eqn = 0
for b in blocks:
    if b["t"] == "h1" and b["numbered"]:
        h1n += 1; h2n = 0; b["num"] = ROMAN[h1n - 1]
        if b["label"]: refnum[b["label"]] = "Section " + b["num"]
    elif b["t"] == "h2":
        h2n += 1; b["num"] = chr(64 + h2n)
        if b["label"]: refnum[b["label"]] = f"Section {ROMAN[h1n - 1]}-{b['num']}"
    elif b["t"] == "fig":
        fign += 1; b["num"] = str(fign); refnum[b["label"]] = f"Fig. {fign}"
    elif b["t"] == "table":
        tabn += 1; b["num"] = ROMAN[tabn - 1]; refnum[b["label"]] = f"Table {ROMAN[tabn - 1]}"
    elif b["t"] == "eq":
        eqn += 1; b["num"] = str(eqn)
        if b["label"]: refnum[b["label"]] = f"({eqn})"

# citation order of first appearance (abstract has none)
order = []
def collect(t):
    for grp in re.findall(r"\[@([^\]]+)\]", t):
        for k in [x.strip() for x in grp.split(";")]:
            if k not in order: order.append(k)
for b in blocks:
    for key in ("text", "caption"):
        if key in b: collect(b[key])
    if b["t"] == "list":
        for it in b["items"]: collect(it)
cnum = {k: n + 1 for n, k in enumerate(order)}

# ---------------- bib parsing (for Word reference list) ----------------
entries = {}
for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", BIB, re.S):
    typ, key, body = m.group(1), m.group(2).strip(), m.group(3)
    f = {}
    for fm in re.finditer(r"(\w+)\s*=\s*\{(.*?)\}(?=,\n|\n|$)", body, re.S):
        f[fm.group(1).lower()] = fm.group(2).strip()
    f["type"] = typ
    entries[key] = f
missing = [k for k in order if k not in entries]
assert not missing, missing


def delatex(s):
    s = s.replace("{\\o}", "ø").replace('{\\"u}', "ü").replace("{\\L}", "Ł").replace('{\\"a}', "ä").replace("{\\v{s}}", "š").replace("{", "").replace("}", "").replace("\\&", "&").replace("``", "\u201c").replace("''", "\u201d")
    return s


def ieee_authors(a):
    names = [x.strip() for x in a.split(" and ")]
    out = []
    etal = False
    for n in names:
        if n == "others":
            etal = True; continue
        if "," in n:
            last, first = [x.strip() for x in n.split(",", 1)]
        else:
            parts = n.split(); last, first = parts[-1], " ".join(parts[:-1])
        ini = " ".join(p[0] + "." for p in re.split(r"[\s]+", first.replace("-", " -")) if p and p[0].isalpha())
        ini = ini.replace(" -", "-")
        out.append(delatex((ini + " " + last).strip()))
    if etal or len(out) > 6:
        return out[0] + " et al."
    if len(out) == 1:
        return out[0]
    if len(out) == 2:
        return out[0] + " and " + out[1]
    return ", ".join(out[:-1]) + ", and " + out[-1]


LQ, RQ, EN = "\u201c", "\u201d", "\u2013"


def ieee_ref(k):
    e = entries[k]
    a = ieee_authors(e["author"])
    t = delatex(e["title"])
    if e["type"] == "inproceedings":
        vol = f", vol. {e['volume']}" if e.get("volume") else ""
        pp = (", pp. " + e['pages'].replace('--', EN)) if e.get("pages") else ""
        s = f"{a}, \u201c{t},\u201d in {delatex(e['booktitle'])}{vol}{pp}, {e['year']}."
    elif e["type"] == "incollection":
        pg = e.get('pages', '').replace('--', EN)
        s = f"{a}, {LQ}{t},{RQ} in {delatex(e['booktitle'])}. {delatex(e.get('publisher',''))}, {e['year']}, pp. {pg}."
    else:
        j = delatex(e["journal"])
        vol = f", vol. {e['volume']}" if e.get("volume") else ""
        pp = (", pp. " + e['pages'].replace('--', EN)) if e.get("pages") else ""
        s = f"{a}, \u201c{t},\u201d {j}{vol}{pp}, {e['year']}."
    if e.get("doi"):
        s += f" doi: {e['doi']}"
    elif e.get("url"):
        s += f" Available: {e['url']}"
    return s


# ---------------- inline conversion ----------------
def tex_escape(s):
    rep = {"\\": "\\textbackslash{}", "&": "\\&", "%": "\\%", "#": "\\#", "_": "\\_", "<": "\\textless{}", ">": "\\textgreater{}",
           "−": "$-$", "≥": "$\\geq$", "\u201c": "``", "\u201d": "''", "·": "$\\cdot$", "~": "\\textasciitilde{}", "^": "\\^{}"}
    return "".join(rep.get(ch, ch) for ch in s)


TOKEN = re.compile(r"(https?://[^\s)]*[^\s).,;]|\[@[^\]]+\]|\[(?:fig|tab|sec|eq):[\w]+\]|\$[^$]+\$|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\"[^\"]*\")")


def to_tex(s):
    out = []
    for part in TOKEN.split(s):
        if not part:
            continue
        if part.startswith("http"):
            out.append("\\url{" + part + "}")
        elif part.startswith("[@"):
            out.append("~\\cite{" + ",".join(x.strip() for x in part[2:-1].split(";")) + "}")
            if out[-2:-1] and out[-2].endswith(" "): out[-2] = out[-2].rstrip()
        elif re.match(r"\[(fig|tab|sec|eq):", part):
            lab = part[1:-1]
            pre = {"fig": "Fig.~", "tab": "Table~", "sec": "Section~", "eq": ""}[lab.split(":")[0]]
            out.append(pre + ("(\\ref{" + lab + "})" if lab.startswith("eq:") else "\\ref{" + lab + "}"))
        elif part.startswith("$"):
            out.append("$" + part[1:-1].split("|", 1)[0] + "$")
        elif part.startswith("**"):
            out.append("\\textbf{" + tex_escape(part[2:-2]) + "}")
        elif part.startswith("*"):
            out.append("\\emph{" + tex_escape(part[1:-1]) + "}")
        elif part.startswith("`"):
            out.append("\\texttt{" + tex_escape(part[1:-1]) + "}")
        elif part.startswith('"'):
            out.append("``" + tex_escape(part[1:-1]) + "''")
        else:
            out.append(tex_escape(part))
    return "".join(out)


def to_runs(s):
    """Word: list of runs {text, b, i, code}. Citations become IEEE numbers."""
    runs = []
    for part in TOKEN.split(s):
        if not part:
            continue
        if part.startswith("http"):
            runs.append({"text": part, "url": part})
        elif part.startswith("[@"):
            nums = sorted(cnum[x.strip()] for x in part[2:-1].split(";"))
            runs.append({"text": "[" + ", ".join(map(str, nums)) + "]"})
        elif re.match(r"\[(fig|tab|sec|eq):", part):
            runs.append({"text": refnum[part[1:-1]]})
        elif part.startswith("$"):
            runs.append({"text": part[1:-1].split("|", 1)[1], "i": True})
        elif part.startswith("**"):
            runs.append({"text": part[2:-2], "b": True})
        elif part.startswith("*"):
            runs.append({"text": part[1:-1], "i": True})
        elif part.startswith("`"):
            runs.append({"text": part[1:-1], "code": True})
        elif part.startswith('"'):
            runs.append({"text": "\u201c" + part[1:-1] + "\u201d"})
        else:
            runs.append({"text": part})
    return runs


# ---------------- LaTeX output ----------------
T = []
T.append(r"""\documentclass[journal]{IEEEtran}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{cite}
\usepackage{url}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\graphicspath{{figures/}}
% Generated by source/build_paper.py from source/paper.md. Edit paper.md, not this file.
\begin{document}
""")
T.append("\\title{" + tex_escape(meta["title"]) + "}")
if "authorblocks" in meta:
    AB = json.loads(meta["authorblocks"])
    nm = [tex_escape(a["name"]) + ("$^{*}$" if a.get("mark") else "") for a in AB]
    names = ", ".join(nm[:-1]) + ", and " + nm[-1]
    stud = [a for a in AB if "Student" in a.get("role", "")]
    fac = [a for a in AB if "Student" not in a.get("role", "")]
    th = ("The authors are with the " + tex_escape(meta["affil"]) + ". "
          + ", ".join(tex_escape(a["name"]) for a in stud[:-1]) + " and " + tex_escape(stud[-1]["name"]) + " are B.Tech. students; "
          + "; ".join(tex_escape(a["name"]) + " is the " + tex_escape(a["role"]) for a in fac) + ". "
          + "E-mail: " + ", ".join("\\texttt{" + tex_escape(a["email"]) + "}" for a in AB) + "."
          + ((" $^{*}$" + tex_escape(meta["authornote"].lstrip("* "))) if meta.get("authornote") else ""))
    T.append("\\author{" + names + "\\thanks{" + th + "}}")
else:
    T.append("\\author{" + tex_escape(meta["authors"]) + "\\thanks{" + tex_escape(meta["affil"]) + "}}")
T.append("\\maketitle")
T.append("\\begin{abstract}\n" + to_tex(meta["abstract"]) + "\n\\end{abstract}")
T.append("\\begin{IEEEkeywords}\n" + tex_escape(meta["keywords"]) + "\n\\end{IEEEkeywords}\n")
for b in blocks:
    t = b["t"]
    if t == "h1":
        T.append(("\\section{" if b["numbered"] else "\\section*{") + tex_escape(b["text"]) + "}" + (f"\\label{{{b['label']}}}" if b.get("label") else ""))
    elif t == "h2":
        T.append("\\subsection{" + tex_escape(b["text"]) + "}" + (f"\\label{{{b['label']}}}" if b.get("label") else ""))
    elif t == "p":
        T.append(to_tex(b["text"]) + "\n")
    elif t == "list":
        T.append("\\begin{itemize}\n" + "\n".join("\\item " + to_tex(x) for x in b["items"]) + "\n\\end{itemize}\n")
    elif t == "eq":
        T.append("\\begin{equation}" + (f"\\label{{{b['label']}}}" if b["label"] else "") + "\n" + b["latex"] + "\n\\end{equation}\n")
    elif t == "fig":
        env = "figure*" if b["width"] >= 0.9 else "figure"
        w = "\\textwidth" if env == "figure*" else "\\linewidth"
        T.append(f"\\begin{{{env}}}[!t]\n\\centering\n\\includegraphics[width={min(b['width'],1.0) if env=='figure*' else 1.0}{w}]{{{b['file']}}}\n\\caption{{{to_tex(b['caption'])}}}\\label{{{b['label']}}}\n\\end{{{env}}}\n")
    elif t == "table":
        wide = len(b["head"]) > 4
        env = "table*" if wide else "table"
        cols = "l" * 2 + "c" * (len(b["head"]) - 2) if wide else "l" * (len(b["head"]) - 1) + "c"
        body = [" & ".join("\\textbf{" + to_tex(h) + "}" for h in b["head"]) + " \\\\", "\\midrule"]
        for r in b["rows"]:
            if r[0] in ("All cells", "Total"):
                body.append("\\midrule")
            body.append(" & ".join(to_tex(c) for c in r) + " \\\\")
        note = f"\n\\par\\smallskip{{\\footnotesize {to_tex(b['note'])}}}" if b.get("note") else ""
        T.append(f"\\begin{{{env}}}[!t]\n\\centering\n\\caption{{{to_tex(b['caption'])}}}\\label{{{b['label']}}}\n\\footnotesize\n\\begin{{tabular}}{{{cols}}}\n\\toprule\n" + "\n".join(body) + "\n\\bottomrule\n\\end{tabular}" + note + f"\n\\end{{{env}}}\n")
T.append("\\bibliographystyle{IEEEtran}\n\\bibliography{references}\n\\end{document}\n")
open(os.path.join(JP, "latex", "main.tex"), "w", encoding="utf-8").write("\n".join(T))

# ---------------- Word model output ----------------
model = {"title": meta["title"], "authors": meta["authors"], "affil": meta["affil"], "authorblocks": json.loads(meta.get("authorblocks", "[]")), "authornote": meta.get("authornote", ""), "keywords": meta["keywords"],
         "abstract": to_runs(meta["abstract"]), "blocks": [], "references": [ieee_ref(k) for k in order]}
for b in blocks:
    t = b["t"]
    if t in ("h1", "h2"):
        model["blocks"].append({"t": t, "num": b.get("num") if b.get("numbered", True) else None, "text": b["text"]})
    elif t == "p":
        model["blocks"].append({"t": "p", "runs": to_runs(b["text"])})
    elif t == "list":
        model["blocks"].append({"t": "list", "items": [to_runs(x) for x in b["items"]]})
    elif t == "eq":
        model["blocks"].append({"t": "eq", "num": b["num"], "text": b["word"]})
    elif t == "fig":
        model["blocks"].append({"t": "fig", "num": b["num"], "file": os.path.join(JP, "latex", "figures", b["file"]),
                                "width": b["width"], "caption": to_runs(b["caption"])})
    elif t == "table":
        model["blocks"].append({"t": "table", "num": b["num"], "caption": to_runs(b["caption"]),
                                "head": [to_runs(h) for h in b["head"]], "rows": [[to_runs(c) for c in r] for r in b["rows"]],
                                "note": to_runs(b["note"]) if b.get("note") else None})
json.dump(model, open(os.path.join(JP, "build", "doc_model.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
unused = [k for k in entries if k not in cnum]
print(f"blocks={len(blocks)} figs={fign} tables={tabn} eqs={eqn} cited={len(order)} unused_bib={unused}")
