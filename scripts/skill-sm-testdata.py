"""Data for the test-procedure animation in the "Skill or State Machine?" post: one real run's test predictions.

Usage: python3 scripts/skill-sm-testdata.py ~/Dev/Source/agentomics-report
Writes _includes/figs/skill-sm-testdata.json: every test pair's predicted probability and true label for the run
Claude Opus 5.5, skill, reasoning none (its selected model, iteration 3), the run's precision-recall curve and its
average precision, which must match the report (0.903).
"""
import csv, json, os, sys
from sklearn.metrics import average_precision_score, precision_recall_curve

REPORT = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/Dev/Source/agentomics-report")
RUN, ITER = "opus-5-5-skill-none", 2
OUT = os.path.join(os.path.dirname(__file__), "..", "_includes", "figs", "skill-sm-testdata.json")

labels = {r["id"]: int(float(r["label"])) for r in csv.DictReader(open(os.path.join(REPORT, "data", "dataset", "AGO2_CLASH_Hejret2023", "test", "labels.csv")))}
preds = {r["id"]: float(r["probability_1"]) for r in csv.DictReader(open(os.path.join(REPORT, "data", "predictions", RUN, "%d-test.csv" % ITER)))}
ids = sorted(labels, key=lambda i: int(i.split("-")[1]))
y = [labels[i] for i in ids]
p = [preds[i] for i in ids]
ap = average_precision_score(y, p)
prec, rec, _ = precision_recall_curve(y, p)
# keep the curve light: recall from 0 to 1, about 160 points, always including the ends
pts = sorted(zip(rec, prec))
step = max(1, len(pts) // 160)
curve = [pts[0]] + pts[1:-1:step] + [pts[-1]]
json.dump({
    "run": "Claude Opus 5.5, skill, reasoning none",
    "ap": round(ap, 4),
    "positives": sum(y), "n": len(y),
    "val": [0.8719, 0.8861, 0.8908],
    "p": [round(v, 3) for v in p],
    "y": y,
    # pair indices ranked by the full-precision probability (the rounded p above has ties), highest first
    "order": sorted(range(len(p)), key=lambda j: -p[j]),
    "curve": [[round(r, 4), round(q, 4)] for r, q in curve],
}, open(OUT, "w"), separators=(",", ":"))
print("AP %.4f over %d pairs (%d bind); curve %d points" % (ap, len(y), sum(y), len(curve)))
