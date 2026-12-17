"""Replay the scored call logs through the real DILS trust and decision engines.

The engines are the project's own code, copied byte for byte into vendor/
(see vendor/MANIFEST_sha256.json). Only the LLM client used for prose
explanations is stubbed, so the engines' explainers fall back to their own
templates; trust scores and decisions are untouched.

No ground truth is used inside the policy. Trust is updated from the model's own
signals (self-consistency agreement and, when the VERIFY step runs, the
reviewer's verdict). Ground truth is only used afterwards, to score the final
answers.
"""
from __future__ import annotations

import logging
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "vendor"))
logging.disable(logging.CRITICAL)

from decision_layer.trust_engine.trust_engine import TrustEngine  # noqa: E402
from decision_layer.decision_engine.decision_engine import DecisionEngine  # noqa: E402

BASE_CALLS = ["cot"] + [f"sc{i}" for i in range(1, 6)]  # DILS always pays for worker + confidence samples


# ------------------------------------------------------------- calibration
class Platt:
    """Logistic calibration of agreement -> P(correct), fitted on the calibration split only."""

    def __init__(self):
        self.a, self.b = 0.0, 0.0

    def fit(self, x, y, iters=3000, lr=0.5, l2=1e-3):
        if not x:
            return self
        n = len(x)
        for _ in range(iters):
            ga = gb = 0.0
            for xi, yi in zip(x, y):
                p = 1 / (1 + math.exp(-(self.a * xi + self.b)))
                ga += (p - yi) * xi
                gb += p - yi
            self.a -= lr * (ga / n + l2 * self.a)
            self.b -= lr * (gb / n)
        return self

    def __call__(self, x):
        return 1 / (1 + math.exp(-(self.a * x + self.b)))


def fit_calibrators(records):
    """One calibrator per (model, dataset), fitted on calib-split items."""
    cal, base = {}, {}
    groups = {}
    for r in records:
        if r["split"] == "calib":
            groups.setdefault((r["model"], r["dataset"]), []).append(r)
    for k, rs in groups.items():
        x = [r["agreement"] for r in rs]
        y = [r["correct"]["cot"] for r in rs]
        cal[k] = Platt().fit(x, y)
        base[k] = sum(y) / len(y)
    return cal, base


# ------------------------------------------------------------- policy
VARIANTS = {
    "dils_full": {},
    "no_trust": {"fixed_trust": True},
    "no_confidence": {"no_conf": True},
    "no_verification": {"no_verify": True},
    "no_retry": {"no_retry": True},
    "decision_rule_based": {"decision": "rule_based"},
    "decision_weighted": {"decision": "weighted"},
    "trust_bayesian": {"trust": "bayesian"},
}


def run_policy(records, cal, base, variant="dils_full", seed=7):
    """Returns one outcome dict per record (test and calib; callers filter on split)."""
    opt = VARIANTS[variant]
    by_model = {}
    for r in records:
        by_model.setdefault(r["model"], []).append(r)
    out = []
    for model, rs in by_model.items():
        # calib items first (trust warm-up, never reported), then test items; mixed datasets
        rng = random.Random(seed)
        calib = [r for r in rs if r["split"] == "calib"]
        test = [r for r in rs if r["split"] == "test"]
        rng.shuffle(calib)
        rng.shuffle(test)
        te = TrustEngine(algorithm=opt.get("trust", "proposed"))
        de = DecisionEngine(algorithm=opt.get("decision", "proposed"))
        for r in calib + test:
            ds = r["dataset"]
            agent = f"{ds}_worker"
            k = (model, ds)
            agree = r["agreement"]
            if opt.get("no_conf"):
                conf, risk = base.get(k, 0.5), 0.0
            else:
                conf, risk = cal[k](agree) if k in cal else agree, 1.0 - agree
            trust = te.initial_trust if opt.get("fixed_trust") else te.get_trust(agent)
            pkg = de.evaluate_decision(f"{model}:{r['id']}",
                                       {"trust_score": trust, "confidence_score": conf, "hallucination_risk": risk},
                                       {"attempts": 1, "max_attempts": 2})
            decision = pkg["decision"]
            used = list(BASE_CALLS)
            final = "cot"
            verdict = None
            if decision == "VERIFY" and not opt.get("no_verify"):
                used.append("review")
                verdict = r["verdict"]
                if verdict == "incorrect":
                    if opt.get("no_retry"):
                        final = "review_fix" if r["has_fix"] else "cot"
                    else:
                        used.append("retry")
                        final = "retry"
            elif decision in ("RETRY", "REGENERATE") and not opt.get("no_retry"):
                used.append("retry")
                final = "retry"
            elif decision in ("REJECT", "ESCALATE"):
                final = "sc"  # fall back to the self-consistency majority, flagged
            correct = r["correct"][final]
            # trust update from the system's own signals only (no ground truth)
            if not opt.get("fixed_trust"):
                v = 1.0 if verdict == "correct" else 0.0 if verdict == "incorrect" else agree
                te.update_trust(agent, {"verification_score": v, "quality_score": conf,
                                        "hallucination_risk": 1.0 - agree, "success": v >= 0.5})
            c = r["calls"]
            out.append(dict(model=model, dataset=ds, id=r["id"], split=r["split"], variant=variant,
                            decision=decision, final=final, correct=correct, trust=trust, conf=conf,
                            flagged=decision in ("REJECT", "ESCALATE"),
                            n_calls=len(used),
                            tokens=sum(c[u]["pt"] + c[u]["ct"] for u in used),
                            latency=_latency(c, used)))
    return out


def _latency(c, used):
    """Wall time if the 5 confidence samples run in parallel with each other and the other steps run in sequence."""
    sc = max(c[u]["lat"] for u in used if u.startswith("sc"))
    rest = sum(c[u]["lat"] for u in used if not u.startswith("sc"))
    return rest + sc
