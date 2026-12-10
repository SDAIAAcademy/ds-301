# Changes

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
