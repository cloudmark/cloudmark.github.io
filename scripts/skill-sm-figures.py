"""Figures for the "Skill or State Machine?" post, drawn as inline SVG from the technical report's data.

Usage: python3 scripts/skill-sm-figures.py ~/Dev/Source/agentomics-report
Writes _includes/figs/skill-sm-*.svg. Colours come from the site's CSS (classes in style.scss, .fig section), so the
figures follow the light and dark themes: teal for the skill, indigo for the state machine, as in the report.
"""
import json, os, sys
from statistics import mean

REPORT = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/Dev/Source/agentomics-report")
OUT = os.path.join(os.path.dirname(__file__), "..", "_includes", "figs")
D = json.load(open(os.path.join(REPORT, "data", "report-data.json")))
B = json.load(open(os.path.join(REPORT, "data", "bootstrap.json")))

TOP = ["Claude Fable 5.2", "Claude Opus 5.5", "GPT-6.2 Astra", "Gemini 4 Hydrogen"]
MID = ["Claude Sonnet 5.5", "Qwen 3.5 122B-A10B", "Claude Haiku 4.5", "DeepSeek V4.1 Flash", "GPT-4.1"]
SOTA = 0.86   # best non-agent model on this split (miRBench, Sammut et al. 2025)
CELL = {(c["model"], c["arm"], c["effort"]): c for c in D["cells"]}
ITER = {(r["model"], r["arm"], r["effort"]): r for r in D["iters"]}
RUN_CI = B["runs"]
SERIES = [("skill", "none"), ("skill", "high"), ("sm", "none"), ("sm", "high")]
LEGEND = {("skill", "none"): "Skill · none", ("skill", "high"): "Skill · high",
          ("sm", "none"): "State machine · none", ("sm", "high"): "State machine · high"}
NAME = {("skill", "none"): "Skill, reasoning none", ("skill", "high"): "Skill, reasoning high",
        ("sm", "none"): "State machine, reasoning none", ("sm", "high"): "State machine, reasoning high"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def svg(w, h, body, label):
    return ('<svg class="fig-svg" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">\n%s\n</svg>\n'
            % (w, h, esc(label), "\n".join(body)))


def text(x, y, s, cls="t", anchor="start", size=13, weight=None):
    wt = ' font-weight="%s"' % weight if weight else ""
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s" font-size="%s"%s>%s</text>' % (cls, x, y, anchor, size, wt, esc(s))


def marker(arm, effort, x, y, r=5.2, tip=None):
    """Circle for the skill, square for the state machine; filled for reasoning high, open for none.
    With a tip, the mark is focusable and shows the tip on hover, tap or focus (see figs-interact.html)."""
    fill = "f-%s" % arm if effort == "high" else "f-open s-%s" % arm
    cls = "%s mk ser-%s-%s" % (fill, arm, effort)
    extra = ""
    if tip:
        cls += " hit"
        extra = ' tabindex="0" role="img" aria-label="%s" data-tip="%s"' % (esc(tip), esc(tip))
    if arm == "skill":
        return '<circle class="%s" cx="%.1f" cy="%.1f" r="%.1f"%s/>' % (cls, x, y, r, extra)
    return '<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>' % (cls, x - r, y - r, 2 * r, 2 * r, extra)


def legend(x, y, items, gap=168):
    """Clickable legend: picking a series fades the others in the same figure."""
    out = []
    for i, (arm, effort) in enumerate(items):
        cx = x + i * gap
        out.append('<g class="lg" data-ser="ser-%s-%s" tabindex="0" role="button" aria-pressed="false" aria-label="Show only %s">'
                   % (arm, effort, esc(NAME[(arm, effort)])))
        out.append('<rect class="lg-hit" x="%.1f" y="%.1f" width="%.1f" height="22" rx="6"/>' % (cx - 9, y - 16, gap - 8))
        out.append(marker(arm, effort, cx, y - 4))
        out.append(text(cx + 10, y, LEGEND[(arm, effort)], "t-dim", size=11.5))
        out.append("</g>")
    return out


def short(m):
    return m.replace("Claude ", "").replace(" 122B-A10B", "")


# ── 1. The two machines ────────────────────────────────────────────────────────────────────────────────────────────
def box(x, y, w, h, label, kind, sub=None):
    cls = {"model-sm": "b-sm", "model-skill": "b-skill", "code": "b-code", "person": "b-person"}[kind]
    out = ['<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="9"/>' % (cls, x, y, w, h)]
    if sub:
        out.append(text(x + w / 2, y + h / 2 - 2, label, "t", "middle", 12.5, 600))
        out.append(text(x + w / 2, y + h / 2 + 13, sub, "t-dim", "middle", 10.5))
    else:
        out.append(text(x + w / 2, y + h / 2 + 4.5, label, "t", "middle", 12.5, 600))
    return out


def arrow(x1, y1, x2, y2, cls="a"):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" marker-end="url(#ah)"/>' % (cls, x1, y1, x2, y2)


def path(d, cls="a"):
    return '<path class="%s" d="%s" fill="none" marker-end="url(#ah)"/>' % (cls, d)


def fig_machines():
    W, H = 700, 520
    o = ['<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path class="ah" d="M0,0 L10,5 L0,10 z"/></marker></defs>']
    # Panel A: Agentomics-ML
    o.append(text(10, 22, "Agentomics-ML: a state machine", "t", size=15, weight=700))
    o.append(text(10, 40, "The order is fixed in code. Shaded steps are model turns, each a fresh conversation; outlined steps are the harness's own code.", "t-dim", size=11))
    bw, bh, gap = 112, 46, 24
    row1 = [("Setup", "code", "split, install"), ("Plan", "model-sm", None), ("Explore", "model-sm", None),
            ("Train", "model-sm", "writes train.py"), ("Check", "code", "runs train.py")]
    row2 = [("Analyse", "model-sm", None), ("Validate", "code", "keeps the best"), ("Check", "code", "runs inference.py"),
            ("Infer", "model-sm", "writes inference.py")]
    y1, y2 = 62, 150
    xs = [10 + i * (bw + gap) for i in range(5)]
    for i, (lab, kind, sub) in enumerate(row1):
        o += box(xs[i], y1, bw, bh, lab, kind, sub)
        if i: o.append(arrow(xs[i - 1] + bw, y1 + bh / 2, xs[i] - 2, y1 + bh / 2))
    # row 2 runs right to left under Train..Plan
    xs2 = [xs[4], xs[3], xs[2], xs[1]][::-1]
    xs2 = [xs[1], xs[2], xs[3], xs[4]]
    for lab, kind, sub, x in zip([r[0] for r in row2], [r[1] for r in row2], [r[2] for r in row2], xs2):
        o += box(x, y2, bw, bh, lab, kind, sub)
    o.append(path("M%.1f %.1f L%.1f %.1f" % (xs[4] + bw / 2, y1 + bh, xs2[3] + bw / 2, y2 - 2)))          # check -> infer
    for i in (3, 2, 1):
        o.append(arrow(xs2[i], y2 + bh / 2, xs2[i - 1] + bw + 2, y2 + bh / 2))
    # failed check returns to the step that wrote the script
    o.append(path("M%.1f %.1f C %.1f %.1f, %.1f %.1f, %.1f %.1f" % (xs[4] + bw / 2 + 20, y1, xs[4] + bw / 2 + 20, y1 - 18,
                                                                   xs[3] + bw / 2 + 10, y1 - 18, xs[3] + bw / 2 + 10, y1 - 2), "a a-dash"))
    o.append(text(xs[4] + 8, y1 - 8, "fails? back, up to 3×", "t-dim", size=10.5))
    # next iteration: Analyse -> Plan
    o.append(path("M%.1f %.1f L%.1f %.1f" % (xs2[0] + bw / 2, y2, xs[1] + bw / 2, y1 + bh + 2)))
    o.append(text(xs2[0] + bw / 2 + 8, (y1 + bh + y2) / 2 + 4, "next iteration (3 in all)", "t-dim", size=10.5))
    # after the last iteration
    o += box(xs[0], y2, bw, bh, "Test set", "person", "after the last iteration")
    o.append(text(xs[0], y2 + bh + 18, "The harness scores the best model once and writes the report.", "t-dim", size=10.5))
    # Panel B: the skill
    top = 262
    o.append(text(10, top + 22, "The skill: one agent, one long turn", "t", size=15, weight=700))
    o.append(text(10, top + 40, "The agent loads SKILL.md and decides for itself when to move on; the skill's scripts split the data and record every score.", "t-dim", size=11))
    ty = top + 58
    o.append('<rect class="b-turn" x="10" y="%.1f" width="520" height="150" rx="14"/>' % ty)
    o.append(text(24, ty + 22, "One model turn (up to 600 rounds)", "t", size=12.5, weight=600))
    chips = ["Plan", "Explore", "Represent", "Design", "Train", "Infer", "Check", "Analyse"]
    cw, ch, cg = 112, 32, 12
    for i, c in enumerate(chips):
        r, k = divmod(i, 4)
        cx, cy = 24 + k * (cw + cg), ty + 36 + r * (ch + 12)
        kind = "code" if c == "Check" else "model-skill"
        o.append('<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="8"/>' % ("b-code" if kind == "code" else "b-skill", cx, cy, cw, ch))
        o.append(text(cx + cw / 2, cy + ch / 2 + 4.5, c if c != "Check" else "Check (script)", "t", "middle", 12, 600))
    o.append(text(24, ty + 136, "Iterate 3 times; write lessons.md after any mistake; read it before each plan.", "t-dim", size=10.5))
    # skill document feeding the turn
    o += box(560, ty + 8, 130, 52, "SKILL.md", "code", "loaded on demand")
    o.append(arrow(560, ty + 34, 532, ty + 34))
    o += box(560, ty + 92, 130, 52, "Test set", "person", "handed over at the end")
    o.append(arrow(560, ty + 118, 532, ty + 118))
    return svg(W, H, o, "Diagram of the two methods: Agentomics-ML's fixed sequence of steps and checks, and the skill's single agent turn.")


# ── 2. Every run's score ───────────────────────────────────────────────────────────────────────────────────────────
def fig_scores():
    W, L, R = 700, 170, 680
    x0, x1 = 0.64, 0.94
    X = lambda v: L + (v - x0) / (x1 - x0) * (R - L)
    rh, head = 34, 26                       # row height; space for a tier heading
    top = 76
    ys, y = {}, top
    for tier in (TOP, MID):
        y += head
        for m in tier:
            ys[m] = y + rh / 2
            y += rh
    bottom = y
    H = bottom + 50
    o = legend(10, 18, SERIES, 168)
    for t in [0.65, 0.70, 0.75, 0.80, 0.85, 0.90]:
        o.append('<line class="g" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (X(t), top, X(t), bottom))
        o.append(text(X(t), bottom + 16, "%.2f" % t, "t-dim", "middle", 11))
    o.append(text((L + R) / 2, bottom + 36, "test AU-PRC (higher is better)", "t-dim", "middle", 11.5))
    o.append('<line class="sota" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (X(SOTA), top - 12, X(SOTA), bottom))
    o.append(text(X(SOTA) - 6, top - 16, "best hand-built model, 0.86", "t-dim", "end", 10.5))
    for name, tier in (("TOP-OF-LINE", TOP), ("MID-RANGE", MID)):
        hy = ys[tier[0]] - rh / 2 - head + 17
        o.append(text(10, hy, name, "t-cap", size=9.5, weight=700))
        if tier is MID:
            o.append('<line class="sep" x1="10" y1="%.1f" x2="%d" y2="%.1f"/>' % (hy - 15, R, hy - 15))
    for m in TOP + MID:
        y = ys[m]
        o.append(text(10, y + 4, short(m), "t", size=12.5))
        for j, (a, e) in enumerate(SERIES):
            ci = RUN_CI.get("%s|%s|%s" % (m, a, e))
            c = CELL.get((m, a, e))
            if not c or c["test_auprc"] is None:
                continue
            yy = y + (j - 1.5) * 5
            if ci:
                o.append('<line class="ci s-%s ser-%s-%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a, a, e, X(max(ci["lo"], x0)), yy, X(min(ci["hi"], x1)), yy))
            tip = "%s · %s · test AU-PRC %.3f%s · USD %.2f · %d min" % (
                short(m), NAME[(a, e)].lower(), c["test_auprc"],
                " (95%% CI %.3f–%.3f)" % (ci["lo"], ci["hi"]) if ci else "", c["cost"], round(c["time"]))
            o.append(marker(a, e, X(c["test_auprc"]), yy, 4.6, tip))
    return svg(W, H, o, "Dot plot: test AU-PRC of every run, by model, with 95% bootstrap intervals.")


# ── 3. The 18 pairs ────────────────────────────────────────────────────────────────────────────────────────────────
def fig_pairs():
    pairs = {(p["model"], p["effort"]): p for p in B["pairs"]}
    rows = [(m, e) for m in TOP + MID for e in ("none", "high")]
    lo = min(pairs[r]["lo"] for r in rows if r in pairs); hi = max(pairs[r]["hi"] for r in rows if r in pairs)
    x0, x1 = min(-0.15, lo - 0.01), max(0.2, hi + 0.01)
    W, L, R = 700, 210, 680
    X = lambda v: L + (v - x0) / (x1 - x0) * (R - L)
    rh, top = 22, 58
    H = top + len(rows) * rh + 60
    o = [text(X(0) - 8, 22, "← skill clearly better", "t-skill", "end", 12, 600),
         text(X(0) + 8, 22, "state machine clearly better →", "t-sm", "start", 12, 600),
         text(X(0) - 8, 40, "2 pairs", "t-dim", "end", 11), text(X(0) + 8, 40, "7 pairs", "t-dim", "start", 11)]
    for t in [-0.1, -0.05, 0, 0.05, 0.1, 0.15]:
        if x0 <= t <= x1:
            o.append('<line class="%s" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % ("zero" if t == 0 else "g", X(t), top - 6, X(t), top + len(rows) * rh))
            o.append(text(X(t), top + len(rows) * rh + 16, ("%+.2f" % t) if t else "0", "t-dim", "middle", 11))
    o.append(text((L + R) / 2, top + len(rows) * rh + 36, "state machine minus skill, test AU-PRC, with 95% bootstrap interval", "t-dim", "middle", 11.5))
    for i, (m, e) in enumerate(rows):
        y = top + i * rh + rh / 2
        if i == 2 * len(TOP):
            o.append('<line class="sep" x1="10" y1="%.1f" x2="%d" y2="%.1f"/>' % (y - rh / 2, R, y - rh / 2))
        o.append(text(10, y + 4, "%s · %s" % (short(m), e), "t", size=12))
        p = pairs.get((m, e))
        if not p:
            continue
        side = "sm" if p["lo"] > 0 else "skill" if p["hi"] < 0 else "tie"
        o.append('<line class="ci-w s-%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (side, X(p["lo"]), y, X(p["hi"]), y))
        verdict = {"sm": "state machine clearly ahead", "skill": "skill clearly ahead", "tie": "too close to call"}[side]
        sk, sm = CELL[(m, "skill", e)]["test_auprc"], CELL[(m, "sm", e)]["test_auprc"]
        tip = "%s · reasoning %s · skill %.3f, state machine %.3f · difference %+.3f (95%% CI %+.3f to %+.3f): %s" % (
            short(m), e, sk, sm, p["diff"], p["lo"], p["hi"], verdict)
        o.append('<circle class="f-%s hit" cx="%.1f" cy="%.1f" r="5" tabindex="0" role="img" aria-label="%s" data-tip="%s"/>'
                 % (side, X(p["diff"]), y, esc(tip), esc(tip)))
    return svg(W, H, o, "Paired comparison: state machine minus skill for each of the 18 model and reasoning pairs.")


# ── 4. Iterations ──────────────────────────────────────────────────────────────────────────────────────────────────
def at(m, a, e, k):
    c, after = CELL[(m, a, e)], ITER[(m, a, e)]["after"]
    x = after[k] if k < len(after) and after[k] else None
    if x is None:
        return c["test_auprc"]
    return None if x.get("none") else x.get("test_auprc")


def fig_iterations():
    W, H = 700, 330
    vals = [v for g in (TOP, MID) for a, e in SERIES for k in range(3)
            for v in [mean([x for x in (at(m, a, e, k) for m in g) if x is not None] or [1])]]
    y0, y1 = int(min(vals) * 20) / 20 - 0.01, 0.92
    o = legend(18, 22, SERIES, 168)
    panels = [("Top-of-line models", TOP, 50), ("Mid-range models", MID, 380)]
    pw, ptop, ph = 270, 70, 200
    for title, group, px in panels:
        X = lambda k: px + 20 + k * (pw - 40) / 2
        Y = lambda v: ptop + ph - (v - y0) / (y1 - y0) * ph
        o.append(text(px + pw / 2, ptop - 14, title, "t", "middle", 13, 700))
        for t in [v / 100 for v in range(50, 95, 5) if y0 <= v / 100 <= y1]:
            o.append('<line class="g" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (px, Y(t), px + pw, Y(t)))
            if px == 50:
                o.append(text(px - 6, Y(t) + 4, "%.2f" % t, "t-dim", "end", 11))
        o.append('<line class="sota" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (px, Y(SOTA), px + pw, Y(SOTA)))
        if px != 50:
            o.append(text(px + pw, Y(SOTA) - 5, "best hand-built model", "t-dim", "end", 10))
        for k in range(3):
            o.append(text(X(k), ptop + ph + 18, str(k + 1), "t-dim", "middle", 11))
        o.append(text(px + pw / 2, ptop + ph + 36, "iterations", "t-dim", "middle", 11.5))
        for a, e in SERIES:
            pts = []
            for k in range(3):
                xs = [v for v in (at(m, a, e, k) for m in group) if v is not None]
                if xs:
                    pts.append((X(k), Y(mean(xs)), k, mean(xs), len(xs)))
            o.append('<polyline class="ln s-%s ser-%s-%s%s" points="%s"/>' % (a, a, e, " dash" if e == "none" else "", " ".join("%.1f,%.1f" % p[:2] for p in pts)))
            for (x, y, k, v, n) in pts:
                tip = "%s · %s · after %d iteration%s: mean test AU-PRC %.3f (%d runs)" % (
                    title.replace(" models", ""), NAME[(a, e)].lower(), k + 1, "" if k == 0 else "s", v, n)
                o.append(marker(a, e, x, y, 4.4, tip))
    return svg(W, H, o, "Mean test AU-PRC after one, two and three iterations, by model tier and method.")


# ── 5. Cost and time ───────────────────────────────────────────────────────────────────────────────────────────────
def fig_cost():
    tot = {a: (sum(c["cost"] for c in D["cells"] if c["arm"] == a), sum(c["time"] for c in D["cells"] if c["arm"] == a) / 60)
           for a in ("skill", "sm")}
    W, H, L, R = 700, 170, 150, 640
    o = []
    groups = [("Cost, 18 runs", 0, lambda v: "USD %.0f" % v), ("Training time", 1, lambda v: "%.1f h" % v)]
    y = 26
    for title, idx, fmt in groups:
        mx = max(tot[a][idx] for a in tot)
        o.append(text(10, y + 26, title, "t", size=12.5, weight=600))
        for a in ("skill", "sm"):
            v = tot[a][idx]
            w = (R - L) * v / mx
            per = [c for c in D["cells"] if c["arm"] == a]
            tiers = []
            for tname, group in (("top-of-line", TOP), ("mid-range", MID)):
                cs = [c for c in per if c["model"] in group]
                if idx == 0:
                    tiers.append("%s USD %.2f a run" % (tname, mean(c["cost"] for c in cs)))
                else:
                    tiers.append("%s %d min a run" % (tname, round(mean(c["time"] for c in cs))))
            tip = "%s: %s in total · %s" % ("Skill" if a == "skill" else "State machine", fmt(v), " · ".join(tiers))
            o.append('<rect class="f-%s hit" x="%d" y="%.1f" width="%.1f" height="16" rx="4" tabindex="0" role="img" aria-label="%s" data-tip="%s"/>'
                     % (a, L, y, w, esc(tip), esc(tip)))
            o.append(text(L + w + 8, y + 13, "%s  %s" % (fmt(v), "skill" if a == "skill" else "state machine"), "t-dim", size=11.5))
            y += 22
        y += 22
    return svg(W, H, o, "Total cost and training time of the 18 skill runs and the 18 state-machine runs.")


# ── 6. Cost against score, every run ───────────────────────────────────────────────────────────────────────────────
def fig_costscore():
    import math
    W, L, R, T = 700, 70, 680, 50
    B_ = 330
    H = B_ + 56
    c0, c1 = 0.03, 100.0
    y0, y1 = 0.64, 0.94
    X = lambda v: L + (math.log10(v) - math.log10(c0)) / (math.log10(c1) - math.log10(c0)) * (R - L)
    Y = lambda v: B_ - (v - y0) / (y1 - y0) * (B_ - T)
    o = legend(10, 18, SERIES, 168)
    for t in [0.05, 0.1, 0.5, 1, 5, 10, 50]:
        o.append('<line class="g" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (X(t), T, X(t), B_))
        o.append(text(X(t), B_ + 16, ("%g" % t), "t-dim", "middle", 11))
    for t in [0.65, 0.70, 0.75, 0.80, 0.85, 0.90]:
        o.append('<line class="g" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (L, Y(t), R, Y(t)))
        o.append(text(L - 8, Y(t) + 4, "%.2f" % t, "t-dim", "end", 11))
    o.append('<line class="sota" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (L, Y(SOTA), R, Y(SOTA)))
    o.append(text(R, Y(SOTA) - 6, "best hand-built model", "t-dim", "end", 10))
    o.append(text((L + R) / 2, B_ + 36, "cost of the run, USD (log scale)", "t-dim", "middle", 11.5))
    o.append(text(14, (T + B_) / 2, "test AU-PRC", "t-dim", "middle", 11.5).replace("<text", '<text transform="rotate(-90 14 %.1f)"' % ((T + B_) / 2), 1))
    for c in D["cells"]:
        if c["test_auprc"] is None:
            continue
        a, e = c["arm"], c["effort"]
        tip = "%s · %s · test AU-PRC %.3f · USD %.2f · %d min · %d model calls" % (
            short(c["model"]), NAME[(a, e)].lower(), c["test_auprc"], c["cost"], round(c["time"]), c["calls"])
        o.append(marker(a, e, X(max(c["cost"], c0)), Y(c["test_auprc"]), 5, tip))
    return svg(W, H, o, "Scatter: the cost of every run against its test AU-PRC, on a log cost axis.")


# ── 7. How a run is tested (animated by figs/interact.html) ───────────────────────────────────────────────────────
# Drawn as data, not boxes: each table row is one microRNA–site pair, an input chip and a label chip.
# Groups carry the step classes the stepper switches: s1…s5 appear at their step, hl1…hl5 light up at their step,
# and tokens (tok-*) move. The step title is written into .step-title by the script.
def fig_protocol():
    W, H = 720, 400
    o = []
    o.append(text(W / 2, 30, "", "t step-title", "middle", 17, 700))
    o.append(text(W / 2, 50, "", "t-dim step-sub", "middle", 11.5))

    def rows(x, y, n, labels, cls_in, cls_lab, lab_txt=True, gap=24, w_in=74, w_lab=26):
        out = []
        for r in range(n):
            ry = y + r * gap
            out.append('<rect class="%s" x="%.1f" y="%.1f" width="%d" height="18" rx="4"/>' % (cls_in, x, ry, w_in))
            out.append('<rect class="%s" x="%.1f" y="%.1f" width="%d" height="18" rx="4"/>' % (cls_lab, x + w_in + 6, ry, w_lab))
            if lab_txt:
                out.append(text(x + w_in + 6 + w_lab / 2, ry + 13.5, str(labels[r]), "t", "middle", 11, 700))
        return out

    # ── training data (left)
    o.append('<g class="hl1 hl2">')
    o.append(text(20, 84, "Training data", "t", size=13, weight=700))
    o.append(text(20, 99, "8,140 pairs, with labels", "t-dim", size=10.5))
    o.append(text(20, 116, "input", "t-dim", size=9.5)); o.append(text(100, 116, "label", "t-dim", size=9.5))
    o += rows(20, 122, 5, [1, 0, 1, 1, 0], "r-in r-train", "r-lab")
    o += rows(20, 254, 2, [0, 1], "r-in r-val", "r-lab")
    o.append("</g>")
    o.append('<g class="s1">')
    o.append('<path class="brace s-skill" d="M128 122 q8 0 8 8 v42 q0 7 6 7 q-6 0 -6 7 v42 q0 8 -8 8" fill="none"/>')
    o.append(text(146, 183, "train 80%", "t-skill", size=11, weight=700))
    o.append('<path class="brace s-sm" d="M128 254 q6 0 6 6 v5 q0 5 5 5 q-5 0 -5 5 v5 q0 6 -6 6" fill="none"/>')
    o.append(text(146, 274, "validation 20%", "t-sm", size=11, weight=700))
    o.append("</g>")

    # ── the agent (middle)
    o.append('<g class="hl2 hl3 hl4">')
    o.append('<rect class="b-turn agent" x="258" y="96" width="200" height="200" rx="16"/>')
    o.append(text(358, 122, "The agent", "t", "middle", 14, 700))
    o.append(text(358, 138, "skill or Agentomics-ML", "t-dim", "middle", 10.5))
    o.append("</g>")
    o.append('<g class="s2">')
    for k in range(3):
        o.append('<rect class="b-code iter iter%d" x="%d" y="152" width="52" height="26" rx="7"/>' % (k + 1, 274 + k * 58))
        o.append(text(300 + k * 58, 169, "iter %d" % (k + 1), "t", "middle", 11.5, 600))
    o.append(text(358, 198, "", "t-dim val-read", "middle", 10.5))
    o.append(arrow(184, 178, 256, 178)); o.append(arrow(214, 270, 256, 214))
    o.append("</g>")

    # ── test set (right): inputs visible, labels under a lock
    o.append('<g class="hl0 hl3">')
    o.append(text(540, 84, "Test set", "t", size=13, weight=700))
    o.append(text(540, 99, "1,018 pairs, kept by the person", "t-dim", size=10.5))
    o.append(text(540, 116, "input", "t-dim", size=9.5)); o.append(text(620, 116, "label", "t-dim", size=9.5))
    o.append("</g>")
    o.append('<g class="tok tok-in hl3">')
    for r in range(4):
        o.append('<rect class="r-in r-test" x="540" y="%d" width="74" height="18" rx="4"/>' % (122 + r * 24))
    o.append(text(577, 228, "inputs", "t-dim", "middle", 9.5))
    o.append("</g>")
    o.append('<g class="tok tok-lab hl5">')
    for r, lab in enumerate([1, 0, 1, 0]):
        o.append('<rect class="r-lab r-hidden" x="620" y="%d" width="26" height="18" rx="4"/>' % (122 + r * 24))
        o.append(text(633, 135.5 + r * 24, str(lab), "t lab-val", "middle", 11, 700))
    o.append("</g>")
    o.append('<g class="lockg">')
    o.append('<rect class="lock-cover" x="616" y="118" width="34" height="98" rx="6"/>')
    o.append('<rect class="lock-body" x="624" y="162" width="18" height="14" rx="3"/>')
    o.append('<path class="lock-shackle" d="M627 162 v-5 a6 6 0 0 1 12 0 v5" fill="none"/>')
    o.append("</g>")

    # ── step 4: predictions, written once
    o.append('<g class="s4 tok tok-pred">')
    for r, pr in enumerate(["0.91", "0.12", "0.77", "0.34"]):
        o.append('<rect class="r-pred" x="472" y="%d" width="46" height="18" rx="4"/>' % (122 + r * 24))
        o.append(text(495, 135.5 + r * 24, pr, "t", "middle", 10.5, 700))
    o.append(text(495, 228, "predictions", "t-dim", "middle", 9.5))
    o.append("</g>")
    o.append('<g class="s4 once">')
    o.append('<rect class="b-person" x="296" y="226" width="124" height="24" rx="12"/>')
    o.append(text(358, 242, "predicts once, no retraining", "t", "middle", 10, 600))
    o.append("</g>")

    # ── step 5: scoring, row by row
    o.append('<g class="s5">')
    o.append('<rect class="b-code scorer" x="470" y="262" width="230" height="122" rx="14"/>')
    o.append(text(585, 284, "Scored by our code", "t", "middle", 12.5, 700))
    for r, mark in enumerate(["✓", "✓", "✓", "✗"]):
        o.append(text(632 + 0, 0, "", "t"))  # keeps row indexes aligned with the tokens' landing rows
    o.append(text(585, 370, "", "t score-read", "middle", 14, 700))
    o.append("</g>")
    o.append('<g class="s5 checks">')
    for r, (mark, ok) in enumerate([("✓", 1), ("✓", 1), ("✓", 1), ("✗", 0)]):
        o.append(text(668, 304 + r * 14 + 2, mark, "chk %s" % ("ok" if ok else "bad"), "middle", 12, 700))
    o.append("</g>")
    return svg(W, H, o, "Animation of how a run is tested: the run sees only the training data, split into train and validation; it iterates; then it receives the test inputs while the test labels stay locked; it predicts once; and its predictions are scored independently against the hidden labels.")


os.makedirs(OUT, exist_ok=True)
for name, fn in [("machines", fig_machines), ("scores", fig_scores), ("pairs", fig_pairs), ("iterations", fig_iterations), ("cost", fig_cost), ("costscore", fig_costscore)]:
    open(os.path.join(OUT, "skill-sm-%s.svg" % name), "w").write(fn())
    print("wrote", name)
# numbers the post quotes alongside the figures
final_above = sum(1 for c in D["cells"] if c["test_auprc"] is not None and c["test_auprc"] > SOTA)
print("final runs above %.2f: %d of %d" % (SOTA, final_above, sum(1 for c in D["cells"] if c["test_auprc"] is not None)))
