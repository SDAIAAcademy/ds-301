"""Numbers and figures quoted on the slides of Day 4, session 2, from the lab 4.2 data.

    uv run python _tools/meter_figures.py          (from labs/)

Reads data/meters.csv, the 1,200 pilot smart meters of lab 4.2, and prints the numbers the slides
quote and the Kaplan-Meier figure as SVG. The lab computes the same numbers as exercises; this
script exists so that a trainer can check every number on the slides in one run.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.duration.hazard_regression import PHReg
from statsmodels.duration.survfunc import SurvfuncRight

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import water as U  # noqa: E402


def km(t, e):
    sf = SurvfuncRight(np.asarray(t, float), np.asarray(e, int))
    return sf.surv_times, sf.surv_prob, sf


def s_at(times, prob, week):
    before = prob[times <= week]
    return float(before[-1]) if len(before) else 1.0


def svg_km(curves, colors, labels, title, medians=()):
    w, h, l, r, t, b = 720, 360, 70, 20, 20, 50
    X = lambda x: l + x / 104 * (w - l - r)
    Y = lambda y: h - b - y * (h - t - b)
    p = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}">',
         f'<rect x="{l}" y="{t}" width="{w - l - r}" height="{h - t - b}" fill="none" stroke="var(--line)"/>']
    for y in (0, 0.25, 0.5, 0.75, 1):
        p.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(y):.1f}" y2="{Y(y):.1f}" stroke="var(--line)" stroke-dasharray="3 4"/>')
        p.append(f'<text x="{l - 8}" y="{Y(y) + 5:.1f}" text-anchor="end" font-size="14" fill="var(--muted)">{y:g}</text>')
    for x in (0, 26, 52, 78, 104):
        p.append(f'<line x1="{X(x):.1f}" x2="{X(x):.1f}" y1="{h - b}" y2="{h - b + 5}" stroke="var(--muted)"/>')
        p.append(f'<text x="{X(x):.1f}" y="{h - b + 22}" text-anchor="middle" font-size="14" fill="var(--muted)">{x}</text>')
    p.append(f'<text x="{(l + w - r) / 2:.0f}" y="{h - 6}" text-anchor="middle" font-size="14" fill="var(--muted)">weeks since installation</text>')
    p.append(f'<text x="16" y="{(t + h - b) / 2:.0f}" text-anchor="middle" font-size="14" fill="var(--muted)" transform="rotate(-90 16 {(t + h - b) / 2:.0f})">share still without a fault</text>')
    p.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(0.5):.1f}" y2="{Y(0.5):.1f}" stroke="var(--muted)" stroke-width="1.5"/>')
    for med, col in zip(medians, colors):
        p.append(f'<line x1="{X(med):.1f}" x2="{X(med):.1f}" y1="{Y(0.5):.1f}" y2="{h - b}" stroke="{col}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        p.append(f'<text x="{X(med) + 6:.1f}" y="{h - b - 8}" font-size="14" fill="{col}">{med:g}</text>')
    for k, ((tt, ss, end), col, lab) in enumerate(zip(curves, colors, labels)):
        pts, prev = [f"{X(0):.1f},{Y(1):.1f}"], 1.0
        for a, s in zip(tt, ss):
            pts += [f"{X(a):.1f},{Y(prev):.1f}", f"{X(a):.1f},{Y(s):.1f}"]
            prev = s
        pts.append(f"{X(end):.1f},{Y(prev):.1f}")
        p.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="3"/>')
        at = float(ss[tt <= 66][-1]) if (tt <= 66).any() else 1.0  # label each curve where it is at week 66
        p.append(f'<text x="{X(66):.1f}" y="{Y(at) + (24 if k else -10):.1f}" text-anchor="middle" font-size="15" fill="{col}">{lab}</text>')
    p.append("</svg>")
    return "\n".join(p)


def main():
    m = U.meters()
    m["event"] = (m["status"] == "fault").astype(int)
    print("status:", m["status"].value_counts().to_dict(), "| follow-up", int((104 - m.installed_week).min()), "to", int((104 - m.installed_week).max()), "weeks")
    print("by make:", m.groupby("make").agg(n=("event", "size"), faults=("event", "sum")).to_dict())

    # finished lifetimes only, by installation cohort
    m["cohort"] = pd.cut(m["installed_week"], [0, 26, 52, 78], labels=["weeks 1-26", "weeks 27-52", "weeks 53-78"])
    f = m[m.event == 1]
    print("median fault week among meters with a fault, by installation cohort:", f.groupby("cohort", observed=True)["weeks"].median().to_dict())
    print("longest possible follow-up by cohort:", (104 - m.groupby("cohort", observed=True)["installed_week"].min()).to_dict())

    curves, rows, meds = [], {}, []
    for mk in ("A", "B"):
        g = m[m.make == mk]
        tt, ss, sf = km(g.weeks, g.event)
        curves.append((tt, ss, float(g.weeks.max())))
        meds.append(float(sf.quantile(0.5)))
        risk = {w: int((g.weeks >= w).sum()) for w in (1, 26, 52, 78, 100)}
        rows[mk] = {"KM median": sf.quantile(0.5), "S52": round(s_at(tt, ss, 52), 3), "S78": round(s_at(tt, ss, 78), 3),
                    "faults only median": float(g[g.event == 1].weeks.median()), "end as fault median": float(g.weeks.median()),
                    "at risk": risk, "faults per 1000 meter-weeks": round(1000 * g.event.sum() / g.weeks.sum(), 2),
                    "meter-weeks": int(g.weeks.sum())}
    for mk, r in rows.items():
        print("make", mk, r)

    # informative removal: what if the 64 removed meters had in fact been taken out for a suspected fault
    for mk in ("A", "B"):
        g = m[m.make == mk]
        e2 = ((g.status == "fault") | (g.status == "removed")).astype(int)
        print(f"make {mk}: KM median if removals were faults {SurvfuncRight(g.weeks, e2).quantile(0.5)}")

    cox = PHReg.from_formula("weeks ~ C(make) + C(site)", m, status=m["event"].to_numpy(), ties="efron").fit()
    ci = np.exp(cox.conf_int())
    for i, n in enumerate(cox.model.exog_names):
        print(f"Cox {n}: {np.exp(cox.params[i]):.2f} ({ci[i, 0]:.2f} to {ci[i, 1]:.2f})")
    po = smf.glm("event ~ C(make) + C(site)", m, family=sm.families.Poisson(), offset=np.log(m["weeks"])).fit()
    pci = np.exp(po.conf_int())
    print(f"Poisson offset log weeks: make B {np.exp(po.params['C(make)[T.B]']):.2f} ({pci.loc['C(make)[T.B]', 0]:.2f} to {pci.loc['C(make)[T.B]', 1]:.2f}); "
          f"kerbside {np.exp(po.params['C(site)[T.kerbside]']):.2f}")
    lg = smf.logit("event ~ C(make) + C(site)", m).fit(disp=0)
    print(f"logistic odds ratio make B {np.exp(lg.params['C(make)[T.B]']):.2f}")

    early = m.assign(w=np.minimum(m["weeks"], 52), e=np.where(m["weeks"] <= 52, m["event"], 0))
    f1 = PHReg.from_formula("w ~ C(make) + C(site)", early, status=early["e"].to_numpy(), ties="efron").fit()
    late = m[m["weeks"] > 52]
    f2 = PHReg.from_formula("weeks ~ C(make) + C(site)", late, status=late["event"].to_numpy(), entry=np.full(len(late), 52.0), ties="efron").fit()
    for label, fit in (("weeks 1-52", f1), (f"after 52 ({len(late)} meters)", f2)):
        lo, hi = np.exp(fit.conf_int()[0])
        print(f"{label}: make B {np.exp(fit.params[0]):.2f} ({lo:.2f} to {hi:.2f})")

    print("<!--FIG:km_meters-->")
    print(svg_km(curves, ["var(--teal)", "var(--coral)"], ["make A", "make B"],
                 "Kaplan-Meier curves of 1,200 pilot meters: make B falls below half still working at week 56, make A at week 81; the horizontal line marks half",
                 medians=meds))
    print("<!--/FIG:km_meters-->")


if __name__ == "__main__":
    main()
