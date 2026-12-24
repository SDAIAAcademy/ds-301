---
course: "Regression and Generalised Linear Modelling"
code: "DS-301"
version: "2027.6.1"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-301/"
---

# Regression and Generalised Linear Modelling

Fit linear, logistic and count models that answer a stated question, check them by simulating from the fit, and report effects with intervals people can read

Participants build regression models that answer a stated question and defend what each term means. On synthetic data from a fictional water utility with 30 districts (the case organisation), they fit linear models with splines and interactions, logistic models for late payment and count models for leak reports, diagnose misfit by simulating from the fit, handle grouped data with clustered errors, follow meters to their first fault with censoring, survival curves and a first hazard model, and penalise many predictors. Results are reported as marginal effects with intervals.

- **Audience:** Practitioners. Analysts and data scientists who have completed the level 200 set or can show equivalent work: an analysis or model they built, validated and can explain.
- **Prerequisites:** DS-201 Statistical Inference by Simulation; Fits a simple linear regression and reads its coefficient table; Pre-work: about two hours on simple regression, labs/P0_prework_simple_regression.ipynb, before Day 1. It ends with three questions to check yourself; Setup: a laptop with uv, or Google Colab. Nothing calls or downloads a model. Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A water utility with 30 districts: The case organisation is a fictional water utility serving 40,000 households in 30 districts of very different sizes, and all of its data are synthetic, generated with a fixed seed: one month's bill for every household with tariff band, household size, temperature and a late-payment flag, weekly leak reports on 1,200 pipe segments with their lengths, a district leak summary from a previous analyst, and 126 candidate columns for next summer's demand. Planted problems (a missing log term, two districts with pipe lengths keyed a tenth too small, overdispersed leaks, a notice flag that separates late payers, a variance funnel) are found by named labs; participants work as a junior data scientist answering the planner, household keys are pseudonyms and results are reported by band or district only.

## Outcomes

- LO1 (Applied): Implement linear models with interactions and splines and report average marginal effects with intervals, given household consumption with tariff band, household size and temperature
- LO2 (Applied): Apply logistic, count and first time-to-event models, choosing between Poisson and negative binomial from a dispersion check and keeping censored units in a survival curve, given late-payment flags, weekly leak reports with pipe length as exposure and meter lifetimes
- LO3 (Performance): Diagnose misfit with residuals, influence measures and simulation from the fitted model, then correct the model, given a model with five seeded problems such as overdispersion and separation
- LO4 (Applied): Analyse grouped data with clustered standard errors and explain why the intervals of district-level and household-level terms change differently, given readings nested in 30 districts of very different sizes
- LO5 (Applied): Apply ridge and lasso with cross-validated tuning and measure the stability of the selected predictors, given 120 correlated candidate predictors
- LO6 (Performance): Build and defend a regression model for a planner's question, justifying terms, family, uncertainty and whether the use is descriptive, predictive or causal, given a supplied dataset and a written brief

## Day 1: Linear models that answer a question

Three uses, fake data, splines and an interaction, ending with marginal effects in cubic metres

#### [day1#title] Linear models that answer a question

*SDAIA Academy · Regression and Generalised Linear Modelling*

Day 1: Three uses, fake data, splines and an interaction, ending with marginal effects in cubic metres

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-301

#### [day1#agenda] Linear models that answer a question

*Today*

- **Session 1 · A regression answers a question**: A regression is chosen for its question: describe, predict or explain a cause, and the estimand comes before the model
- **Session 2 · Fake data first**: Simulate data from a model you choose, then fit it: if the fit cannot recover what you planted, the code or the design is wrong
- **Session 3 · Transformations and splines**: A log outcome makes effects multiplicative, and a spline lets temperature bend without guessing its shape
- **Session 4 · Interactions and marginal effects**: An interaction lets the effect of household size differ by tariff band, and an average marginal effect turns coefficients into cubic metres

#### [day1#course-map] The course at a glance

*Regression and Generalised Linear Modelling*

### Session 1: A regression answers a question

#### [day1#s1] A regression answers a question

*Session 1*

- Distinguish descriptive, predictive and causal uses of a regression
- State the estimand of a question before choosing a model
- Judge whether the evidence behind a published claim supports the use it states

Course map: Day 1 of 4, session 1 of 4

#### [day1#recap-ds201] What this course assumes you know

*Before we start*

- A regression coefficient is the difference in the outcome per unit of its predictor, the other predictors held equal.
- Least squares picks the coefficients that make the sum of squared residuals, observed minus fitted values, smallest.
- An estimate's sampling distribution is how it would vary over repeated samples; its spread is the standard error (SE).
- A 95% confidence interval comes from a method that holds the true value in 95% of repeated samples.
- A confounder moves with both a predictor and the outcome; leaving it out shifts that predictor's coefficient.

Refreshers: pre-work notebook P0; FN-103; DS-201.

#### [day1#planner-folder] Every regression the planner receives answers one of three questions

*The case*

- **Describe.** How does consumption differ between tariff bands, among the households we bill?
- **Predict.** How much will each district draw next August?
- **Explain a cause.** Would a usage letter make households use less?

> **The case organisation.** A fictional water utility: 40,000 households in 30 districts, one month's bill each, 1,200 pipe segments with weekly leak reports. All synthetic, seed 301.

#### [day1#one-coefficient-three-readings] A coefficient means what the question and the design let it mean

*Same number, three readings*

| Reading of the social-tariff coefficient | Use | Holds when |
| --- | --- | --- |
| Social-tariff households use less than others billed this month | descriptive | the bills are the population you describe |
| Knowing the band improves next month's forecast | predictive | checked on bills the model did not see |
| The social tariff makes families use less | causal | the compared households are alike apart from the tariff |

> **What goes wrong.** The third row is written from data that support only the first. Social-tariff households differ in income, size and housing.

#### [day1#estimand-first] Write the estimand first: the quantity, in whom, compared with what

*Before any model*

1. **1 · Question** How much more water does one more person mean?
2. **2 · Estimand** Average difference in m³ a month, billed households, by band
3. **3 · Model** Consumption on size, band and a curve in temperature
4. **4 · Estimate** A number with an interval, in the estimand's units

> **Takeaway.** The estimand decides the model and what its output must be turned into.

#### [day1#what-each-use-needs] Each use asks something different of the data

*The evidence each use needs*

- **Descriptive.** A fair sample of the stated population. Adjusting for a variable changes the comparison, not its meaning.
- **Predictive.** Predictions checked on cases the model did not see. Coefficients need no reading at all.
- **Causal.** A design that makes compared groups alike apart from the action: random assignment, or strong stated assumptions.

A good fit supports none of them on its own.

#### [day1#secondary-use] May the utility build planning models from its billing data?

*The national rules*

- Planning with billing data is a secondary use: in the General Rules for Secondary Use of Data, use **for purposes other than those of collection**.
- The Personal Data Protection Law (PDPL) asks for data minimisation: personal data **limited to the minimum necessary** for the purpose.
- So every model here states its purpose; lab 4.3 drops the columns it cannot justify.
- Households appear as pseudonymised keys; results are reported by band or district only.

#### [day1#check-three-uses] Which use does this evidence support?

*Checkpoint*

**Question:** A vendor's late-payment model, trained on 2025 bills, ranks 2026 bills well: 80% of the late payers are in its top fifth. The vendor says sending reminders to that fifth will cut late payment. What does the evidence support?

- A. That reminders to the top fifth will cut late payment
- B. That the model predicts which 2026 bills will be paid late
- C. That the model's variables explain why bills are paid late
- D. Nothing, since the model was not tested in a trial

#### [day1#lab-1-1] Three uses of a regression

Lab 1.1 · 25 min

Label five published regression claims descriptive, predictive or causal, decide whether the evidence named supports each, and write the estimand of two of them.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D1_1_three_uses.ipynb)

- [ ] Read the five claims and the evidence each names (4 min)
- [ ] Label the use each claim states (6 min)
- [ ] Decide whether the evidence supports it, with a reason (7 min)
- [ ] Write the estimand of claims 1 and 3 (5 min)
- [ ] Mark the sheet against the key (3 min)
- [ ] ✱ Stretch: Rewrite claim 1 so that the evidence supports it

### Session 2: Fake data first

#### [day1#s2] Fake data first

*Session 2*

- Simulate an outcome from a stated model with a seed
- Recover known coefficients and check their intervals by coverage
- Show what leaving out a correlated term does to a coefficient

Course map: Day 1 of 4, session 2 of 4

#### [day1#why-fake-data] On real data you never learn whether the fit got the answer right

*The problem with real data*

- A fit always returns numbers, with intervals, whatever the code does.
- Fake data reverse it: outcomes simulated from coefficients **you choose**, then fitted and compared.
- A miss means the code, the model or the design is wrong.

- **In the lab.** The 40,000 real households keep size, band and temperature; only consumption is simulated, from a model you write.

#### [day1#simulator-code] A simulator is the model written forwards

*Simulating outcomes*

```python
# file: D1_2_fake_data.ipynb
TRUE = {"Intercept": 2.00, "household_size": 0.095, "social": -0.45,
        "villa": 0.40, "temperature_c": 0.030, "sigma": 0.30}

def simulate(X, p, gen):
    shift = np.select([X.tariff_band == "social", X.tariff_band == "villa"],
                      [p["social"], p["villa"]], 0.0)
    mean = (p["Intercept"] + p["household_size"] * X.household_size
            + shift + p["temperature_c"] * X.temperature_c)
    return mean + gen.normal(0, p["sigma"], len(X))
```

#### [day1#recovery] One fit gives back what you planted, to within its standard error

*Getting the planted values back*

| Term | Planted | Estimate |
| --- | --- | --- |
| household size | 0.095 | 0.0943 |
| social band | -0.450 | -0.4474 |
| villa band | 0.400 | 0.3918 |
| temperature, per degree | 0.030 | 0.0299 |
| residual SD, σ | 0.300 | 0.3023 |

One fit to 40,000 simulated households (lab 1.2, full mode).

#### [day1#coverage] Over 200 fake data sets, how often does the 95% interval hold the planted value?

*Honest intervals*

Figure: 200 estimates of the size coefficient; the planted value in coral.

- The spread of the 200 estimates, 0.00083, matches one fit's standard error, 0.00079.
- The share of intervals holding the true value is their coverage: 94%, within simulation noise of 95%.
- Coverage is a claim you can test, not a property you trust.

#### [day1#omitted-band] Leave out the band: what happens to the size coefficient?

*A term left out*

- **0.095** planted
- **0.0943** with the band
- **0.0761** without the band

> **Why.** The band is a confounder: social-tariff households are larger (5.5 people against 4.2 on standard) and here use much less. Size absorbs the band's shift; nothing in the fit warns you.

#### [day1#fake-data-limits] Fake data test the method, never the world

*The limit*

- **They show.** The code is right; the estimator recovers what it should; intervals cover; a term left out biases what you expect.
- **They cannot show.** That the real bills follow your model. That comes from checking the fit against the data: Day 3.

> **Habit.** Before any new model in the capstone, simulate from it once and fit it.

#### [day1#check-fake-data] What does a perfect recovery prove?

*Checkpoint*

**Question:** You simulate bills from a model with a curved temperature term, fit the same model and recover every coefficient within its interval; coverage over 200 repeats is 95%. What have you shown?

- A. That the utility's real bills follow that temperature curve
- B. That the temperature effect is causal
- C. That the real model's intervals will cover 95%
- D. That the code and the estimator work when the model is right

#### [day1#lab-1-2] Fake data first

Lab 1.2 · 25 min

Simulate monthly consumption for 40,000 households from a known model, recover its coefficients, count the coverage of the intervals over repeated simulations and see the bias of a model that leaves out the tariff band.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D1_2_fake_data.ipynb)

- [ ] Write the simulator with known coefficients (7 min)
- [ ] Fit and compare estimates with the truth (4 min)
- [ ] Coverage of the size interval over repeated simulations (7 min)
- [ ] Leave out the band and watch the size coefficient (5 min)
- [ ] Write the recovery table (2 min)
- [ ] ✱ Stretch: Make the error spread grow with household size and repeat the coverage count

### Session 3: Transformations and splines

#### [day1#s3] Transformations and splines

*Session 3*

- Fit a model of log consumption and read its coefficients as percentages
- Replace a straight temperature term with a spline and compare the fits
- Plot a fitted curve with its band and back-transform it correctly
- Put a skewed positive predictor on the log scale and read its coefficient per 10% or per doubling

Course map: Day 1 of 4, session 3 of 4

#### [day1#log-scale] On the log scale, a coefficient is a percentage change

*Transformations*

> **Recap.** A log transform replaces a positive value by its logarithm, so equal ratios become equal steps; it suits right-skewed values.

- Consumption is skewed, and a hot month adds a share, not a fixed amount.
- A coefficient b on log consumption means about **100 × (eb − 1)%** per unit.
- The straight temperature term: 3.0% more per degree, at every temperature.

- **Rule of thumb.** For b below 0.1, the percentage is close to 100 × b. For 0.40 it is 49%, not 40%.

#### [day1#straight-line-misses] Where does a straight temperature term go wrong?

*What a straight line misses*

Figure: Mean residual in each two-degree bin, 40,000 bills.

Too low in the coolest and hottest months, too high in mild ones: a U.

> **The fix.** Let the term bend: a spline, a smooth curve made of polynomial pieces (teal).

#### [day1#what-a-spline-is] A spline lets the data choose the curve; you choose only how flexible

*A flexible term*

- The pieces meet smoothly at points called knots.
- `bs(temperature_c, df=5)`: five degrees of freedom, five columns; the model weights them.
- Its coefficients mean nothing alone: read the curve.

```python
smf.ols("log_m3 ~ household_size + tariff_band"
        " + bs(temperature_c, df=5)", data=b).fit()
```

> **Outside the data.** A spline says nothing beyond its data, here 14 to 43 °C. Predictions there need a stated reason.

#### [day1#temp-curve] Consumption is flat until about 28 °C, then doubles by 40 °C

*The fitted curve*

Figure: Four people, standard tariff: mean m³ a month.

| °C | m³ | 95% band |
| --- | --- | --- |
| 20 | 18.1 | 17.9 to 18.2 |
| 30 | 20.7 | 20.6 to 20.8 |
| 40 | 37.9 | 37.3 to 38.4 |

#### [day1#band-is-for-mean] The band is for the mean, not for one household

*Reading the band*

- **Interval for the mean.** Where the average household of this kind sits: 37.3 to 38.4 m³ at 40 °C. Narrow, because 40,000 bills pin it down.
- **Interval for one household.** Where one such household's bill may fall: many times wider, since σ is about 0.31 on the log scale.

#### [day1#median-vs-mean] Back on the m³ scale, is exp(prediction) the median bill or the mean bill?

*Back to cubic metres*

- **19.7 m³** exp(prediction) at 30 °C
- **20.4 m³** observed mean, 435 such bills
- **20.7 m³** exp(prediction + σ²/2)

> **The median.** The mean is about 5% higher: a plan that sums exp(prediction) runs 5% short every month.

#### [day1#skewed-predictor] A floor area from 15 to 1,324 m²: how should it enter the model?

*Transforming a predictor*

- **126 m²** median floor area, 500 shops and offices
- **2.7** skewness: a long right tail

- Twice the floor area goes with a share more water, not a fixed amount.
- A straight term lets the few largest premises set the slope.
- The Akaike information criterion (AIC), a fit score charging for each parameter, lower better: 336 on log area, 626 on area as it is.

#### [day1#log-predictor-reading] Read a log predictor per 10% or per doubling, never per unit

*Reading the coefficient*

| Model | Coefficient | 10% more area | Twice the area |
| --- | --- | --- | --- |
| m³ on area | 0.097 | 0.10 m³ per extra m², at any size |  |
| log m³ on log area | 0.599 | 1.1^0.599: 5.9% more | 2^0.599: 51% more |
| m³ on log area | 20.3 | 20.3 × ln 1.1: 1.9 m³ | 20.3 × ln 2: 14.1 m³ |

> **What goes wrong.** Reading 0.599 as "60% more per doubling". With logs on both sides it is an elasticity: the percentage change in the outcome per 1% more predictor, here about 0.6%.

#### [day1#check-spline] What did the planner's total get wrong?

*Checkpoint*

**Question:** A planner fits log consumption with a temperature spline, takes exp of each household's prediction for August and sums them to size the district's supply. The total comes out below the meters' August total. What is the most likely reason?

- A. exp of a log-scale prediction is a median, which sits below the mean
- B. The spline has too few degrees of freedom to fit August
- C. The interval for the mean was too narrow
- D. Log models cannot be used for volumes

#### [day1#lab-1-3] A temperature spline

Lab 1.3 · 25 min

Fit log consumption with a straight temperature term and with a spline, compare them, and plot the spline's curve in cubic metres with its 95% band, using the mean and not the median on the original scale.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D1_3_temperature_spline.ipynb)

- [ ] Log consumption against temperature (4 min)
- [ ] The straight-line model and its residual pattern (5 min)
- [ ] The spline model and the comparison (6 min)
- [ ] The curve with its band (6 min)
- [ ] Back to cubic metres: median and mean (4 min)
- [ ] ✱ Stretch: Try three, five and eight degrees of freedom and pick one by cross-validated error

### Session 4: Interactions and marginal effects

#### [day1#s4] Interactions and marginal effects

*Session 4*

- Add an interaction and say what each of its coefficients means
- Compute an average marginal effect on the outcome scale
- Report marginal effects by group with intervals from simulation

Course map: Day 1 of 4, session 4 of 4

#### [day1#interaction-meaning] An interaction gives each band its own slope for household size

*Different slopes by band*

```python
"log_m3 ~ tariff_band * household_size
          + bs(temperature_c, df=5)"
```

| Band | Slope, log scale | Per person |
| --- | --- | --- |
| standard | 0.0956 | 10.0% |
| social | 0.0956 − 0.0219 | 7.6% |
| villa | 0.0956 + 0.0187 | 12.1% |

> **What goes wrong.** Reading −0.0219 as "the effect of size on social households". It is the difference between the social and the standard slopes.

#### [day1#percent-not-answer] A percentage per person is not what the planner asked

*The question was in cubic metres*

- 12.1% of a villa's bill is many more cubic metres than 7.6% of a small flat's.
- The effect in m³ depends on each household's level: its band, size and month.
- So compute it for every household, then average: an average marginal effect.

#### [day1#ame-recipe] An average marginal effect: predict, add one, predict again, average

*The recipe*

1. **1 · Predict** each bill as it is, in m³
2. **2 · Change** the same bill with one more person
3. **3 · Differ** subtract, bill by bill
4. **4 · Average** over the bills of each band

> **On the m³ scale.** Each prediction is exp(prediction + σ²/2), the mean back-transform of session 3.

#### [day1#interval-by-simulation] The interval comes from redoing the average under 1,000 plausible coefficient vectors

*Intervals by simulation*

- Draw coefficient vectors from their estimated sampling distribution.
- Recompute the average marginal effect for each draw.
- The 2.5th and 97.5th percentiles are the 95% interval.

```python
U.contrast(f, b, "household_size",
           low=lambda x: x, high=lambda x: x + 1,
           scale="m3", by="tariff_band")
```

#### [day1#ame-bands] One more person goes with 1.6 m³ more on social and 5.0 m³ more on villa

*Effects by band*

Figure: Average marginal effect of one more person by band, m³ a month, 95% intervals.

#### [day1#describe-not-cause] The villa effect in one sentence for the planner

*The sentence*

- **Supported.** "Among billed villa households, one more person goes with about 5.0 m³ more a month (95% interval 4.8 to 5.2)."
- **Not supported.** "The social tariff halves the water each extra person uses."

> **The course rule.** Bands are tied to income and housing. No coefficient is presented as a tariff's effect on poorer households.

#### [day1#check-interaction] How many m³ go with one more person in a villa?

*Checkpoint*

**Question:** In a model of log consumption with a band-by-size interaction, the size coefficient is 0.096 and the villa-by-size term is 0.019. The planner asks how many more cubic metres a month go with one more person in villa households. What do you report?

- A. 0.019 m³, the villa-by-size term
- B. 12.1%, from the summed slope
- C. The average over villa bills of the m³ difference from one more person, with an interval
- D. The standard band's 2.3 m³, since size works the same way

#### [day1#lab-1-4] Interaction and marginal effects

Lab 1.4 · 25 min

Add a tariff-by-household-size interaction to the spline model, compute the average effect of one more person in cubic metres a month in each band with an interval, and plot the effects.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D1_4_interaction_effects.ipynb)

- [ ] Fit the interaction model (4 min)
- [ ] Read the slope of each band on the log scale (5 min)
- [ ] One more person, in cubic metres, for each household (6 min)
- [ ] Average marginal effects by band with intervals (6 min)
- [ ] The effect plot and the interval table (4 min)
- [ ] ✱ Stretch: Check the course function against the marginaleffects package

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Question first.** Name the use and write the estimand before choosing terms.
- **Fake data first.** Recover a planted model before trusting a fit on real data.
- **Answer on the reader's scale.** Turn coefficients into m³ with an interval, averaged over the households asked about.

#### [day1#next] Day 2: Generalised linear models

*Next*

Late payment as a probability, leak reports as counts on pipes of different lengths.

## Day 2: Generalised linear models

Families and links: late payment on the probability scale, leaks on the count scale

#### [day2#title] Generalised linear models

*SDAIA Academy · Regression and Generalised Linear Modelling*

Day 2: Families and links: late payment on the probability scale, leaks on the count scale

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-301

#### [day2#agenda] Generalised linear models

*Today*

- **Session 1 · Links and families**: The outcome decides the family: a straight line for a yes-or-no outcome predicts impossible probabilities
- **Session 2 · Reading a logistic model**: A logistic coefficient is a change in log odds; its effect on the probability depends on who the household is
- **Session 3 · Counts and exposure**: Counts need a count model, and segments of different lengths need an exposure term
- **Session 4 · Overdispersion**: When the counts vary more than the Poisson allows, its intervals are too narrow; a negative binomial model widens them

#### [day2#review-day1] Which number answers the planner?

*Review of Day 1*

**Question:** A model of log monthly consumption has a size slope of 0.096 for standard households. The planner asks how many more cubic metres a month go with one more person in standard households. What do you give her?

- A. 0.096
- B. About 10% more per person
- C. The average over standard bills of the m³ difference from one more person: about 2.3 (2.3 to 2.4)
- D. exp(0.096) times the median bill

### Session 1: Links and families

#### [day2#s1] Links and families

*Session 1*

- Name the family and link that fit an outcome
- Fit a linear probability model and a logistic model to the same outcome
- Show where the linear model breaks

Course map: Day 2 of 4, session 1 of 4

#### [day2#late-payment-question] Which bills are likely to be paid late? The outcome is a flag

*The billing manager's question*

| Band | No autopay | Autopay |
| --- | --- | --- |
| standard | 25.7% | 3.8% |
| social | 31.1% | 5.4% |
| villa | 41.2% | 6.5% |

- 21.5% of the 40,000 bills were paid late.
- A probability lives between 0 and 1.
- Near the bounds, differences are squeezed: 3.8% cannot fall by 20 points.

#### [day2#lpm-breaks] A straight line fitted to the late flag, and its predictions for autopay bills

*A straight line for a flag*

A straight line fitted to a 0/1 outcome is a linear probability model.

- **−25 points** autopay, the same for every bill
- **4,369** predictions below 0, all on autopay
- **−0.098** the lowest predicted probability

> **What goes wrong.** A line subtracts the same 25 points from a bill at 30% and from a bill at 4%. The second has nothing left to lose.

#### [day2#logit-link] A scale on which a straight line can run on forever while the probability p stays between 0 and 1

*A scale without bounds*

| p | 0.04 | 0.20 | 0.50 | 0.80 | 0.96 |
| --- | --- | --- | --- | --- | --- |
| log(p / (1 − p)) | −3.2 | −1.4 | 0 | 1.4 | 3.2 |

- That scale is the logit, log(p / (1 − p)): from −∞ near p = 0 to +∞ near p = 1.
- One step on it moves p most near 0.5 and least near 0 or 1.
- A straight line on the logit scale is the logistic model.

#### [day2#family-from-outcome] A flag, a count and log m³ each need their own kind of model

*One recipe for every outcome*

- A family: the outcome's distribution, chosen from what the outcome is.
- A link: the scale on which the outcome's mean is a straight line.

| Outcome | Family | Link | A coefficient is |
| --- | --- | --- | --- |
| m³ a month (log) | normal | identity | a difference in log m³ |
| late or not | binomial | logit | a difference on the logit scale |
| leaks on a segment | Poisson | log | a difference in log rate |

Family and link make a generalised linear model (GLM): straight on the link scale; for a flag or a count, curved and bounded on the outcome's scale.

#### [day2#decile-plot] Group the bills by decile of the prediction and compare with the observed late rate

*Checking the predictions*

Figure: Mean prediction and observed rate in ten groups of 4,000 bills.

- In the middle the two agree.
- Lowest decile: the line predicts −4.1%; 2.8% are late.
- Largest gap: 6.9 points for the line, 2.4 for the logistic model.

#### [day2#when-lpm-ok] The straight line on the late flag, judged by its use

*A fair hearing*

- **Acceptable.** Predictions stay inside 0.1 to 0.9, and the question is one average difference, read as points.
- **Not acceptable.** Predicting a bill's probability, ranking households near the bounds, or any rare outcome.

> **Here.** Its −25 points matches the logistic average, −25.2. It is the bills, not the average, that the line gets wrong.

#### [day2#check-family] Which model fits the outcome?

*Checkpoint*

**Question:** A planner wants the probability that a new connection request is approved within 10 days, from the request's district, type and completeness. About 4% of incomplete requests are approved in time. Which model do you start from?

- A. A logistic model of the approved-in-time flag
- B. A linear model of the approved-in-time flag
- C. A linear model of the number of days to approval
- D. A Poisson model of the approved-in-time flag

#### [day2#lab-2-1] Linear against logistic

Lab 2.1 · 25 min

Fit late payment with a linear model and a logistic model, count the predictions below zero and above one, and compare predicted with observed rates by decile.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D2_1_linear_vs_logistic.ipynb)

- [ ] Late-payment rates by band and autopay (4 min)
- [ ] The linear probability model (5 min)
- [ ] Predictions outside zero and one (4 min)
- [ ] The logistic model (5 min)
- [ ] Predicted against observed, by decile (7 min)
- [ ] ✱ Stretch: Compare the two models' average difference for autopay

### Session 2: Reading a logistic model

#### [day2#s2] Reading a logistic model

*Session 2*

- Convert logistic coefficients to odds ratios
- Turn a coefficient into probability differences for stated profiles
- Report a probability difference with an interval

Course map: Day 2 of 4, session 2 of 4

#### [day2#odds-ratios] What does exp(coefficient) do to a bill's chance of being late?

*Reading a logistic coefficient*

p / (1 − p) is the odds, whose log is the logit; exp(coefficient) multiplies them: an odds ratio, exact and hard to use.

| Term | Odds ratio | 95% interval |
| --- | --- | --- |
| autopay | 0.100 | 0.092 to 0.110 |
| each past late payment | 1.59 | 1.54 to 1.64 |
| each extra person | 1.06 | 1.05 to 1.08 |
| each extra SAR on the bill | 1.003 | 1.003 to 1.004 |

> **What goes wrong.** "Autopay cuts late payment by 90%." It multiplies the odds by 0.1; the probability falls by less, and by a different amount for each household.

#### [day2#three-profiles] Three households the billing manager recognises

*Profiles*

- **A.** Social tariff, 7 people, a 180 SAR bill, 3 late payments in the past year.
- **B.** Standard tariff, 4 people, a 120 SAR bill, no late payments.
- **C.** Villa, 3 people, a 400 SAR bill, 1 late payment.

For each: the probability of a late bill without and with autopay, and the difference with an interval.

#### [day2#profiles-curve] One autopay coefficient: how many points does it move each household?

*One shift, three differences*

Figure: Each profile moves 2.3 units left on the log odds scale.

|  | Points | 95% interval |
| --- | --- | --- |
| A | −47.5 | −49.1 to −46.1 |
| B | −17.2 | −17.8 to −16.6 |
| C | −40.6 | −42.2 to −38.9 |

#### [day2#average-over-bills] Averaged over the bills described, autopay goes with 25 points less late payment

*Averaging over bills*

| Item | Value |
| --- | --- |
| all bills | −25.2 |
| standard | −22.3 |
| social | −26.5 |
| villa | −32.8 |

Average marginal effect of autopay in percentage points.

#### [day2#chose-autopay] Households chose autopay, so the difference describes them, not what promoting it would do

*Who chose autopay*

- **Write.** "Among households like A, bills on autopay were late about 48 points less often than bills without it (46 to 49)."
- **Do not write.** "Autopay would cut A's late payments by 48 points."

> **To learn the effect.** Offer autopay enrolment to a random half of A-like households and compare.

#### [day2#check-logistic] How big is the difference for this household?

*Checkpoint*

**Question:** The autopay odds ratio is 0.10. Without autopay, a household's predicted probability of a late bill is 5%. About how much lower is it for the same profile with autopay?

- A. 90 percentage points
- B. 25 percentage points
- C. 10 percentage points
- D. About 4.5 percentage points

#### [day2#lab-2-2] Three household profiles

Lab 2.2 · 25 min

Fit the late-payment model, turn the autopay coefficient into probability differences for three household profiles with intervals, and compare them with the single odds ratio.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D2_2_three_profiles.ipynb)

- [ ] Fit the model and read the odds ratios (5 min)
- [ ] Describe the three profiles (3 min)
- [ ] Predicted probabilities with and without autopay (6 min)
- [ ] Differences with intervals (6 min)
- [ ] One sentence per profile, without causal words (5 min)
- [ ] ✱ Stretch: Compute the average marginal effect of autopay over all bills

### Session 3: Counts and exposure

#### [day2#s3] Counts and exposure

*Session 3*

- Fit a Poisson model to counts
- Use the log of the exposure as an offset
- Read coefficients as rate ratios

Course map: Day 2 of 4, session 3 of 4

#### [day2#leak-question] Which mains leak more often, per kilometre, and by how much?

*The network engineer's question*

- 1,200 segments, weekly leak reports for 2026: 3,055 leaks.
- Segments run from 0.1 to 8 km; some entered service mid-year.
- The renewal budget goes to the mains with the highest rate.

#### [day2#exposure] Leaks grow with length and time in service: that exposure turns a count into a rate

*Counts need a denominator*

1. **Length** kilometres of main
2. **Time** weeks in service ÷ 52
3. **Exposure** kilometre-years: 0.1 to 8 here
4. **Rate** leaks per kilometre-year

#### [day2#offset] The offset puts log exposure in the model with its coefficient fixed at 1

*Exposure in the model*

```python
po = smf.glm("leaks ~ material + age_years + pressure_bar", data=s,
             family=sm.families.Poisson(),
             offset=np.log(s["km_years"])).fit()
```

log E[leaks] = log(km-years) + β₀ + β·x, so the β describe the rate per kilometre-year.

#### [day2#raw-vs-adjusted] Asbestos cement leaks 4.2 times as often as PVC per km: how much of that is the material?

*Raw and adjusted rates*

| Material | Leaks per km-year, raw |
| --- | --- |
| PVC | 1.12 |
| ductile iron | 1.71 |
| asbestos cement | 4.70 |

exp(β) of the Poisson model is a rate ratio: how many times the rate, other terms equal.

| Rate ratio | Poisson | 95% interval |
| --- | --- | --- |
| ductile iron | 1.09 | 0.98 to 1.22 |
| asbestos cement | 1.62 | 1.38 to 1.91 |
| age, per 10 years | 1.38 | 1.32 to 1.44 |
| pressure, per bar | 1.32 | 1.25 to 1.39 |

At equal age and pressure: 1.6 times, not 4.2.

#### [day2#expected-counts] Two 2 km mains: how many leaks a year should each expect?

*On the count scale*

- **10.4** asbestos cement, 40 years, 5 bar, 2 km
- **1.85** PVC, 10 years, 4 bar, 2 km

> **Pass the offset.** A prediction for a new main needs its exposure: `po.predict(new, offset=np.log(new["km_years"]))`.

#### [day2#zero-leaks] 437 segments had no leak all year: they are counts of 0, not missing rows

*Zero is a count*

- 46% of PVC segments had no leak, 17% of asbestos cement.
- Dropping them keeps only the mains that happened to leak.
- Every ratio moves towards 1; the base rate rises by half.

|  | All 1,200 segments | Zeros dropped |
| --- | --- | --- |
| asbestos cement against PVC | 1.62 | 1.44 |
| age, per 10 years | 1.38 | 1.29 |
| PVC, 10 years, 4 bar: leaks per km-year | 0.92 | 1.43 |

#### [day2#ratios-multiply] A rate ratio of 1.38 per 10 years of age: what goes with 20 years?

*Rate ratios multiply*

| Older by | Rate ratio | More leaks |
| --- | --- | --- |
| 1 year | exp(β) = 1.033 | 3.3% |
| 10 years | exp(10β) = 1.38 | 38% |
| 20 years | 1.38² = 1.90 | 90%, not 76% |
| 30 years | 1.38³ ≈ 2.6 | about 160% |

- Choose the step the reader cares about: per decade, per bar.
- Two bar more pressure: 1.32² = 1.74, at equal age and material.
- 10 × exp(β) = 10.3 is not a rate ratio of anything.

#### [day2#other-exposures] Any count with an exposure is a rate, and the offset model fits them all

*The same offset elsewhere*

| Count | Exposure | Rate reported |
| --- | --- | --- |
| leaks on a main | kilometres × years in service | leaks per km-year |
| low-pressure complaints | customers × months | complaints per 1,000 customer-months |
| first faults of meters | weeks each meter was followed | faults per 1,000 meter-weeks |

Day 4 returns to the last row: time to a fault, when most meters have not failed yet.

#### [day2#check-offset] What does the offset do?

*Checkpoint*

**Question:** A colleague fits leak counts on material and age with a Poisson model and no offset. Segments of asbestos cement happen to be shorter on average. What happens to the asbestos-cement coefficient?

- A. Nothing: a Poisson model accounts for length
- B. It compares counts, not rates, so short asbestos-cement mains look less leaky than they are
- C. Its standard error grows, but the estimate is fine
- D. Only predictions change; coefficients are unaffected

#### [day2#lab-2-3] Leaks with an exposure

Lab 2.3 · 25 min

Turn weekly leak reports into a year's count per pipe segment, fit a Poisson model with log kilometre-years as an offset, and read material, age and pressure as rate ratios.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D2_3_poisson_offset.ipynb)

- [ ] Weekly reports into one count per segment (5 min)
- [ ] Exposure: kilometres times years in service (4 min)
- [ ] The Poisson model with an offset (6 min)
- [ ] Rate ratios with intervals (6 min)
- [ ] Expected leaks for two segments (4 min)
- [ ] ✱ Stretch: Fit log length as a predictor in place of the offset and read its coefficient

### Session 4: Overdispersion

#### [day2#s4] Overdispersion

*Session 4*

- Measure dispersion from a fitted Poisson model
- Fit a negative binomial model with the same exposure
- Compare effects and intervals on the count scale

Course map: Day 2 of 4, session 4 of 4

#### [day2#poisson-promise] A Poisson model promises that a count's variance equals its mean

*An assumption you can check*

- Mains of the same material and age still differ: soil, workmanship, traffic.
- That hidden leakiness makes counts vary more than the model allows: overdispersion.
- The coefficients survive; the **standard errors are too small**.

#### [day2#mean-variance] Do the leak counts keep the Poisson promise?

*Checking the promise*

Figure: Ten groups of 120 segments by fitted mean.

- The top group: mean 10.7, variance 153.
- The Pearson dispersion, the variance relative to what the model allows: **2.32**; about 1 if the Poisson model fitted.
- The curve mean + α·mean², the variance of the negative binomial model, follows the points.

#### [day2#negative-binomial] The negative binomial adds one parameter for the extra variance

*One more parameter*

```python
nb = smf.negativebinomial(
    "leaks ~ material + age_years + pressure_bar",
    data=s, exposure=s["km_years"]).fit(disp=0)
```

|  | Poisson | Neg. binomial |
| --- | --- | --- |
| α | 0 | 0.60 (0.50 to 0.71) |
| AIC | 4,968 | 4,240 |

variance = μ + α·μ². With α = 0 it is the Poisson model.

#### [day2#intervals-widen] The rate ratios barely move; their intervals widen by 1.6 to 1.8 times

*Honest intervals*

Figure: Rate ratios with 95% intervals: Poisson in coral, negative binomial in teal.

#### [day2#count-scale] Per 10 km a year, asbestos cement has about 11 more leaks than PVC

*On the count scale*

- **10.1** Poisson: 6.6 to 13.3
- **10.8** negative binomial: 4.7 to 16.9

> **The evidence of LO2.** Effects on the count scale with honest intervals.

#### [day2#check-dispersion] What does a dispersion of 2.3 change?

*Checkpoint*

**Question:** A Poisson model of leak counts has a Pearson dispersion of 2.3. Its rate ratio for asbestos cement is 1.62 with a 95% interval of 1.38 to 1.91. What should the network engineer expect from a negative binomial refit?

- A. A much smaller rate ratio, since the Poisson estimate is inflated
- B. The same interval, with a better AIC
- C. A similar rate ratio with an interval more than one and a half times as wide
- D. No answer: overdispersed counts need a separate model for the zeros

#### [day2#lab-2-4] Dispersion and the negative binomial

Lab 2.4 · 25 min

Test the leak model's dispersion, refit it as a negative binomial model, and set rate ratios and expected counts with their intervals side by side for the two models.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D2_4_negative_binomial.ipynb)

- [ ] Variance against mean in groups (5 min)
- [ ] The Pearson dispersion statistic (4 min)
- [ ] The negative binomial fit (5 min)
- [ ] Standard errors and intervals side by side (6 min)
- [ ] Effects on the count scale (5 min)
- [ ] ✱ Stretch: Run the auxiliary-regression test of dispersion

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Family from the outcome.** A flag is binomial, a count is Poisson or negative binomial, before any fit.
- **Read on the reader's scale.** Probability differences at stated profiles; expected counts with their exposure.
- **Check the variance.** A dispersion well above 1 means the Poisson intervals are too narrow.

#### [day2#next] Day 3: Check and repair

*Next*

The analyst who left handed over five model specifications. Five problems are planted in them. Tomorrow you find them and write the diagnosis log.

## Day 3: Check and repair

Five seeded problems in a previous analyst's models, found and repaired

#### [day3#title] Check and repair

*SDAIA Academy · Regression and Generalised Linear Modelling*

Day 3: Five seeded problems in a previous analyst's models, found and repaired

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-301

#### [day3#agenda] Check and repair

*Today*

- **Session 1 · Residuals that tell you something**: Raw residuals of a yes-or-no model say nothing; binned residuals against each predictor show what the model missed
- **Session 2 · Influential observations**: A few observations can carry a fit: leverage and Cook's distance find them, and the data tell you what to do with them
- **Session 3 · Simulation-based checks**: Simulate new data from the fitted model and ask whether it looks like the data you have
- **Session 4 · Separation and error structure**: A variable that separates the outcome breaks a logistic fit, and a variance funnel breaks the classical standard errors

#### [day3#review-day2] Which statement about the leak model is right?

*Review of Day 2*

**Question:** A Poisson leak model with offset log(km-years) gives asbestos cement a rate ratio of 1.62; its dispersion is 2.3. What can the network engineer's note say?

- A. Asbestos-cement mains have 1.62 more leaks a year than PVC mains
- B. Asbestos cement leaks at about 1.6 times the rate of PVC at equal age and pressure, with an interval wider than the Poisson one
- C. Replacing asbestos cement with PVC will cut leaks by 38%
- D. Nothing, because the model is overdispersed

### Session 1: Residuals that tell you something

#### [day3#s1] Residuals that tell you something

*Session 1*

- Explain why raw logistic residuals are uninformative
- Draw binned residuals against a predictor with their band
- Find a missing term and show the repaired fit

Course map: Day 3 of 4, session 1 of 4

#### [day3#handover-files] Five model specifications, four questions, and nobody has checked them

*The case*

| Model | What it is for | Family |
| --- | --- | --- |
| late_v1 | monthly late-payment forecast | logistic |
| late_v2 | the "improved" version, said to fit almost perfectly | logistic |
| district_leaks | district leak rates against age and pressure | least squares |
| leaks | leaks per segment for the renewal plan | Poisson with offset |
| consumption | m³ a month for the supply plan | least squares, classical errors |

#### [day3#check-before-trust] Every model the previous analyst left runs, converges and prints sensible-looking coefficients

*The habit*

- Converging is not a check: checks compare what the model implies with what the data show.
- Each check targets one assumption: the form of a term, single units, the distribution, the structure.

- **The log.** Problem, evidence, fix. One line per problem, with numbers. It is the diagnostics section of the capstone, which carries 30% of its rubric.

#### [day3#raw-residuals] Raw residuals of a yes-or-no model, plotted against a predictor

*Checking a logistic model*

- A late bill leaves 1 − p; an on-time bill leaves −p.
- Plotted against anything, they form two curved bands.
- Information appears only in **averages** of many residuals.

- **Average them.** Binned residuals: sort by a predictor, cut into 20 bins, plot each bin's mean residual with a ±2 SE band. About one bin in 20 falls outside when the form is right.

#### [day3#binned-plot] Binned against the bill, do the residuals stay inside the band?

*The bill term*

Figure: Mean residual in 20 bins of 2,000 bills. Lab 3.1.

- Small bills: late less often than the model says (−5.3 points).
- Middle bills: more often (+2 to +3 points); the largest bills: less often again.
- 7 of 20 bins outside; with the log of the bill, none. AIC falls from 35,947 to 35,798.

#### [day3#per-predictor] Binned residuals against each predictor and against the fitted probability

*Where to bin*

- **7** bins outside, against the bill
- **0** against household size
- **1** against past late payments

> **What goes wrong.** A misfit in one predictor can be partly averaged away when residuals are binned by the fitted probability, which mixes all predictors. The stretch item tests it.

#### [day3#log-line-one] A log line names the problem, the evidence with its number, and the fix

*The diagnosis log*

| Problem | Evidence | Fix |
| --- | --- | --- |
| missing non-linear term | late_v1: 7 of 20 binned residuals against bill_sar outside the 2-SE band, negative for small bills | np.log(bill_sar): 0 bins outside; AIC 35,947 to 35,798 |

> **Not acceptable.** "Residuals looked a bit off, so I added a log." Without the number nobody can check the claim.

#### [day3#check-binned] What does this residual plot tell you?

*Checkpoint*

**Question:** For a logistic model of meter faults, binned residuals against meter age are positive for the youngest and oldest meters and negative in between; 6 of 20 bins sit outside the band. What do you do?

- A. Nothing: some bins always fall outside
- B. Switch to a Poisson model of faults
- C. Widen the standard errors to allow for it
- D. Give age a curved term, such as a spline, and plot the binned residuals again

#### [day3#lab-3-1] Binned residuals

Lab 3.1 · 25 min

Draw binned residual plots for the previous analyst's late-payment model, find the bill term that should be on the log scale, refit, and write the first line of the diagnosis log.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D3_1_binned_residuals.ipynb)

- [ ] Fit the previous analyst's model as he wrote it (3 min)
- [ ] Raw residuals, and why they do not help (3 min)
- [ ] Binned residuals against each predictor (8 min)
- [ ] Add the log term and refit (6 min)
- [ ] The first line of the diagnosis log (5 min)
- [ ] ✱ Stretch: Draw binned residuals against the fitted probability; then read the log-bill coefficient for a 10% higher and a doubled bill

### Session 2: Influential observations

#### [day3#s2] Influential observations

*Session 2*

- Compute leverage and Cook's distance for a fitted model
- Find the most influential units and refit without them
- Trace an influential unit to its cause before deciding

Course map: Day 3 of 4, session 2 of 4

#### [day3#age-backwards] The previous analyst's district model says older mains leak less

*A coefficient backwards*

**−4.5** leaks per 100 km for each year of mean age, 30 districts

- **Against lab 2.3.** On 1,200 segments, each 10 years of age went with about 38% more leaks per kilometre-year.

A fit on 30 points can be carried by a few of them: those points are influential.

#### [day3#districts-plot] Two districts sit far above the rest; a third sits alone at an age of 2.5 years

*Thirty districts*

Figure: The previous analyst's summary: leaks per 100 km against mean main age, 30 districts.

#### [day3#leverage-cooks] Leverage is how unusual the predictors are; Cook's distance is how much the fit moves without the point

*Two kinds of unusual*

| District | Leverage | Cook's distance | Why it stands out |
| --- | --- | --- | --- |
| D21 | 0.08 | 0.50 | a huge residual |
| D30 | 0.70 | 0.39 | predictors far from the rest |
| D08 | 0.07 | 0.18 | a huge residual |
| D24 | 0.25 | 0.04 | next largest |

Mean leverage 3/30 = 0.10; a common flag for Cook's distance is 4/n = 0.13.

#### [day3#dont-just-drop] Without the three, the age slope turns positive; but first ask what each district is

*Three unusual districts*

1. **D08, D21** Kilometres a tenth of the segment table's: keyed in tens of km
2. **Correct** Recompute from segments.csv
3. **D30** Real: a new district of young mains at high pressure
4. **Keep** Report with and without it

> **What goes wrong.** Dropping points until the fit looks right. Errors are corrected; real units stay.

#### [day3#aggregation-loses] Two ways to answer the network engineer: 30 district averages or 1,200 segments

*Choosing the data*

- **District averages.** 30 points; one keying error reverses a slope; age and pressure barely vary between districts.
- **Segment level.** 1,200 rows with their own age and pressure; the count model of Day 2, with exposure and the right family.

#### [day3#check-influence] What do you do with this district?

*Checkpoint*

**Question:** In a model of 30 district rates, one district has leverage 0.7 and Cook's distance 1.5. Its data are correct: a new district with unusually high pressure. What goes in the report?

- A. Keep it, and report the estimates with and without it, saying the pressure result leans on one district
- B. Delete it as an outlier, since its Cook's distance is above 1
- C. Keep it and say nothing, since the data are correct
- D. Take the log of the leak rate so that it is no longer influential

#### [day3#lab-3-2] Influential districts

Lab 3.2 · 25 min

Fit the previous analyst's district model of leaks per 100 km, find the three most influential districts, refit without them, then trace two to a unit error in the pipe lengths and keep the third.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D3_2_influential_districts.ipynb)

- [ ] Fit the district model (3 min)
- [ ] Leverage and Cook's distance (6 min)
- [ ] The three districts and the refit without them (6 min)
- [ ] Recompute the kilometres from the segment table (6 min)
- [ ] The second line of the diagnosis log (4 min)
- [ ] ✱ Stretch: Compute DFBETA for the age coefficient

### Session 3: Simulation-based checks

#### [day3#s3] Simulation-based checks

*Session 3*

- Simulate replicate data sets from a fitted count model
- Choose a test statistic that matters to the question
- Judge a model by where the observed statistic falls

Course map: Day 3 of 4, session 3 of 4

#### [day3#simulate-from-fit] If the model is right, data simulated from it look like the data you have

*The idea*

1. **1 · Fit** the model to the data
2. **2 · Simulate** 1,000 replicate data sets: new outcomes drawn from the fit
3. **3 · Compute** a statistic that matters, in each
4. **4 · Compare** with the observed value

> **Day 1 in reverse.** Fake data checked the method; these replicates check the model against the data.

#### [day3#choose-statistic] Choose a statistic the model was not fitted to match

*Choosing the statistic*

- **Total leaks.** Useless: a Poisson model reproduces 3,055 by construction.
- **Share with no leak.** 36.4% of segments. The network engineer plans inspection crews with it.
- **Largest count.** 75 leaks on one segment. The worst main sets the repair budget.

#### [day3#zeros-plot] Where does the observed share of zero-leak segments fall among the replicates?

*The share of zeros*

Figure: Share of segments with no leak in 1,000 replicate years from each fit.

Beyond every Poisson replicate; in the middle of the negative binomial ones.

#### [day3#nb-simulation] A negative binomial count is a Poisson count with a gamma-distributed rate

*Simulating counts*

```python
def replicate_nb(mu, alpha, R, gen):
    lam = mu * gen.gamma(1 / alpha, alpha, size=(R, len(mu)))   # mean 1, variance alpha
    return gen.poisson(lam)
```

Each replicate gives each segment its own hidden leakiness: exactly what the Poisson model leaves out.

#### [day3#zero-inflation] 36.4% of segments had no leak: more zeros than the Poisson model allows

*The next model*

- Excess zeros against a Poisson model are often just overdispersion.
- Here the negative binomial reproduces both the zeros and the largest count.
- A zero-inflated model adds units that can only be zero; use one only when the simpler model fails the check, and with that story: mains that cannot leak at all.

#### [day3#check-simulation] Which check would reveal the problem?

*Checkpoint*

**Question:** A Poisson model of complaints per district-month will be used to staff the call centre for the busiest months. You can simulate 1,000 replicate years from it. Which statistic makes the most useful check?

- A. The total number of complaints in the year
- B. The mean temperature of the months
- C. The largest monthly count in any district
- D. The coefficient of temperature

#### [day3#lab-3-3] The share of zeros

Lab 3.3 · 25 min

Simulate replicate leak counts from the Poisson and negative binomial fits, compare the share of segments with no leak and the largest count with the observed values, and log the result.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D3_3_share_of_zeros.ipynb)

- [ ] Observed share of zeros and largest count (3 min)
- [ ] Simulate from the Poisson fit (7 min)
- [ ] Simulate from the negative binomial fit (6 min)
- [ ] Where the observed values fall (5 min)
- [ ] The third line of the diagnosis log (4 min)
- [ ] ✱ Stretch: Add the uncertainty of the coefficients to the simulation

### Session 4: Separation and error structure

#### [day3#s4] Separation and error structure

*Session 4*

- Recognise separation from its symptoms
- Repair a separated fit and say why the variable does not belong
- Use heteroskedasticity-consistent standard errors on a funnel

Course map: Day 3 of 4, session 4 of 4

#### [day3#too-good] A coefficient of 27 with a standard error of 6,675 is a symptom, not a finding

*A fit too good*

| late_v2 term | Coefficient | Std. error |
| --- | --- | --- |
| log bill | 0.88 | 0.05 |
| autopay | −2.30 | 0.05 |
| notice_sent | 27.2 | 6,675 |

- A convergence warning.
- AIC 28,434 against 35,798: "almost perfect".
- One term's standard error in the thousands.

#### [day3#separation-table] The disconnection notice against late payment, bill by bill

*The cross-table*

All 2,622 bills with a notice were late. A predictor that splits the outcome perfectly causes separation: its coefficient runs off towards infinity.

| notice_sent | on time | late |
| --- | --- | --- |
| 0 | 31,406 | 5,972 |
| 1 | 0 | 2,622 |

- **The repair.** Remove it. A disconnection notice is sent after a bill is 30 days late: it comes after the outcome, so it cannot be used to predict it.

> **When the separating variable is legitimate** (a rare category with no late bills), use a fit that shrinks the coefficient, such as Firth's method, and say so.

#### [day3#funnel] In cubic metres, the residual spread grows almost fourfold with the fitted value

*The funnel*

Figure: The previous analyst's consumption model on the m³ scale, 40,000 bills. Lab 3.4.

- 4.9 m³ in the lowest decile, 19.3 in the highest.
- Classical standard errors assume one spread for every bill.
- The estimates are fine; their uncertainty is not.

> **Recap.** A spread that changes across observations is heteroskedasticity; heteroskedasticity-consistent (robust) standard errors, such as HC3, stay honest under it.

#### [day3#hc3] Heteroskedasticity-consistent errors change the uncertainty, not the estimates

*Robust errors*

| Term | Estimate, m³ | Classical SE | HC3 SE | Ratio |
| --- | --- | --- | --- | --- |
| household size | 2.63 | 0.026 | 0.033 | 1.31 |
| social band | −5.75 | 0.122 | 0.103 | 0.85 |
| villa band | 16.06 | 0.134 | 0.187 | 1.40 |

Not always wider: the social band sits where the spread is small, so its robust error is smaller.

#### [day3#the-log] Five problems, five pieces of evidence, five repairs

*The diagnosis log*

| Problem | Evidence | Fix |
| --- | --- | --- |
| missing non-linear term | 7 of 20 bins outside, against the bill | log of the bill |
| influential districts | D21, D30, D08 reverse the age slope | correct D08 and D21; report with and without D30 |
| overdispersion | 36.4% zeros; Poisson replicates at most 31.0% | negative binomial |
| separation | notice_sent: 27.2 with SE 6,675 | remove a post-outcome flag |
| non-constant variance | spread 3.9 times larger at the top | HC3, or the log model |

#### [day3#check-separation] What explains this fit?

*Checkpoint*

**Question:** A logistic model of whether a customer cancels includes "closing letter printed". Its coefficient is 31 with a standard error of 9,000, and the model's AIC is far better than without it. What is the likely explanation?

- A. The letter is by far the strongest driver of cancelling
- B. The letter is printed only for customers who cancel, so it separates the outcome and must be removed
- C. The sample is too small; collect more months
- D. Use HC3 standard errors and keep the term

#### [day3#lab-3-4] Separation and robust errors

Lab 3.4 · 25 min

Repair the previous analyst's logistic fit, which a notice flag separates, then find the funnel in his consumption model, set classical and heteroskedasticity-consistent errors side by side, and close the diagnosis log with the corrected models.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-301/blob/main/labs/D3_4_separation_hc.ipynb)

- [ ] The separated fit and its symptoms (5 min)
- [ ] The cross-table that explains it, and the repair (5 min)
- [ ] The funnel in the consumption model (5 min)
- [ ] Classical against robust standard errors (5 min)
- [ ] The full diagnosis log and the corrected models (5 min)
- [ ] ✱ Stretch: Fit the separated model with a small penalty and compare

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **One tool per assumption.** Binned residuals for form, influence for single units, replicates for the distribution.
- **Trace before you delete.** Errors are corrected; real units stay and are reported both ways.
- **Log with numbers.** Problem, evidence, fix: the diagnostics section of your capstone.

#### [day3#next] Day 4: Clusters, lifetimes and many predictors

*Next*

Households grouped in districts of very different sizes, meters followed to their first fault, 120 candidate predictors, and a report the planner can read. Tomorrow you also choose your capstone brief.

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
| household_size:villa 0.019 (SE 0.002) | Each extra member: 5.0 m³ a month for villas (4.8 to 5.2), 2.3 on the standard tariff |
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

## Capstone: Capstone project presentations

An eight-minute defence of a regression analysis, then four minutes of questions

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Regression and Generalised Linear Modelling*

Capstone: An eight-minute defence of a regression analysis, then four minutes of questions

Data Science Track · 4 teaching days + capstone day · 8 min talk and demo · 4 min Q&A · DS-301

#### [capstone#agenda] How the day runs

*Capstone*

- **Expectations and final preparation**: the rubric, the defence, a last rerun from the raw data
- **Defences**: each defence, then questions in which the assessor changes the model
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#rubric] The rubric

*How defences are scored*

| Item | Value |
| --- | --- |
| Specification | 20% |
| Diagnostics | 30% |
| Uncertainty | 20% |
| Interpretation | 20% |
| Reproducibility | 10% |

> **Every check with its number.** A diagnostic named without its evidence and its fix scores as not done.

#### [capstone#format] 8 minutes of defence, then 4 minutes of questions

*Format*

- **1 · The brief.** The question, the use and the estimand. One slide or one README section.
- **2 · The model and its checks.** Terms, family, diagnostics: what failed and what you changed.
- **3 · Effects and limits.** In the reader's units with intervals, and what they do not mean.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#the-question-round] The assessor changes one term or the family; you predict the result before re-running

*The 4 minutes of questions*

- "Drop the interaction: what happens to the villa effect?"
- "Use Poisson instead: which interval narrows?"
- "Remove the district term: what happens to the programme's standard error?"

- **What is scored.** The direction and rough size of the change, and the reason. A wrong prediction with the right reasoning still earns credit.

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | Brief |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final preparation · 20 minutes

*Before the first defence*

Clone your repository into a fresh folder and rerun the notebook from the raw data. Then rehearse once.

#### [capstone#now-presenting] Defence

*Now defending*

##### Questions

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several analyses got right.
- **Common gaps.** What most analyses would fix next.
- **Planted problems found.** Which briefs' hidden problems were caught, and by which check.

#### [capstone#what-next] Keep going

*After the course*

- **Follow-up task:** critique a published regression from your own field with the checklist in labs/followup/README.md
- **Your repository stays yours:** keep it rerunnable and add the next check you named today

Next Academy courses: DS-303 Causal Inference from Observational Data, DS-305 Uncertainty, Interpretability and Model Validation, DS-401 Bayesian Modelling and Decisions under Uncertainty.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Regression and Generalised Linear Modelling
