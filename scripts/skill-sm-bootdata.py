"""Data for the bootstrap animation in the "Skill or State Machine?" post: the report's own resamples, recomputed.

Usage: python3 scripts/skill-sm-bootdata.py ~/Dev/Source/agentomics-report
Writes _includes/figs/skill-sm-bootdata.json. Uses the same seed, resample count and pairing as the report's
bootstrap.py, and checks every interval against the report's bootstrap.json before writing anything.
"""
import csv, json, os, sys
import numpy as np
from sklearn.metrics import average_precision_score

REPORT = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/Dev/Source/agentomics-report")
OUT = os.path.join(os.path.dirname(__file__), "..", "_includes", "figs", "skill-sm-bootdata.json")
D = json.load(open(os.path.join(REPORT, "data", "report-data.json")))
B_REPORT = json.load(open(os.path.join(REPORT, "data", "bootstrap.json")))
labels = {r["id"]: int(r["label"]) for r in csv.DictReader(open(os.path.join(REPORT, "data", "dataset", "AGO2_CLASH_Hejret2023", "test", "labels.csv")))}
ids = sorted(labels)                                   # the order bootstrap.py uses
y = np.array([labels[i] for i in ids])
B = 2000
draws = np.random.default_rng(20261119).integers(0, len(ids), size=(B, len(ids)))


def submitted(model, arm, effort):
    """The run's submitted predictions: the iteration whose own test score is the run's final score (as bootstrap.py)."""
    cell = next(c for c in D["cells"] if (c["model"], c["arm"], c["effort"]) == (model, arm, effort))
    it = next(r for r in D["iters"] if (r["model"], r["arm"], r["effort"]) == (model, arm, effort))
    pick = next(p["it"] for p in it["per"] if p["test_auprc"] is not None and abs(p["test_auprc"] - it["overall"]["test_auprc"]) < 5e-5)
    p = {r["id"]: float(r["probability_1"]) for r in csv.DictReader(open(os.path.join(REPORT, "data", "predictions", cell["session"], "%s-test.csv" % pick)))}
    return np.array([p[i] for i in ids])


def boot(s):
    return np.array([average_precision_score(y[d], s[d]) for d in draws])


def check(key, lo, hi, ref):
    assert abs(lo - ref["lo"]) < 1e-9 and abs(hi - ref["hi"]) < 1e-9, (key, lo, hi, ref)


# one run, resampled
s_main = submitted("Claude Opus 5.5", "skill", "none")
b_main = boot(s_main)
lo, hi = np.percentile(b_main, 2.5), np.percentile(b_main, 97.5)
check("main", lo, hi, B_REPORT["runs"]["Claude Opus 5.5|skill|none"])
first = np.bincount(draws[0], minlength=len(ids))      # how many times each pair is picked in the first resample

# two pairs, compared on the same resamples
pairs = []
for model, effort in (("Claude Opus 5.5", "none"), ("Claude Haiku 4.5", "none")):
    sm, sk = submitted(model, "sm", effort), submitted(model, "skill", effort)
    bsm, bsk = boot(sm), boot(sk)
    d = bsm - bsk
    plo, phi = np.percentile(d, 2.5), np.percentile(d, 97.5)
    ref = next(p for p in B_REPORT["pairs"] if p["model"] == model and p["effort"] == effort)
    check(model, plo, phi, ref)
    pairs.append({"model": model.replace("Claude ", ""), "effort": effort,
                  "sm": round(float(average_precision_score(y, sm)), 4), "skill": round(float(average_precision_score(y, sk)), 4),
                  "diff": round(float(average_precision_score(y, sm) - average_precision_score(y, sk)), 4),
                  "lo": round(float(plo), 4), "hi": round(float(phi), 4), "d": [round(float(v), 4) for v in d],
                  "first": [[round(float(bsm[k]), 4), round(float(bsk[k]), 4)] for k in range(3)]})

json.dump({"n": len(ids), "B": B, "seed": 20261119, "y": y.tolist(),
           "p": [round(float(v), 3) for v in s_main],
           "ap": round(float(average_precision_score(y, s_main)), 4),
           "lo": round(float(lo), 4), "hi": round(float(hi), 4),
           "first": first.tolist(), "first_ap": round(float(b_main[0]), 4),
           "ids": ids, "draw0": draws[0][:12].tolist(),
           "boot": [round(float(v), 4) for v in b_main], "pairs": pairs},
          open(OUT, "w"), separators=(",", ":"))
print("run AP %.4f, 95%% range %.4f-%.4f; first resample: %d never drawn, %d twice or more, AP %.4f"
      % (average_precision_score(y, s_main), lo, hi, (first == 0).sum(), (first >= 2).sum(), b_main[0]))
for p in pairs:
    print("%s %s: SM-skill %+.4f, 95%% range %+.4f to %+.4f" % (p["model"], p["effort"], p["diff"], p["lo"], p["hi"]))
