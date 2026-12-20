---
course: "Regression and Generalised Linear Modelling"
code: "DS-301"
version: "2027.5.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-301/slides/day4.html"
---

# Regression and Generalised Linear Modelling

## Day 4: Clusters, lifetimes and many predictors

Districts of very different sizes, meters followed to their first fault, 120 candidate predictors, and a report people can read

#### [day4#title] Clusters, lifetimes and many predictors

*SDAIA Academy · Regression and Generalised Linear Modelling*

Day 4: Districts of very different sizes, meters followed to their first fault, 120 candidate predictors, and a report people can read

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-301

#### [day4#agenda] Clusters, lifetimes and many predictors

*Today*

- **Session 1 · Clustered data**: Households in one district share more than the model knows, so a district-level effect has far fewer independent pieces of evidence than rows
- **Session 2 · Time to an event: censoring and survival curves**: A meter still working at the reading is censored, not failed: a Kaplan-Meier curve keeps it, and a hazard model compares fault rates
- **Session 3 · Penalised regression**: With many correlated predictors, a penalty trades a little bias for stability; which predictors it keeps is itself uncertain
- **Session 4 · Reporting a model**: A model report says what was asked, what was fitted, how it was checked and what the numbers do not mean

#### [day4#review-day3] Which line belongs in a diagnosis log?

*Review of Day 3*

**Question:** A colleague's logistic model of meter faults is ready for review. Which entry would an assessor accept?

- A. The residuals looked a bit off, so I added a log term
- B. No problems: the model converged without warnings
- C. Missing curve: 6 of 20 binned residuals against meter age outside the 2-SE band; with a spline in age, 1 of 20
- D. AIC fell by 40, so the model is right

### Session 1: Clustered data

#### [day4#s1] Clustered data

*Session 1*

- Identify the unit at which a predictor varies
- Compute standard errors clustered by district
- Explain why clustering widens some intervals and not others

Course map: Day 4 of 4, session 1 of 4

#### [day4#programme-question] Do the 13 programme districts use less water? The naive answer is suspiciously sure

*The case*

- **−7.8%** programme against other districts, at equal size, band and temperature
- **±0.6** points: the naive 95% interval from 40,000 bills

Pressure management is decided per district. How many pieces of evidence are there: 40,000 or 30?

#### [day4#unit-of-variation] Ask first where each predictor varies: within districts or only between them

*Where each predictor varies*

| Predictor | Varies | Evidence comes from |
| --- | --- | --- |
| household size | within every district | thousands of household comparisons |
| tariff band | within every district | thousands of household comparisons |
| temperature | by month | months in every district |
| pressure programme | only between districts | 13 districts against 17 |

#### [day4#shared-district] Households in one district share pressure, network and neighbourhood

*Why the rows are not independent*

- Each district has its own level of consumption the model does not know.
- Every household in it carries the same deviation.
- 9,423 bills from D17 repeat one district's deviation 9,423 times.

- **How much wider.** The design effect: with m bills per district and a share ρ of variance between districts, the variance grows by about 1 + (m − 1)ρ. With m ≈ 1,300 and ρ ≈ 0.07, about 90.

#### [day4#clustered-se] Clustered errors let residuals within a district be correlated in any way

*Errors by district*

```python
fit = smf.ols(FORMULA, data=b).fit(
    cov_type="cluster",
    cov_kwds={"groups": pd.factorize(b["district"])[0]})
```

- The estimates do not change; only their standard errors.
- They assume districts independent of each other, nothing within them.
- In R: `sandwich::vcovCL(fit, cluster = ~district)`.

#### [day4#ratios] The programme's standard error grows 13.7 times; household size's does not grow at all

*Term by term*

Figure: Clustered over naive standard errors.

#### [day4#interval-changes] The programme's interval, naive and clustered by district

*The honest interval*

- **Naive.** −8.3% to −7.2%. A planner would budget on it.
- **Clustered by district.** −15.3% to +0.5%. A planner would ask for more districts or a trial.

> **What goes wrong.** Reporting the naive interval for a district-level policy is the most common error in utility analyses: the precision of 40,000 rows for a question that 30 districts answer.

#### [day4#check-cluster] Which interval widens most?

*Checkpoint*

**Question:** A model of 50,000 students' scores in 80 schools has two predictors: hours of homework (per student) and a new curriculum (per school). You switch to errors clustered by school. What happens?

- A. Both coefficients change, and both intervals widen
- B. The curriculum's interval widens far more than homework's, and neither estimate changes
- C. Homework's interval widens most, because it has more variation
- D. Nothing much: with 50,000 students clustering does not matter

#### [day4#lab-4-1] Clustered standard errors

Lab 4.1 · 25 min

Estimate the consumption difference of pressure-managed districts with naive and district-clustered standard errors side by side, and explain why the interval widens many times for the district-level term and little for household size.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D4_1_clustered_errors.ipynb)

- [ ] Which predictors vary by household and which by district (4 min)
- [ ] The naive fit (4 min)
- [ ] Errors clustered by district (6 min)
- [ ] The ratio of standard errors, term by term (6 min)
- [ ] Two sentences that explain the change (5 min)
- [ ] ✱ Stretch: Resample whole districts and compare the bootstrap interval

### Session 2: Time to an event: censoring and survival curves

#### [day4#s2] Time to an event: censoring and survival curves

*Session 2*

- Recognise censored units and explain why averaging only the finished lifetimes is biased
- Compute a Kaplan-Meier curve by hand and read its median and the share still working at a stated time
- Fit a first hazard model and read a hazard ratio against a constant-rate Poisson model with an exposure

Course map: Day 4 of 4, session 2 of 4

#### [day4#meter-question] How long does a smart meter last before its first fault, and does make B fail sooner?

*The asset manager's question*

- A pilot installed 1,200 meters of makes A and B, in indoor and kerbside boxes.
- They went in over 78 weeks; every meter was read once, at the end of week 104.
- The next order is 20,000 meters of one make.

- **510** had a first fault
- **626** still working at the reading
- **64** removed while working, for other reasons

#### [day4#censored-meters] A meter still working at the cutoff is censored: neither a fault nor missing

*Meters still working*

| Meter | Weeks followed | Status at the end |
| --- | --- | --- |
| M1 | 6 | fault |
| M2 | 9 | still working |
| M3 | 12 | fault |
| M4 | 15 | still working |
| M5 | 20 | fault |
| M6 | 26 | still working |
| M7 | 30 | fault |
| M8 | 40 | still working |

Median weeks to the first fault:

- **16** drop the working meters
- **17.5** count the cutoff as a fault
- **30** keep working meters at risk until they leave

#### [day4#finished-only-bias] Why do the latest installs show the shortest lifetimes?

*Finished lifetimes only*

| Installed in | Longest possible follow-up | Median week of the faults seen |
| --- | --- | --- |
| weeks 1 to 26 | 103 | 46 |
| weeks 27 to 52 | 77 | 34 |
| weeks 53 to 78 | 51 | 23 |

- A fault is only recorded if it comes before the reading.
- So every finished lifetime is shorter than its meter's follow-up: averaging only them is biased.
- Make A: 37 weeks from faults only, 47 with the reading as a fault; the curve gives 81.

#### [day4#kaplan-meier] At each fault, keep the share of meters still at risk that did not fail

*Step by step*

| Week | At risk | Faults | Still working |
| --- | --- | --- | --- |
| 6 | 8 | 1 | 7/8 = 0.875 |
| 12 | 6 | 1 | × 5/6 = 0.729 |
| 20 | 4 | 1 | × 3/4 = 0.547 |
| 30 | 2 | 1 | × 1/2 = 0.273 |

- A censored meter counts as at risk until it leaves, then drops out without a step.
- These steps make the Kaplan-Meier curve, an estimate of the share still working at each week: the survival curve. Its median is the first week it reaches 0.5: week 30.
- A curve that never reaches 0.5 has no median yet: say so.

#### [day4#km-curves] Half of the make B meters had a fault by week 56; half of make A by week 81

*Two makes*

Figure: Kaplan-Meier curves by make, 1,200 pilot meters.

#### [day4#reading-km] Read three things from a curve: the median, the share still working at a time, and how many are left

*Reading the curve*

| Make | Median, weeks | Still working at 52 | at 78 | Still at risk at 78 |
| --- | --- | --- | --- | --- |
| A | 81 | 69% | 53% | 113 |
| B | 56 | 53% | 34% | 52 |

> **The right end is thin.** By week 100 only 15 meters of make A and 9 of make B are still at risk, so the last steps are large: report the curve up to where enough meters remain.

#### [day4#hazard-idea] The hazard is the fault rate among meters still at risk: Day 2's rate with time as the exposure

*A rate over time*

| Make | Faults | Meter-weeks at risk | Per 1,000 meter-weeks |
| --- | --- | --- | --- |
| A | 278 | 37,721 | 7.4 |
| B | 232 | 19,417 | 11.9 |

- Each meter adds the weeks it was followed, fault or not.
- 11.9 ÷ 7.4 = 1.6: make B's crude rate ratio.
- As a Poisson model: the fault flag with log weeks at risk as the offset.

#### [day4#hazard-model] At equal site, how many times as often per week at risk does make B fault?

*A hazard model*

A Cox model compares the weekly fault rates and leaves their shape over age free; exp(β) is a hazard ratio.

```python
cox = PHReg.from_formula(
    "weeks ~ C(make) + C(site)", m,
    status=m["event"].to_numpy(),
    ties="efron").fit()
# R: coxph(Surv(weeks, event) ~ make + site)
```

| Make B against A | Ratio (95% interval) |
| --- | --- |
| Cox hazard ratio | 1.71 (1.44 to 2.04) |
| Poisson, offset log weeks at risk | 1.65 (1.38 to 1.96) |
| Logistic on "faulted by the reading" | 1.86, ignores time |

#### [day4#proportional-hazards] A hazard ratio assumes proportional hazards, the same ratio at every age: fit it by period and compare

*The same ratio at every age?*

| Make B against A, at equal site | Hazard ratio | 95% interval |
| --- | --- | --- |
| weeks 1 to 52, all 1,200 meters | 1.82 | 1.49 to 2.23 |
| after week 52, 469 meters still at risk | 1.38 | 0.96 to 1.99 |

The intervals overlap: no clear sign that the ratio changes. If it did, report a ratio for each period.

#### [day4#report-lifetimes] Report the curve with its follow-up, the hazard ratio, and what censoring assumes

*Writing it up*

- **The curve.** Medians and the share still working at a stated week, with the number still at risk.
- **The ratio.** Hazard ratio with its interval, at equal site; never as "lasts 1.7 times shorter".
- **The assumption.** Censoring must be unrelated to faults: non-informative censoring. If the 64 removals were suspected faults, the medians drop to 76 and 52 weeks.

#### [day4#check-censoring] What does this coding do to the curve?

*Checkpoint*

**Question:** A study of 500 pumps codes a pump replaced "for suspected wear" as censored, like the pumps still running at the cutoff. What happens to the Kaplan-Meier curve?

- A. It falls too fast, because pumps leave the study early
- B. Nothing: Kaplan-Meier is built to handle censored units
- C. Only its right end changes, where few pumps remain
- D. It stays too high: pumps close to failure leave without a step

#### [day4#lab-4-2] Meters to their first fault

Lab 4.2 · 25 min

Follow 1,200 pilot smart meters of two makes to their first fault, show why the two quick medians are too short, build the Kaplan-Meier curve by hand, fit a Cox model and write two sentences for the asset manager.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D4_2_time_to_event.ipynb)

- [ ] Who was followed, and for how long (4 min)
- [ ] Two quick medians, both too short (5 min)
- [ ] The Kaplan-Meier curve by hand (6 min)
- [ ] A first hazard model (6 min)
- [ ] Two sentences for the asset manager (4 min)
- [ ] ✱ Stretch: Fit the hazard ratio on the first year and on the meters still at risk after it, and compare

### Session 3: Penalised regression

#### [day4#s3] Penalised regression

*Session 3*

- Screen candidate predictors for necessity before modelling
- Tune ridge and lasso penalties by cross-validation
- Measure how stable the lasso's selection is

Course map: Day 4 of 4, session 3 of 4

#### [day4#candidates] Billing exported 126 candidate columns to predict August consumption

*The case*

- **Useful-looking.** 12 months of past consumption, property details, appliance answers, area climate.
- **Noise.** 38 survey questions, app logins, bill queries.
- **Nobody asked for.** A member's chronic condition, nationality, income band, employer, phone brand, marital status.

#### [day4#minimisation] Remove what the purpose cannot justify, before you check whether it predicts

*Minimisation first*

- The PDPL limits personal data to the minimum needed for the purpose (Article 11).
- Health data is sensitive data under the Law.
- A supply forecast needs none of the six columns.

> **What goes wrong.** "Let the model decide." A model chooses by prediction; minimisation is decided by the purpose. A column that predicts can still be one you may not use.

#### [day4#ridge] Ridge shrinks every coefficient a little and keeps them all

*Shrinking every coefficient*

- Least squares plus a penalty, a cost on the sum of squared coefficients (L2). A penalty on a fit is regularisation.
- Correlated predictors share the weight between them.
- Standardise first, so one penalty treats all alike.

**120** nonzero coefficients at the penalty that predicts best, 34.6

> **Recap.** Cross-validation fits on part of the data and scores on the held-out rest, to choose a setting such as the penalty.

#### [day4#lasso] The lasso sets coefficients to zero: one fit selects 27 of 120 predictors

*Setting coefficients to zero*

- A penalty on the sum of absolute coefficients (L1).
- Cross-validation picks the penalty that predicts best.
- That penalty is chosen for prediction, not to find the true predictors.

- **Correlated groups.** The twelve lag months are correlated at about 0.9. The lasso picks some of a group and drops the rest, almost at random.

#### [day4#selection] Refit the lasso on 100 resampled data sets: which predictors does it keep every time?

*Stability*

> **Recap.** A bootstrap sample draws n rows with replacement from the n rows of the data.

Figure: Share of 100 bootstrap samples in which the lasso selects each predictor, 40 most frequent.

Eight are selected every time; the rest come and go.

#### [day4#report-stable] Report the stable set for prediction; report no selected predictor as a "driver"

*What to report*

- **Defensible.** "Eight predictors were selected in every bootstrap sample; the forecast uses the lasso's predictions."
- **Not defensible.** "The lasso shows that October consumption and dishwashers drive August demand."

> **Estimating after selecting.** Least squares on the data that chose the predictors overstates them; select on one half and estimate on the other (the stretch item).

#### [day4#check-lasso] What do you tell the planner?

*Checkpoint*

**Question:** A lasso with a cross-validated penalty selected 25 of 90 predictors. Over 100 bootstrap samples, 6 are selected every time and 40 are selected between 20% and 80% of the time. What can you say?

- A. The 25 selected predictors are the drivers of demand
- B. The 6 are a stable core; the others' selection depends on the sample and should not be reported as findings
- C. The model is useless and should be dropped
- D. Lower the penalty until all 40 are always selected

#### [day4#lab-4-3] Ridge and lasso

Lab 4.3 · 25 min

Remove the candidate columns a utility could not justify for supply planning, tune ridge and lasso on the remaining 120 predictors, plot the coefficient paths and count how often each predictor is selected over bootstrap samples.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D4_3_ridge_lasso.ipynb)

- [ ] Remove the columns that fail data minimisation (4 min)
- [ ] Ridge path and cross-validated penalty (5 min)
- [ ] Lasso path and cross-validated penalty (5 min)
- [ ] Selection frequency over bootstrap samples (7 min)
- [ ] Which selections to trust (4 min)
- [ ] ✱ Stretch: Fit ordinary least squares on half the data after selecting on the other half

### Session 4: Reporting a model

#### [day4#s4] Reporting a model

*Session 4*

- Write predictions and effects in the units of the reader
- Separate descriptive, predictive and causal statements
- State the limits of a model in a report

Course map: Day 4 of 4, session 4 of 4

#### [day4#report-parts] A model report has five parts, and the capstone README has the same five

*The report*

1. **Question** in the reader's words
2. **Use and estimand** descriptive, predictive or causal
3. **Model and checks** what failed, what changed
4. **Effects** in the reader's units, with intervals
5. **Limits** what it does not mean

#### [day4#readers-units] Write m³ and percentages, never coefficients on a log scale

*The reader's units*

| Not for the planner | For the planner |
| --- | --- |
| household_size:villa 0.020 (SE 0.004) | Each extra member: 5.0 m³ a month for villas (4.8 to 5.2), 2.3 on the standard tariff |
| five spline coefficients for temperature | A typical household: 20.7 m³ in a 30 °C month, 37.9 m³ (37.3 to 38.4) at 40 °C |
| pressure_managed −0.081, clustered SE 0.044 | Programme districts used 7.8% less (from 15.3% less to 0.5% more) |

#### [day4#three-uses-again] The use decides which words you may write

*Words that claim*

- **Descriptive.** "used", "differed", "at equal size and band": the consumption report.
- **Predictive.** "forecast", "expected", "with this error": the August forecast.
- **Causal.** "reduces", "the effect of": only with a randomised or well-argued comparison, as in brief C2.

#### [day4#limits] Limits say what the numbers are not, what the intervals leave out, and where not to use the model

*Where the model stops*

- The programme figure compares districts that chose to join; it is not the saving from joining.
- Intervals cover sampling and district variation in 2026, not a change of tariff.
- Temperatures above 43 °C and a new district without history are outside the data.

#### [day4#briefs] Three briefs from the planner; each hides a problem your diagnostics should find

*The capstone briefs*

- **C1 · Pressure complaints.** Complaints per 1,000 customers, 30 districts × 12 months. Counts with an exposure.
- **C2 · Kit offer.** 6,000 households, letter or text chosen at random. A binary outcome.
- **C3 · Villa peak.** Peak-month m³ against garden, pool, timer and heat. A positive outcome.

Or a public dataset of your own, such as one from open.data.gov.sa, with the same five parts.

#### [day4#check-report] Which sentence can go in the report?

*Checkpoint*

**Question:** Households with a smart meter display used less water than comparable households without one. They asked for the displays themselves. Which sentence fits the report?

- A. Installing displays will cut demand in every district
- B. The display coefficient is −0.07 on the log scale
- C. Households with a display used about 7% less than comparable ones (with its interval); they chose it, so this is not the effect of installing one
- D. Displays save water

#### [day4#lab-4-4] A one-page model report

Lab 4.4 · 25 min

Draft a one-page report of the consumption model from the supplied results, check it for numbers, intervals and limits, then choose a capstone brief and write its estimand and use.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D4_4_model_report.ipynb)

- [ ] The question, the use and the estimand (5 min)
- [ ] Model, family and diagnostics (5 min)
- [ ] Effects with intervals in the reader's units (6 min)
- [ ] Limits, and what the coefficients are not (4 min)
- [ ] Choose a capstone brief and write its estimand (5 min)
- [ ] ✱ Stretch: Ask a neighbour to find one causal word in your report

#### [day4#wrap-up] Four things to keep

*Day 4 · wrap-up*

- **Count the evidence.** A district-level predictor has 30 districts behind it, not 40,000 bills.
- **Censored is not missing.** A meter still working went at least that long: keep it at risk.
- **Purpose before penalty.** Minimise first; then trust only the selections that survive resampling.
- **Five parts.** Question, use and estimand, model and checks, effects, limits.

#### [day4#next] Capstone day: build and defend your model

*Next*

A repository that reruns from the raw data, a README with the five parts, an eight-minute defence and four minutes of questions in which the assessor changes one term or the family.
