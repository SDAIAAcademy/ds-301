# Changes

## 2027.6.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.6.0 (2026-12-20)

The course now promises only what it holds, and one solution is corrected.

- Assessment: the supervised entry and exit checks are no longer promised, because the course holds no items for them. Their 20% is shared between the other two parts: the capstone counts for 75% and the live defence for 25%. Passing is 70% overall and at least 60% on the capstone rubric. Changed in the README, the capstone brief, the labs' README, the tutor instruction and the pre-work notebook.
- Pre-work: the notebook stays. Its three closing questions are now a check of your own before Day 1, without marks.
- Lab 1.2, solution of the stretch item: it added a second, weaker error to the first, so the effect hardly showed (95% of the classical intervals and 97% of the HC3 intervals held the planted value). It now draws one error with the spread the task states, and prints 91% and 96%. The notes of `coverage` on Day 1 no longer explain a difference.
- No outcome, checkpoint key, practice question or data file changed.

## 2027.5.1 (2026-12-20)

Corrections after a check of every figure against full-mode runs of the labs. Text only: no lab code, data, outcome or answer key changed.

- Day 1: the notes of `coverage` give the coverage of the lab 1.2 stretch item as its text states it (91% for the classical interval, 96% with HC3) and say that the solution's weaker error shows 95% and 97%.
- Day 2: `check-dispersion`, option C and its explanation, and lab 2.4 say that the intervals widen by more than the square root of the dispersion (1.5), as the refit's 1.6 to 1.8 shows. The notes of `ratios-multiply` place the wrong 76% in the table, not the heading; the notes of `poisson-promise` no longer call overdispersion the first line of the Day 3 log.
- Day 3: the explanation of `review-day2` gives 1.8 times as wide for asbestos cement (it said one and a half). `per-predictor` says that a misfit can be partly averaged away: against the fitted probability 4 of 20 bins still fall outside the band, against 7 by the bill.
- Day 4: `readers-units` gives the villa interaction as 0.019 with standard error 0.002 (it gave 0.020 and 0.004).
- Labs, text left from earlier runs: 1.3 checkpoint 1, 0.029 and 3.0% per degree; 1.4 checkpoint 1, 0.019, and checkpoint 3, 1.6 m³ in the answer; 2.1, late rates from about 4% to about 41%; 3.4, a coefficient of 27 with standard error 6,675; 4.2, 63% and 48% of the meters censored, and quick medians about half to 70% as long.
- Practice questions: the stem of `q-fake-01` says that the estimates average the planted value, so only the key fits; `q-ppc-02` calls 361 the 95th percentile of the replicates, not their maximum. Keys unchanged.

## 2027.5.0 (2026-12-20)

Speaker notes, and one line of slide text: six questions now ask for something the screen has not already given. No lab, data, outcome or answer key changed.

- Day 1: `fake-data-limits` asks for particulars, since its heading gives the verdict; `skewed-predictor` asks what goes wrong without the log, which the session's outcomes already name; `log-predictor-reading` asks about twice the area before press 1 shows the answer.
- Day 2: `logit-link` asks how to build the scale its breadcrumb names; `count-scale` asks for the width of the interval and whether it excludes 0. The notes of `other-exposures` follow its three presses.
- Day 4: `unit-of-variation` asks why household comparisons cannot serve the programme, since the slide before says it is decided per district.
- Corrected, day 1: `what-a-spline-is` gives the range of the bills' temperatures, 14 to 43 °C, as `limits` on day 4 does (it gave 16 to 42 °C, the range the lab plots); the notes of `straight-line-misses` read a residual of +0.26 as use about 30% above the prediction, which is then about 23% too low (they said 30% too low).

## 2027.4.0 (2026-12-15)

- Pacing: every taught term is introduced where it is first needed (the problem, then its name, then one line), with one marked definition per term. Day 1 opens with a recap of what the course assumes (coefficient, least squares and residuals, sampling distribution and standard error, the 95% confidence interval, confounding); four recap lines cover log transforms, robust standard errors, cross-validation and the bootstrap where they are first used. Slides reveal in speaking order with the result last; where the room should predict first, the heading names the topic or asks the question and the result comes in the last reveal; kickers name ideas, and lab step references moved to the speaker notes. New slide `logit-link` (Day 2, session 1); `lpm-breaks` now comes before `family-from-outcome`. No slide id, checkpoint key, lab step or measured number changed.
- Checkpoints: the `check-interaction` heading, the `check-fake-data` lead and option A, the `check-spline` why-text, `check-dispersion` option D, `check-binned` option C and the `check-separation` why-text use plain words for terms taught later or in other courses; keys unchanged.
- Labs: the pre-work notebook works without FN-103 or DS-201: it says in one line each what least squares and a standard error are, and points to Day 1's recap instead of other courses. The lab 1.2 stretch item explains HC3 where it is used. Text only; code and checks unchanged. The closing slide of the capstone gives the next courses in small text.
- Figures: two legends that named a term before it is taught now use plain words (`straight-line-misses`, `mean-variance`).
- Practice questions: `q-family-01` moves to Day 2, session 3 (slide `offset`), where offsets are taught, and drops "or negative binomial" from its key; `q-family-03` option D and `q-separation-01` option B use only terms taught by their session; keys unchanged.
- Engine 1.1.0: new slide `course-map` after the Day 1 agenda shows the whole course; `course.json` lists the 54 terms the slides define, so `academy check` warns if one is used before its definition.

## 2027.3.0 (2026-12-14)

- Replaced: Day 4, session 2 "Partial pooling" becomes "Time to an event: censoring and survival curves". Partial pooling and random intercepts are taught in DS-401. New slides `meter-question`, `finished-only-bias`, `km-curves`, `reading-km`, `hazard-idea`, `proportional-hazards`, `report-lifetimes` and the checkpoint `check-censoring`; `censored-meters`, `kaplan-meier` and `hazard-model` moved here from Day 2, session 3, with the hazard model now fitted to the lab's data.
- New lab 4.2 "Meters to their first fault" on `data/meters.csv`, 1,200 pilot smart meters written by `prepare_data.py` (seed 301 + 2000): the two quick medians, a Kaplan-Meier table by hand checked against statsmodels, a Cox model against a constant-rate Poisson model with log weeks at risk as the offset, and a stretch item on proportional hazards. Removed: lab 4.2 "Partial pooling" and its reference results.
- New script `labs/_tools/meter_figures.py` computes every number and the figure of the new session.
- Day 2, session 3: new slides `zero-leaks`, `ratios-multiply` and `other-exposures`; the session outcome on censoring and the survival half of lab 2.3's stretch item moved to Day 4.
- Day 4, session 1: the design-effect card uses ρ ≈ 0.07 from the naive model's residuals. Lab 4.4 reports the programme with its interval clustered by district (lab 4.1), in place of the mixed model; `readers-units` and `report-parts` follow.
- Day 4 is now "Clusters, lifetimes and many predictors". LO2 adds first time-to-event models; LO4 no longer names a random-intercept model.
- Day 1 `recap-ds201` and the pre-work notebook now name what comes from FN-103 (least squares as a projection) and from DS-201 (slope in units, robust interval, confounding), as a refresher only.
- Practice questions: 20 exam-style items across all 16 sessions (`q-uses-03`, `q-fake-03`, `q-spline-03`, `q-spline-04`, `q-ame-03`, `q-family-03`, `q-logit-03`, `q-count-03`, `q-count-04`, `q-count-05`, `q-binned-03`, `q-influence-03`, `q-ppc-02`, `q-hc-02`, `q-cluster-03`, `q-censor-02`, `q-censor-03`, `q-censor-04`, `q-lasso-04`, `q-report-02`), two of them "choose TWO". Removed `q-pool-01` to `q-pool-03`; `q-censor-01` now links to Day 4.
- Tools and sources: "Regression, survival and penalised models" (R survival in place of lme4); removed the statsmodels mixed-effects page and lme4, added survival on CRAN.
- Changed: the case organisation is described rather than named (a water utility with 30 districts); the lab helper module is now `labs/water.py` and the tutor instruction has no name.
- Review: the options of 15 earlier practice items were rebalanced so that the key is the longest option in 9 of 47 single-answer items instead of 24; `q-uses-03` and `q-family-03` reworded; the notes of the calibration plot and of `check-separation` point to AE-201 (calibration; hunting leakage) instead of DS-204, now part of AE-201; the clustered-errors notes no longer read the bootstrap check as showing errors that are too small.

## 2027.2.0 (2026-11-24)

- Added: a skewed positive predictor on the log scale and how to read its coefficient per 10% and per doubling, `skewed-predictor` and `log-predictor-reading` (day 1, session 3), with a parallel example of commercial accounts.
- Added: time to an event with right-censoring, a Kaplan-Meier table worked by hand and a first hazard model, `censored-meters`, `kaplan-meier` and `hazard-model` (day 2, session 3), with a parallel example of a smart-meter pilot.
- Lab 2.3: a second stretch item, time to the first leak of the year with censored segments, Kaplan-Meier medians and a Cox model; a fourth checkpoint question.
- Lab 3.1: a second stretch item, the odds ratios of the log-bill term for a 10% higher and a doubled bill; a fourth checkpoint question.
- Practice questions: `q-logpred-01` and `q-censor-01`.
- Session outcomes: one line each for sessions 1.3 and 2.3.
- Tightened: `what-a-spline-is` and `band-is-for-mean` (day 1), `leak-question` and `exposure` (day 2), one line or card each moved to the notes.
- Sources: the statsmodels page on survival and duration analysis.
- New script `labs/_tools/parallel_examples.py` computes every number and the figure of the new slides.
