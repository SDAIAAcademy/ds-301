"""Numbers and figures for two teaching examples that sit beside the labs, not inside them.

    uv run python _tools/parallel_examples.py          (from labs/)

1. Day 1, session 3: a skewed positive predictor on the log scale. Synthetic commercial
   accounts of the utility (shops and offices) with their floor area; three fits and their
   readings per 10% and per doubling.
2. Day 4, session 2: time to an event with right-censoring. Eight smart meters by hand
   (naive medians against Kaplan-Meier), small enough to work on the board. The 1,200 meters of
   lab 4.2 and the figures drawn from them are in _tools/meter_figures.py.

Everything is synthetic and seeded; nothing reads the lab data, so no lab answer appears here.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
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


if __name__ == "__main__":
    log_predictor()
    survival_by_hand()
