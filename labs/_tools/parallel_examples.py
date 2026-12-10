"""Numbers and figures for two teaching examples that sit beside the labs, not inside them.

    uv run python _tools/parallel_examples.py          (from labs/)

1. Day 1, session 3: a skewed positive predictor on the log scale. Synthetic commercial
   accounts of Sahil Water (shops and offices) with their floor area; three fits and their
   readings per 10% and per doubling.
2. Day 2, session 3: time to an event with right-censoring. Eight smart meters by hand
   (naive medians against Kaplan-Meier), then a synthetic pilot of 400 meters of two makes,
   installed in waves and followed to the end of the year: Kaplan-Meier by make, a Cox model
   and a constant-hazard model written as a Poisson model with log time at risk as the offset.
   The Kaplan-Meier figure is printed as SVG for the slide.

Everything is synthetic and seeded; nothing reads the lab data, so no lab answer appears here.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.duration.hazard_regression import PHReg
from statsmodels.duration.survfunc import SurvfuncRight

SEED = 301


def log_predictor():
    print("=" * 70, "\n1. A skewed positive predictor: commercial accounts and floor area")
    g = np.random.default_rng(SEED + 900)
    n = 500
    area = np.round(np.exp(g.normal(np.log(120), 0.9, n)), 0).clip(15, None)
    log_m3 = 0.4 + 0.62 * np.log(area) + g.normal(0, 0.35, n)
    d = pd.DataFrame({"area_m2": area, "m3": np.round(np.exp(log_m3), 1)})
    print(f"floor area: min {d.area_m2.min():.0f}, median {d.area_m2.median():.0f} m2, mean {d.area_m2.mean():.0f}, max {d.area_m2.max():.0f}, skewness {d.area_m2.skew():.1f}")
    top = d.area_m2.nlargest(10).sum() / d.area_m2.sum()
    print(f"the largest 10 of {n} premises hold {100 * top:.0f}% of all floor area")

    lin = smf.ols("m3 ~ area_m2", d).fit()
    loglog = smf.ols("np.log(m3) ~ np.log(area_m2)", d).fit()
    levlog = smf.ols("m3 ~ np.log(area_m2)", d).fit()
    h = lin.get_influence().hat_matrix_diag
    print(f"straight fit: {lin.params['area_m2']:.4f} m3 per m2; the 5 highest-leverage premises hold {100 * np.sort(h)[-5:].sum() / h.sum():.0f}% of the total leverage")

    b = loglog.params["np.log(area_m2)"]
    lo, hi = loglog.conf_int().loc["np.log(area_m2)"]
    print(f"log-log: b = {b:.3f} ({lo:.3f} to {hi:.3f})")
    print(f"   10% more area: x{1.1 ** b:.4f} -> {100 * (1.1 ** b - 1):.1f}% more water; rule of thumb b x 10% = {10 * b:.1f}%")
    print(f"   doubling: x{2 ** b:.3f} -> {100 * (2 ** b - 1):.0f}% more water; reading b as % per doubling would say {100 * b:.0f}%")
    c = levlog.params["np.log(area_m2)"]
    print(f"level-log: c = {c:.2f} m3 per unit of log area")
    print(f"   10% more area: c x ln 1.1 = {c * np.log(1.1):.2f} m3; doubling: c x ln 2 = {c * np.log(2):.2f} m3; c/100 per 1% = {c / 100:.3f} m3")
    print(f"AIC on the log outcome, straight area against log area: {smf.ols('np.log(m3) ~ area_m2', d).fit().aic:.0f} against {loglog.aic:.0f}")
    print("Practice item: coefficient 0.50 on log area, log outcome, doubled area:",
          f"2^0.5 = {2 ** 0.5:.3f} ({100 * (2 ** 0.5 - 1):.0f}% more); exp(0.5) = {np.exp(0.5):.3f}; 0.5 x ln 2 = {0.5 * np.log(2):.3f}")


def km_table(t, e):
    """Kaplan-Meier by hand: one row per distinct event time."""
    t, e = np.asarray(t, float), np.asarray(e, int)
    rows, s = [], 1.0
    for u in np.unique(t[e == 1]):
        at_risk = int((t >= u).sum())
        d = int(((t == u) & (e == 1)).sum())
        s *= 1 - d / at_risk
        rows.append((u, at_risk, d, s))
    return pd.DataFrame(rows, columns=["week", "at_risk", "faults", "S"])


def km_median(tab):
    hit = tab[tab.S <= 0.5]
    return float(hit.week.iloc[0]) if len(hit) else float("nan")


def survival_by_hand():
    print("=" * 70, "\n2a. Eight smart meters by hand (fault = 1, still working at the cutoff = 0)")
    meters = pd.DataFrame({"meter": [f"M{i}" for i in range(1, 9)],
                           "weeks": [6, 9, 12, 15, 20, 26, 30, 40],
                           "fault": [1, 0, 1, 0, 1, 0, 1, 0]})
    print(meters.to_string(index=False))
    f = meters[meters.fault == 1].weeks
    print(f"drop the working meters: median of {len(f)} fault times = {f.median():.0f} weeks")
    print(f"count the cutoff as a fault: median of all 8 = {meters.weeks.median():.1f} weeks")
    print(f"share with a fault: {meters.fault.mean():.0%} (but follow-up differs from 9 to 40 weeks)")
    tab = km_table(meters.weeks, meters.fault)
    print(tab.round(3).to_string(index=False))
    print(f"Kaplan-Meier median: {km_median(tab):.0f} weeks")
    sf = SurvfuncRight(meters.weeks, meters.fault)
    assert np.allclose(sf.surv_prob, tab.S.values), "hand table differs from SurvfuncRight"
    assert sf.quantile(0.5) == km_median(tab)
    print("hand table equals statsmodels SurvfuncRight: yes")


def svg_km(curves, colors, labels, title):
    w, h, l, r, t, b = 720, 360, 70, 20, 20, 50
    X = lambda x: l + x / 52 * (w - l - r)
    Y = lambda y: h - b - y * (h - t - b)
    p = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}">',
         f'<rect x="{l}" y="{t}" width="{w - l - r}" height="{h - t - b}" fill="none" stroke="var(--line)"/>']
    for y in (0, 0.25, 0.5, 0.75, 1):
        p.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(y):.1f}" y2="{Y(y):.1f}" stroke="var(--line)" stroke-dasharray="3 4"/>')
        p.append(f'<text x="{l - 8}" y="{Y(y) + 5:.1f}" text-anchor="end" font-size="14" fill="var(--muted)">{y:g}</text>')
    for x in (0, 13, 26, 39, 52):
        p.append(f'<line x1="{X(x):.1f}" x2="{X(x):.1f}" y1="{h - b}" y2="{h - b + 5}" stroke="var(--muted)"/>')
        p.append(f'<text x="{X(x):.1f}" y="{h - b + 22}" text-anchor="middle" font-size="14" fill="var(--muted)">{x}</text>')
    p.append(f'<text x="{(l + w - r) / 2:.0f}" y="{h - 6}" text-anchor="middle" font-size="14" fill="var(--muted)">weeks since installation</text>')
    p.append(f'<text x="16" y="{(t + h - b) / 2:.0f}" text-anchor="middle" font-size="14" fill="var(--muted)" transform="rotate(-90 16 {(t + h - b) / 2:.0f})">share still without a fault</text>')
    p.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(0.5):.1f}" y2="{Y(0.5):.1f}" stroke="var(--muted)" stroke-width="1.5"/>')
    for k, ((tt, ss), col, lab) in enumerate(zip(curves, colors, labels)):
        pts, prev = [f"{X(0):.1f},{Y(1):.1f}"], 1.0
        for a, s in zip(tt, ss):
            pts += [f"{X(a):.1f},{Y(prev):.1f}", f"{X(a):.1f},{Y(s):.1f}"]
            prev = s
        pts.append(f"{X(52):.1f},{Y(prev):.1f}")
        p.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="3"/>')
        p.append(f'<text x="{X(53) - 4:.1f}" y="{Y(prev) + (22 if k else -8):.1f}" text-anchor="end" font-size="15" fill="{col}">{lab}</text>')
    p.append("</svg>")
    return "\n".join(p)


def survival_pilot():
    print("=" * 70, "\n2b. A pilot of 400 meters of two makes, installed in waves, followed to week 52 of the year")
    g = np.random.default_rng(SEED + 901)
    n = 400
    make = np.repeat(["A", "B"], n // 2)
    installed = g.integers(1, 41, n)              # calendar week of installation
    follow = 52 - installed + 1                     # weeks under observation by the cutoff
    hazard = np.where(make == "B", 1.6, 1.0) * 0.012
    fault_after = g.exponential(1 / hazard)        # weeks from installation to the first fault
    event = (fault_after <= follow).astype(int)
    t = np.where(event == 1, np.ceil(fault_after), follow).astype(float)
    d = pd.DataFrame({"make": make, "t": t, "event": event, "follow": follow})
    print(f"faults {event.sum()} of {n}; still working at the cutoff {n - event.sum()}; follow-up {follow.min()} to {follow.max()} weeks")
    for m, gm in d.groupby("make"):
        f = gm[gm.event == 1].t
        tab = km_table(gm.t, gm.event)
        s26 = tab[tab.week <= 26].S.iloc[-1]
        print(f"make {m}: {gm.event.sum()} faults of {len(gm)}; naive median of fault times {f.median():.0f} weeks;"
              f" KM still working at 26 weeks {s26:.2f}; KM median {km_median(tab):.0f}")
    cox = PHReg.from_formula("t ~ C(make)", d, status=d.event.values, ties="efron").fit()
    hr, (lo, hi) = np.exp(cox.params[0]), np.exp(cox.conf_int()[0])
    print(f"Cox hazard ratio, make B against A: {hr:.2f} ({lo:.2f} to {hi:.2f}); planted 1.6")
    ex = smf.glm("event ~ C(make)", d, family=sm.families.Poisson(), offset=np.log(d.t)).fit()
    lo2, hi2 = np.exp(ex.conf_int().iloc[1])
    print(f"constant hazard (Poisson, offset log weeks at risk): {np.exp(ex.params.iloc[1]):.2f} ({lo2:.2f} to {hi2:.2f});"
          f" make A {1000 * np.exp(ex.params.iloc[0]):.1f} faults per 1,000 meter-weeks")
    wrong = smf.logit("event ~ C(make)", d).fit(disp=0)
    print(f"for contrast, logistic on 'faulted by the cutoff', ignoring time: odds ratio {np.exp(wrong.params.iloc[1]):.2f}")
    curves = []
    for m in ("A", "B"):
        gm = d[d.make == m]
        tab = km_table(gm.t, gm.event)
        curves.append((tab.week.values, tab.S.values))
    print("<!--FIG:km_pilot-->")
    print(svg_km(curves, ["var(--teal)", "var(--coral)"], ["make A", "make B"],
                 "Kaplan-Meier curves of 400 pilot meters: make B falls faster than make A; the horizontal line marks half still working"))
    print("<!--/FIG:km_pilot-->")


if __name__ == "__main__":
    log_predictor()
    survival_by_hand()
    survival_pilot()
