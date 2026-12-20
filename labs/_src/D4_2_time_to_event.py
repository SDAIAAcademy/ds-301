# %% [markdown]
# # Lab 4.2 · Meters to their first fault
#
# Day 4 · Session 2 (Time to an event: censoring and survival curves) · 25 min.
#
# The asset manager must choose the make for the next 20,000 smart meters. A pilot installed 1,200 meters of makes A and B in waves over 78 weeks, in indoor boxes and in kerbside boxes, and read every meter once, at the end of week 104. Some meters had a fault; most were still working at the reading; a few were taken out for reasons unrelated to faults (an account closed, a building demolished). She asks: "How long does a meter last before its first fault, and does make B fail sooner?" You find out why the two quick answers are too short, draw the Kaplan-Meier curve by hand, fit a first hazard model and write two sentences she can use.
#
# **Use and estimand.** Descriptive: for each make in the pilot, the share of meters still without a fault at each week since installation and its median; and the ratio of the weekly fault rates of make B and make A at equal site.
#
# **AI policy.** AI-off for the Kaplan-Meier table and the reading of the hazard ratio, with each number checked against the printed output. The hint-only tutor may help with the plot and the stretch item; it never writes model code.
#
# **Reference state.** `data/meters.csv`, loaded fresh. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Who was followed, and for how long (4')
# - [ ] 2 · Two quick medians, both too short (5')
# - [ ] 3 · The Kaplan-Meier curve by hand (6')
# - [ ] 4 · A first hazard model (6')
# - [ ] 5 · Two sentences for the asset manager (4')
# - [ ] ✱ Stretch · Does the hazard ratio stay the same over time?

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-301.git"
    if not Path("/content/ds-301").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-301"], check=True)
    os.chdir("/content/ds-301/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("water.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.duration.hazard_regression import PHReg
from statsmodels.duration.survfunc import SurvfuncRight
import water as U
print("mode:", U.MODE)

m = U.meters()
print(m.head().to_string(index=False))
print(m["status"].value_counts().to_string())

# %% [markdown]
# ## 1 · Who was followed, and for how long (4')
#
# `weeks` counts from a meter's installation to its first fault, to its removal or to the cutoff, whichever came first. Only `status == "fault"` is an event. A meter still working at the cutoff, or removed while working, is **censored**: we know it went at least `weeks` without a fault, and nothing after that.
#
# ✏️ **Exercise** · Return a copy of `m` with a column `event` (1 for a fault, 0 otherwise).

# %%
def add_event(m):
    # BEGIN SOLUTION
    out = m.copy()
    out["event"] = (out["status"] == "fault").astype(int)
    return out
    # END SOLUTION


# %%
try:
    m = add_event(m)
except NotImplementedError:
    m = m.assign(event=U.reference("d4_2", "event"))
U.keep("d4_2", "event", m["event"].to_numpy())
follow = m.groupby("make").agg(meters=("event", "size"), faults=("event", "sum"), median_weeks_followed=("weeks", "median"))
follow["censored"] = follow["meters"] - follow["faults"]
follow["censored_share"] = (follow["censored"] / follow["meters"]).round(3)
print(follow.to_string())
U.check(int(m["event"].sum()) == int((m["status"] == "fault").sum()) and set(m["event"].unique()) <= {0, 1},
        "one event per fault; working and removed meters are censored")

# %% [markdown]
# **Look at.** 63% of the make A meters and 48% of the make B meters are censored. They are not missing: each one tells you that the meter lasted at least its `weeks`. The meters installed late in the pilot can be followed for at most 26 weeks.

# %% [markdown]
# ## 2 · Two quick medians, both too short (5')
#
# ✏️ **Exercise** · Return a DataFrame indexed by make with two columns: `faults_only`, the median of `weeks` among the meters that had a fault, and `end_as_fault`, the median of `weeks` over all meters, as if every meter's last week were a fault.

# %%
def quick_medians(m):
    # BEGIN SOLUTION
    return pd.DataFrame({"faults_only": m[m["event"] == 1].groupby("make")["weeks"].median(),
                         "end_as_fault": m.groupby("make")["weeks"].median()})
    # END SOLUTION


# %%
try:
    quick = quick_medians(m)
except NotImplementedError:
    quick = U.reference("d4_2", "quick")
U.keep("d4_2", "quick", quick)
print(quick.to_string())

# %% [markdown]
# **Look at.** Both are biased downwards. A meter can only have a recorded fault before the cutoff, so the meters installed late contribute only short fault times: averaging the finished lifetimes keeps the short ones and drops the long ones. Counting the cutoff as a fault invents faults that did not happen. Neither number answers the asset manager.

# %% [markdown]
# ## 3 · The Kaplan-Meier curve by hand (6')
#
# At each week with a fault, the share still without a fault is multiplied by (1 − faults ÷ meters still at risk). A censored meter stays at risk until its last week, then leaves without a step.
#
# ✏️ **Exercise** · Write `km_table(t, e)` returning one row per distinct fault week with the columns `week`, `at_risk`, `faults` and `S` (the share still without a fault after that week).

# %%
def km_table(t, e):
    # BEGIN SOLUTION
    t, e = np.asarray(t, float), np.asarray(e, int)
    rows, s = [], 1.0
    for u in np.unique(t[e == 1]):
        at_risk = int((t >= u).sum())
        d = int(((t == u) & (e == 1)).sum())
        s *= 1 - d / at_risk
        rows.append((u, at_risk, d, s))
    return pd.DataFrame(rows, columns=["week", "at_risk", "faults", "S"])
    # END SOLUTION


# %%
def km_median(tab):
    hit = tab[tab["S"] <= 0.5]
    return float(hit["week"].iloc[0]) if len(hit) else float("nan")


def s_at(tab, week):
    before = tab[tab["week"] <= week]
    return float(before["S"].iloc[-1]) if len(before) else 1.0


try:
    tabs = {mk: km_table(g["weeks"], g["event"]) for mk, g in m.groupby("make")}
except NotImplementedError:
    tabs = {mk: U.reference("d4_2", f"km_{mk}") for mk in ("A", "B")}
for mk, tab in tabs.items():
    U.keep("d4_2", f"km_{mk}", tab)
km = pd.DataFrame({"median_weeks": {mk: km_median(t) for mk, t in tabs.items()},
                   "still_working_52": {mk: round(s_at(t, 52), 3) for mk, t in tabs.items()},
                   "still_working_78": {mk: round(s_at(t, 78), 3) for mk, t in tabs.items()}})
print(km.to_string())
sf = {mk: SurvfuncRight(g["weeks"], g["event"]) for mk, g in m.groupby("make")}
U.check(all(np.allclose(sf[mk].surv_prob, tabs[mk]["S"].to_numpy()) for mk in tabs),
        "your table equals statsmodels' Kaplan-Meier estimate (SurvfuncRight) for both makes")

plt = U.plt()
fig, ax = plt.subplots()
for mk, col in (("A", "#3a7ca5"), ("B", "#d1495b")):
    tab = tabs[mk]
    ax.step(np.r_[0, tab["week"]], np.r_[1, tab["S"]], where="post", color=col, label=f"make {mk}")
ax.axhline(0.5, color="grey", lw=1)
ax.set_xlabel("weeks since installation"); ax.set_ylabel("share still without a fault"); ax.set_ylim(0, 1.02)
ax.legend(); plt.show()

# %% [markdown]
# **Look at.** Compare the Kaplan-Meier medians with step 2: the quick medians were about half to 70% as long. The right end of each curve rests on few meters (print `tabs["A"].tail()`), so its steps are larger and less certain.

# %% [markdown]
# ## 4 · A first hazard model (6')
#
# The **hazard** is the fault rate among the meters still at risk: faults per meter-week. A Cox model compares the hazards of groups as a ratio and leaves the shape of the hazard over time free.
#
# ✏️ **Exercise** · Fit `PHReg.from_formula("weeks ~ C(make) + C(site)", m, status=m["event"].to_numpy(), ties="efron")` and return a DataFrame indexed by the model's term names (`fit.model.exog_names`) with columns `hazard_ratio`, `low` and `high` (the 95% interval).

# %%
def cox_table(m):
    # BEGIN SOLUTION
    fit = PHReg.from_formula("weeks ~ C(make) + C(site)", m, status=m["event"].to_numpy(), ties="efron").fit()
    ci = np.exp(fit.conf_int())
    return pd.DataFrame({"hazard_ratio": np.exp(fit.params), "low": ci[:, 0], "high": ci[:, 1]}, index=fit.model.exog_names)
    # END SOLUTION


# %%
try:
    cox = cox_table(m)
except NotImplementedError:
    cox = U.reference("d4_2", "cox")
U.keep("d4_2", "cox", cox)
print(cox.round(2).to_string())

# the same comparison as a constant hazard: a Poisson model of the fault flag with log weeks at risk as the offset (Day 2)
po = smf.glm("event ~ C(make) + C(site)", m, family=sm.families.Poisson(), offset=np.log(m["weeks"])).fit()
po_ci = np.exp(po.conf_int())
print(f"\nPoisson, offset log weeks at risk: make B {np.exp(po.params['C(make)[T.B]']):.2f} "
      f"({po_ci.loc['C(make)[T.B]', 0]:.2f} to {po_ci.loc['C(make)[T.B]', 1]:.2f}); "
      f"make A indoor {1000 * np.exp(po.params['Intercept']):.1f} faults per 1,000 meter-weeks")
lg = smf.logit("event ~ C(make) + C(site)", m).fit(disp=0)
print(f"for contrast, logistic on 'faulted by the reading', which ignores time: odds ratio {np.exp(lg.params['C(make)[T.B]']):.2f}")
U.check(1.2 < cox.loc["C(make)[T.B]", "hazard_ratio"] < 2.5 and cox.loc["C(make)[T.B]", "low"] > 1,
        "make B has a higher weekly fault rate than make A, and the interval excludes 1")

# %% [markdown]
# **Look at.** The Cox and Poisson ratios agree closely here; the Poisson model assumes the hazard is the same at every age, the Cox model does not. The logistic odds ratio answers another question: "faulted by the reading", which mixes in how long each meter happened to be followed.

# %% [markdown]
# ## 5 · Two sentences for the asset manager (4')
#
# ✏️ **Exercise** · Complete `write_explain()` to return at most 80 words: the Kaplan-Meier median of each make (whole weeks, as printed in step 3) and make B's hazard ratio with its interval (two decimals, as printed in step 4). Use the words "censored" and "hazard".

# %%
def write_explain():
    # BEGIN SOLUTION
    hr = cox.loc["C(make)[T.B]"]
    return (f"Half of the make B meters had a first fault by week {km.loc['B', 'median_weeks']:.0f} after installation, against week "
            f"{km.loc['A', 'median_weeks']:.0f} for make A, counting the meters still working as censored, not as faults or as missing. "
            f"At equal site, make B's weekly fault hazard is {hr['hazard_ratio']:.2f} times make A's "
            f"(95% interval {hr['low']:.2f} to {hr['high']:.2f}), in this pilot.")
    # END SOLUTION


# %%
try:
    EXPLAIN = write_explain()
except NotImplementedError:
    EXPLAIN = U.reference("d4_2", "explain")
U.keep("d4_2", "explain", EXPLAIN)
print(EXPLAIN)
hr_b = cox.loc["C(make)[T.B]"]
U.text_check(EXPLAIN, {"make A median": f"{km.loc['A', 'median_weeks']:.0f}", "make B median": f"{km.loc['B', 'median_weeks']:.0f}",
                       "hazard ratio": f"{hr_b['hazard_ratio']:.2f}", "interval": f"{hr_b['low']:.2f} to {hr_b['high']:.2f}"},
             ["censored", "hazard"], max_words=80)

# %% [markdown]
# ## ✱ Stretch · Does the hazard ratio stay the same over time?
#
# A Cox model assumes the ratio of the two makes' hazards is the same at every age. Fit it twice: on the first 52 weeks (every meter censored at week 52 at the latest) and on the meters still at risk after week 52 (entry at week 52). Similar ratios support the assumption.

# %%
def stretch():
    # BEGIN SOLUTION
    early = m.assign(w=np.minimum(m["weeks"], 52), e=np.where(m["weeks"] <= 52, m["event"], 0))
    f1 = PHReg.from_formula("w ~ C(make) + C(site)", early, status=early["e"].to_numpy(), ties="efron").fit()
    late = m[m["weeks"] > 52]
    f2 = PHReg.from_formula("weeks ~ C(make) + C(site)", late, status=late["event"].to_numpy(),
                            entry=np.full(len(late), 52.0), ties="efron").fit()
    for label, f in (("weeks 1 to 52", f1), (f"after week 52 ({len(late)} meters)", f2)):
        lo, hi = np.exp(f.conf_int()[0])
        print(f"{label}: make B hazard ratio {np.exp(f.params[0]):.2f} ({lo:.2f} to {hi:.2f})")
    print("Overlapping intervals: no evidence that the ratio changes with age; the later one is wide because few meters remain.")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %%
tr = U.truth()["meters"]
U.note(f"Checked against the truth: the generator's hazard ratios are {tr['hazard_ratio']['make B']} for make B and {tr['hazard_ratio']['kerbside box']} for kerbside boxes; "
       f"the fitted ones are {cox.loc['C(make)[T.B]', 'hazard_ratio']:.2f} and {cox.loc['C(site)[T.kerbside]', 'hazard_ratio']:.2f}, each inside its interval.",
       f"Checked: the true medians are {tr['true_median_weeks']['A']} weeks (make A) and {tr['true_median_weeks']['B']} (make B); "
       f"Kaplan-Meier gives {km.loc['A', 'median_weeks']:.0f} and {km.loc['B', 'median_weeks']:.0f}, the quick medians far less.",
       "Not checked from the data: that removals are unrelated to faults. Here it is true by construction; in real records ask why each meter left.")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is the median of the fault times alone too short?
#    <details><summary>Answer</summary>Only faults before the reading are recorded, and the meters installed late can only show short fault times; the meters that lasted longest are the censored ones it leaves out.</details>
# 2. A meter was removed in week 30, still working, because the building was demolished. How does Kaplan-Meier use it?
#    <details><summary>Answer</summary>It counts as at risk up to week 30, then leaves without a step: censored. That is fair only if the removal had nothing to do with the meter's condition.</details>
# 3. The Cox hazard ratio for make B is about 1.7. Does a make B meter last 1.7 times shorter?
#    <details><summary>Answer</summary>No. The ratio compares weekly fault rates among meters still working; the medians come from the survival curves (here about 56 against 81 weeks).</details>
#
# ## Carry forward
#
# A lifetime question can be a capstone brief of your own: say what is censored, draw the curve, then model the hazard.
