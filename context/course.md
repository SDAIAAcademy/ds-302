---
course: "Online Experiments and A/B Testing"
code: "DS-302"
version: "2027.5.1"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-302/"
---

# Online Experiments and A/B Testing

Run trustworthy online experiments, including tests of AI features, and defend a launch, iterate or stop decision with the right interval

Participants run the statistics behind an experimentation programme that includes tests of AI features. On a synthetic event stream from a fictional food-delivery marketplace (the case organisation), they check tests for trust problems, analyse triggered exposure, reduce variance with pre-experiment data, compute intervals for ratio metrics, design sequential tests for daily monitoring, set guardrails for latency, cost and harm, and measure interference through shared couriers, ending on a mock review board that decides launch, iterate or stop.

- **Audience:** Specialists. Analysts and data scientists who have completed the level 200 set or can show equivalent work: an analysis or model they built, validated and can explain.
- **Prerequisites:** DS-201 Statistical Inference by Simulation; DS-205 Designing and Reading Experiments; Writes SQL with joins and window functions over event logs; Pre-work: two hours on power and the two-sample test, with an entry quiz (see labs/README.md); Setup: a laptop processor with uv, or Google Colab. No lab calls a model or downloads one. Run 00_setup_check before Day 1.
- **Case study:** A food-delivery marketplace: The case organisation is a fictional food-delivery marketplace in six Saudi cities whose experimentation programme now tests AI features: AI-ranked search and an in-app chat assistant. Participants check its tests for trust problems, size and analyse the AI-ranked search test with variance reduction and ratio intervals, monitor tests daily without inflating false wins, measure how a dispatch test is biased by shared couriers, and sit on its review board. All data is synthetic and generated with fixed seeds: 200,000 customers, about two million orders, a daily-peeking simulator and a marketplace simulator.

## Outcomes

- LO1 (Applied): Apply regression adjustment with pre-experiment data and report the sample-size saving, given a test with 28 days of pre-period data per customer
- LO2 (Applied): Compute intervals for ratio metrics with the delta method and with a bootstrap over the randomisation unit, given order-level logs from a customer-randomised test
- LO3 (Applied): Implement group sequential and always-valid tests and measure their false-positive rates under daily monitoring by simulation, given a simulator with and without a true effect
- LO4 (Performance): Design the metric set, power and decision rule for launching an AI feature, given a proposed AI-ranked search change with goals and expected traffic
- LO5 (Performance): Diagnose interference in a marketplace test and design a switchback alternative with its power, given a simulator in which treated customers take couriers from control customers
- LO6 (Performance): Review experiment write-ups and decide launch, iterate or stop for each, given five write-ups with seeded faults such as sample ratio mismatch, peeking and novelty decay

## Day 1: Trustworthy experiments

Before any interval: who was assigned, who was exposed, and whether the split can be trusted

#### [day1#title] Trustworthy experiments

*SDAIA Academy · Online Experiments and A/B Testing*

Day 1: Before any interval: who was assigned, who was exposed, and whether the split can be trusted

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-302

#### [day1#agenda] Trustworthy experiments

*Today*

- **Session 1 · Assignment, exposure and triggering**: Who was randomised, who saw the change, and why the triggered effect is the one to estimate
- **Session 2 · Sample ratio mismatch and A/A tests**: A split that is not what was planned voids the result; A/A tests show the false-win rate the analysis really has
- **Session 3 · Metrics for AI features**: A primary metric that measures the goal, and guardrails for what an AI feature adds: latency, cost and harm
- **Session 4 · Sizing tests on heavy-tailed metrics**: Sample size from the coefficient of variation and by simulation on the real distribution, for the triggered population

#### [day1#course-map] The course at a glance

*Online Experiments and A/B Testing*

#### [day1#setup-check] One notebook proves your machine is ready

*Before the first lab*

```bash
# file: labs/
uv sync
uv run jupyter lab
# then run 00_setup_check.ipynb
```

In Colab, open the notebook from the course page: its first cell clones the repository and installs the libraries.

- **Nothing to download**: no model, no dataset. The data of the case organisation, a food-delivery marketplace, is generated on your machine, the same on every run.
- **No key**: no lab calls a hosted model; the chat-assistant test of Day 4 is analysed from its logs.
- **Quick mode**: `DS302_QUICK=1` uses 30,000 customers in place of 200,000. The slides quote full mode.

#### [day1#meet-the-marketplace] The marketplace tests everything, and now it tests AI features

*The case study*

- **The marketplace.** A fictional food-delivery app in six Saudi cities: 200,000 active customers, restaurants, and couriers shared by everyone.
- **Two AI features.** AI-ranked search (test T-101) and an in-app chat assistant (T-401). Each adds latency, cost and new ways to harm.
- **The people.** The head of experimentation chairs the review board. The search product manager owns search. The head of courier operations runs couriers. The data protection officer protects data. You are the analyst.

All data is synthetic: about two million orders over 28 test days and the 28 days before them, the pre-period.

#### [day1#course-assumes] What this course assumes

*Refresher*

- An A/B test randomly splits units into two arms: control keeps the current version, treatment gets the change.
- Variance is the mean squared distance from the mean; its square root is the standard deviation (SD).
- An estimate's standard error is its typical miss from sample to sample; ± 1.96 of them gives a 95% interval.
- A p-value is the chance of a gap at least this large if the change did nothing; below the significance level alpha, usually 0.05, it is significant.
- Power: the chance a test detects a true effect of a given size; 80% is usual.
- An estimate has bias when it misses the truth on average, however large the test.

### Session 1: Assignment, exposure and triggering

#### [day1#s1] Assignment, exposure and triggering

*Session 1*

- Separate assignment, exposure and the trigger condition in an event log
- Compute a triggered effect and the diluted overall effect from it
- Explain why counterfactual logging keeps the control group comparable

Course map: Day 1 of 4, session 1 of 4

#### [day1#three-events] Every test log records three different events

*Who was in the test*

1. **1 · Eligible** Active in the last 90 days: all 200,000 customers
2. **2 · Assigned** Day 0: an arm for each customer, 50/50
3. **3 · Exposed** Reached the point where the change can matter: the first search

> **Triggering.** Analyse the customers whose exposure condition held, in both arms. The others can only add noise.

#### [day1#counterfactual-logging] Which control customers do the triggered ones compare with?

*Triggering the control arm*

- **Wrong.** Triggered treatment customers against all control customers: the groups differ, as searchers order more.
- **Right.** Control logs "would have seen the AI ranking" at the same moment: counterfactual logging. Both arms are cut by one rule, so randomisation holds inside it.

> **The trigger must not depend on the treatment.** A search comes before the ranking, so it is safe. "Clicked a result" would not be.

> **Recap.** A chi-square test compares observed counts with the counts a claim predicts, such as a 50/50 plan or equal rates in both arms.

Lab 1.1 runs one on the trigger counts: 42.45% of control, 42.63% of treatment, p = 0.40.

#### [day1#exposure-sql] Exposure is one left join and a minimum

*Exposure in SQL*

```sql
-- file: exposure.sql
select a.customer_id, a.variant, f.exposed_day
from assignments a
left join (select customer_id, min(day) as exposed_day
           from searches where day >= 0
           group by customer_id) f
  on f.customer_id = a.customer_id
```

- **Left join**: a customer who never searched stays, with a NULL exposure day.
- The same pattern counts orders per customer: `coalesce(o.orders, 0)` keeps the customers who did not order.

#### [day1#diluted-vs-triggered] The same difference, over everyone assigned and over the triggered

*One test, two populations*

| Population | Customers | Orders per customer, difference | 95% interval | Relative |
| --- | --- | --- | --- | --- |
| All assigned | 200,000 | +0.104 | +0.049 to +0.159 | +2.0% |
| Triggered | 85,080 | +0.253 | +0.163 to +0.343 | +3.9% |

> **Dilution.** The overall difference is about the triggered one times the trigger rate: 0.253 × 0.425 = 0.108, against 0.104 measured.

#### [day1#dilution-formula] Untriggered customers add variance and no signal

*Why dilution costs power*

- The effect shrinks by the trigger rate, here 0.425.
- The noise does not shrink: 57% of the customers still vary.
- Shrinking the effect to 0.425 of its size multiplies the customers needed by 1 / 0.425² ≈ 5.5. The assigned population is only 1 / 0.425 ≈ 2.4 times the triggered one.

**5.5 vs 3.7** standard errors from zero: triggered against diluted (Lab 1.1)

#### [day1#check-trigger] Which comparison estimates the effect of AI ranking?

*Checkpoint*

**Question:** T-101 assigned 200,000 customers; 85,080 searched. You want the effect of the new ranking on the people it can reach. Which comparison do you report?

- A. Treatment customers who searched against all control customers
- B. Customers who searched in treatment against customers who searched in control
- C. All treatment customers against all control customers, because it uses more data
- D. Each searcher's orders before and after the first search

#### [day1#lab-1-1] Triggered and diluted effects in SQL

Lab 1.1 · 25 min

Trace assignment and exposure in SQL and compare the triggered effect with the diluted overall effect, on the event stream of the AI-ranked search test.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D1_1_triggered_exposure.ipynb)

- [ ] Read the four tables and their keys (4 min)
- [ ] Join assignments to the first search: who was exposed, when (6 min)
- [ ] Orders per customer, all assigned against triggered, in SQL (6 min)
- [ ] Two effects with intervals, and the dilution formula (6 min)
- [ ] Check: exposure is balanced between the arms (3 min)
- [ ] ✱ Stretch: Count only orders after exposure and say what changes

### Session 2: Sample ratio mismatch and A/A tests

#### [day1#s2] Sample ratio mismatch and A/A tests

*Session 2*

- Test a split against its plan with a chi-square test
- Locate the cause of a mismatch by segment
- Measure a false-positive rate with A/A reshuffles of real data

Course map: Day 1 of 4, session 2 of 4

#### [day1#srm-what] T-203 planned a 50/50 split and got 49.4%

*The first check on every test*

- Observed: 50,221 control and 49,028 treatment users.
- A chi-square test against the plan: p = 0.00015.
- A split that differs from its plan is a sample ratio mismatch (SRM). The missing users were not missing at random: the arms no longer compare.

**49.4%** treatment share in T-203, against 50% planned

> **Never read the metrics of a test that fails this check.** Find the cause first.

#### [day1#srm-causes] Three ways an arm loses users

*Where mismatches come from*

- **Lost.** The treatment crashes or loads slower on one build, so its users never log an exposure.
- **Filtered.** A bot filter or a data-quality rule removes more users from one arm.
- **Redirected.** A treatment that redirects or reloads assigns some users twice or not at all.

All three happen after assignment. Diagnose by splitting the counts by every dimension that could lose users unevenly: platform, build, day, browser.

#### [day1#srm-by-build] T-203's treatment share, build by build

*Finding the cause*

| Item | Value |
| --- | --- |
| iOS 17.2 | 50.3% |
| iOS 17.3 | 50.1% |
| Android 7.3 | 50.6% |
| Android 7.4 | 46.4% |
| Web | 49.3% |

Treatment share of T-203 users by app build, 14 days.

Build 7.4 loses about one treatment user in seven.

#### [day1#aa-tests] Reshuffle real data to measure the false-win rate you really have

*Calibrating the analysis*

1. Take 28 days of pre-period revenue per customer.
2. Split the customers at random into two halves. Nothing differs between them: an A/A test.
3. Run the analysis you plan to use. Record p.
4. Repeat 500 times. Count p below 0.05: each is a false win, also called a false positive.

> **Recap.** A t-test compares two means; Welch's version allows unequal spreads.

**5.8%** false wins over 500 reshuffles, Welch t-test per customer (expected 5% ± 1.9)

- Run per customer, the test is calibrated on this revenue, giant orders and all.

#### [day1#novelty] A lift can change over the weeks of a test

*A trust problem in time*

- Customers try the change because it is different, and the lift fades: a novelty effect.
- Customers used to the old version resist at first, and the lift grows: a primacy effect.
- Check the effect by week since first exposure, not only in total.

- **Day 4.** The chat assistant lifts orders by 5.8% in week one and by nothing measurable in week four. Lab 4.1 measures it.

#### [day1#check-srm] The result looks good, the split does not

*Checkpoint*

**Question:** A 50/50 test shows +3% orders with p = 0.002. Its sample ratio check gives p = 0.0004: the treatment arm has 1.2% fewer users than planned. What do you do?

- A. Report the lift: the arms are large and the gap is only 1.2%
- B. Reweight the treatment arm up to 50% and report the adjusted lift
- C. Report no result, find where users are lost, fix it and rerun
- D. Correct both p-values for the number of tests and report what survives

#### [day1#lab-1-2] Sample ratio and A/A checks

Lab 1.2 · 25 min

Run A/A and sample ratio checks on three tests and name the faulty one, then find the segment that causes the mismatch.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D1_2_srm_aa_checks.ipynb)

- [ ] Users per arm for three tests (3 min)
- [ ] A chi-square sample ratio test for each (5 min)
- [ ] Find the platform and build that lose users (6 min)
- [ ] A/A: 500 reshuffles of the pre-period, the false-win rate (7 min)
- [ ] Name the faulty test and its cause in one line (4 min)
- [ ] ✱ Stretch: Run the A/A at the order level and explain the higher rate

### Session 3: Metrics for AI features

#### [day1#s3] Metrics for AI features

*Session 3*

- Choose a primary metric that the change can move and that matters to the decision
- Set latency, cost and harm guardrails with thresholds from baseline data
- Decide which event data a test may use under purpose limitation and data classification

Course map: Day 1 of 4, session 3 of 4

#### [day1#primary-vs-guardrail] Three roles a metric can play in a test

*Metric roles*

> **Recap.** The primary metric decides the test; a guardrail is a metric with a limit the change must not cross.

| Role | Question it answers | T-101 example |
| --- | --- | --- |
| **Primary** | Did the change do what it is for? | Orders per triggered customer, 28 days |
| **Guardrail** | Did it break something we will not trade? | Search latency, model cost, complaints |
| **Diagnostic** | Why did it move? | Clicks on the first result, searches per session |

> **A guardrail is not a second primary.** A guardrail that "improved" does not rescue a primary that did not move.

#### [day1#ai-adds-three] What does a model call add to every search?

*What an AI feature adds*

- **Latency.** Every search waits for the model. Measure the tail: the 95th percentile (p95), not the mean.
- **Cost.** A price per call, paid on every search, forever. Measure per 1,000 searches.
- **Harm.** Wrong or unavailable items ranked first, unsafe answers, unfair exposure. Measure complaints and flags.

The SDAIA Generative AI Guidelines ask that the risks of a generative feature be assessed and monitored; a harm guardrail is how a test does it.

#### [day1#ramp-baselines] Seven days on 5% of searches: what can they show?

*Before the test*

|  | Median latency | p95 latency | Cost per 1,000 searches (Saudi riyals, SAR) |
| --- | --- | --- | --- |
| Keyword ranking | 379 ms | 676 ms | SAR 0.2 |
| AI ranking | 543 ms | 1,095 ms | SAR 5.8 |

This small first rollout is a ramp: about 6,000 searches. Too few to see a 2% change in orders; plenty to see a 400 ms tail.

#### [day1#guardrail-spec] A guardrail is a metric, a direction and a number, written before the test

*Writing a guardrail*

```json
// file: T101_metric_spec.json
{"metric": "search latency p95 (ms), treatment minus control",
 "kind": "latency", "direction": "at most", "threshold": 300},
{"metric": "inference cost per 1,000 searches (SAR)",
 "kind": "cost", "direction": "at most", "threshold": 8.0},
{"metric": "complaints per 1,000 orders, upper 95% bound of the difference",
 "kind": "harm", "direction": "at most", "threshold": 1.0, "harm": true}
```

> **Recap.** Writing the analysis rules down before the test starts is pre-registration; a result cannot then choose its own rules.

> **Harm guardrails use the interval.** The upper bound must stay under the line: "no evidence of harm" is not enough.

#### [day1#purpose-limitation] A test may read only the data its purpose needs

*Which data a test may read*

- The **Personal Data Protection Law** lets a controller process personal data for the purposes it was collected for (purpose limitation), and asks that it be limited to the minimum necessary.
- The **Data Classification Policy** of the National Data Management Office (NDMO) has four levels: Top Secret, Secret, Restricted, Public. The level sets how data is protected, not whether this use is allowed.

| Field | Use in T-101? |
| --- | --- |
| complaint category | yes |
| complaint text | no: the category suffices |
| exact delivery coordinates | no: city suffices |
| allergy profile | no: health data |

#### [day1#check-metrics] The primary wins, a guardrail fails

*Checkpoint*

**Question:** The AI ranking lifts orders by 3.9% (interval well above zero). Its p95 latency is 420 ms worse; the pre-registered limit was 300 ms. What does the spec say?

- A. Not a launch as is: the latency guardrail fails, so the decision rule applies
- B. Launch: a 3.9% lift is worth more than 120 ms
- C. Raise the latency limit to 450 ms and launch
- D. Report latency as a side note to the primary result

#### [day1#lab-1-3] A metric spec for AI-ranked search

Lab 1.3 · 25 min

Define a primary metric and latency, cost and harm guardrails for the AI-ranked search test from its ramp data, and decide which fields the analysis may use.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D1_3_ai_search_metrics.ipynb)

- [ ] Baselines from the ramp: latency, cost, conversion, complaints (6 min)
- [ ] The primary metric and its unit (4 min)
- [ ] Three guardrails with thresholds and directions (6 min)
- [ ] The data inventory: which fields the test may use (6 min)
- [ ] Save the metric spec (3 min)
- [ ] ✱ Stretch: Add a guardrail that protects small restaurants and say how you would measure it

### Session 4: Sizing tests on heavy-tailed metrics

#### [day1#s4] Sizing tests on heavy-tailed metrics

*Session 4*

- Size a test for a relative lift from the metric's coefficient of variation
- Estimate power by simulation from historical data
- Explain why a size computed from a small sample of a heavy-tailed metric is unstable

Course map: Day 1 of 4, session 4 of 4

#### [day1#heavy-tail] Mean against median: 28 days of revenue per searching customer

*Revenue per customer*

- **511** mean SAR, 28 days, customers who search
- **295** median SAR
- **9.4%** of revenue from the top 1% of customers

Standard deviation 747 SAR, largest customer 31,104 SAR: catering and group orders, about one order in a hundred. A few values far from the rest make a heavy tail.

#### [day1#power-recap] The tail reaches the sample size through the standard deviation

*What the tail costs*

> **Recap.** For 80% power in a two-sided test at 5% (a gap either way counts), each arm needs 2 × 7.85 × SD² / delta² units to detect a difference delta.

- The size grows with the SD squared: double the SD, four times the customers.
- Revenue's few giant orders inflate its SD: 747 SAR on a mean of 511.
- Day 2 is about making the SD smaller.

#### [day1#cv-decides] For a relative lift, the coefficient of variation, SD over the mean, sets the size

*Relative lift*

```python
# file: formula, relative lift
n_per_arm = 2 * 7.85 * cv**2 / lift**2     # cv = sd / mean
```

| Metric, 28 days | Mean | SD | CV | Per arm, 2% lift |
| --- | --- | --- | --- | --- |
| Revenue per customer | 511 SAR | 747 SAR | 1.46 | 83,699 |
| Orders per customer | 6.43 | 6.61 | 1.03 | 41,480 |

> **The units drop out.** (1.46 / 1.03)² is about 2, so revenue needs about twice the customers of orders.

#### [day1#power-by-simulation] Simulate the test you will run on the data you have

*Power by simulation*

```python
# file: Lab 1.4 · sim_power
for _ in range(sims):
    c = rng.choice(values, n)                  # control arm from history
    t = rng.choice(values, n) * (1 + lift)     # treatment arm, lifted
    hits += ttest_ind(t, c, equal_var=False).pvalue < 0.05
power = hits / sims
```

- Keeps the real distribution, tail included.
- Works for any analysis the test will use, including those of Days 2 and 3.

#### [day1#formula-vs-sim] Simulated power and the formula, size by size

*Formula against simulation*

| Customers per arm | Simulated power | Formula |
| --- | --- | --- |
| 20,924 | 0.31 | 0.29 |
| 41,849 | 0.57 | 0.51 |
| 83,699 | 0.77 | 0.80 |
| 104,623 | 0.85 | 0.88 |

They agree because means of tens of thousands of values are close to a bell curve: the central limit theorem.

> **What the formula hides.** Its SD came from one sample. How much does that matter?

#### [day1#small-sample-sd] Sizing from 2,000 customers instead of 85,080

*A size from a small sample*

| Sized from | Customers per arm |
| --- | --- |
| The full history, 85,080 customers | 83,699 |
| 2,000 customers, median of 200 draws | 73,987 |
| 2,000 customers, 10th percentile | 62,859 |
| 2,000 customers, 90th percentile | 128,639 |

- Most small samples miss the few giant group orders.
- So their standard deviation, and the size, come out too small.
- One draw in four gives less than 80% of the full-history size.

> **So:** size a heavy-tailed metric on the longest history you have, and check it by simulation.

#### [day1#traffic] Days of traffic for a 2% lift, metric by metric

*Weeks of traffic*

| Item | Value |
| --- | --- |
| Revenue per customer | 83,699 per arm, about 55 days |
| Orders per customer | 41,480 per arm, about 27 days |

> **So T-101 runs 28 days on orders per triggered customer.** Revenue becomes a guardrail with a lower limit.

#### [day1#check-cv] Which primary metric is cheaper to test?

*Checkpoint*

**Question:** A test must detect a 3% lift. Basket value: mean 80 SAR, standard deviation 120 SAR. Orders per customer: mean 2.0, standard deviation 1.6. Which needs fewer customers per arm, and about how many fewer?

- A. Basket value: 3% of 80 SAR is a larger difference
- B. Orders, about 1.9 times fewer, since 1.5 / 0.8 is about 1.9
- C. Neither: the same 3% lift needs the same size on any metric
- D. Orders, about 3.5 times fewer, since (1.5 / 0.8)² is about 3.5

#### [day1#lab-1-4] Power by simulation for the search test

Lab 1.4 · 25 min

Size the search test from the coefficient of variation, check it by simulation on revenue per customer, and measure how far a small sample can mislead.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D1_4_power_heavy_tails.ipynb)

- [ ] Revenue per triggered customer: mean, spread, tail (4 min)
- [ ] The size from the coefficient of variation, for a 2% lift (5 min)
- [ ] Power by simulation at that size (7 min)
- [ ] A power curve, and the size a small sample would give (5 min)
- [ ] Weeks of traffic needed, and the same for orders per customer (4 min)
- [ ] ✱ Stretch: Size on all customers instead of the triggered ones, and compare

#### [day1#wrap-up] Three things to keep

*Day 1*

- **Trigger, in both arms.** Analyse who could be affected, with the same rule in control.
- **Check the split first.** A sample ratio mismatch voids the test; find the cause before any metric.
- **Write the limits first.** A primary, guardrails with numbers, and a size from simulation, all before the test.

#### [day1#next] Next: the same test, a narrower interval

*Day 2*

- Limiting the few giant orders, and what that changes in the estimate
- Pre-period data that removes most of the noise
- Intervals for metrics such as orders per session that respect the customer

## Day 2: Precision

The same test, a narrower interval: capping, pre-period data, ratio metrics and strata

#### [day2#title] Precision

*SDAIA Academy · Online Experiments and A/B Testing*

Day 2: The same test, a narrower interval: capping, pre-period data, ratio metrics and strata

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-302

#### [day2#agenda] Precision

*Today*

- **Session 1 · Variance and heavy tails**: Group orders make revenue noisy; capping cuts the variance and changes what is estimated
- **Session 2 · Regression adjustment**: Pre-period behaviour predicts test behaviour; removing what it predicts narrows the interval
- **Session 3 · Ratio metrics**: Orders per session is a ratio of two sums per customer; its interval must respect the randomisation unit
- **Session 4 · Stratification**: Cities differ; using that in design or analysis removes between-city noise, sometimes by little

#### [day2#review-day1] Which check comes first?

*Review of Day 1*

**Question:** The analyst receives the results of a 28-day test with a 4% lift on the primary metric, all guardrails green. Which check comes first, before reading any of it?

- A. Adjusting for pre-period behaviour, to narrow the interval
- B. A correction for testing many segments
- C. The sample ratio check on the assignment counts
- D. A power calculation for the observed effect

### Session 1: Variance and heavy tails

#### [day2#s1] Variance and heavy tails

*Session 1*

- Measure how a few large orders drive the variance of revenue per customer
- Cap a metric at a percentile of the pooled data
- Report the bias and the variance a cap trades

Course map: Day 2 of 4, session 1 of 4

#### [day2#variance-sources] How much of revenue's variance comes from the top 1% of customers?

*Where the variance lives*

- **753** SAR, standard deviation of revenue per triggered customer
- **536** SAR, the same without the top 1% of customers
- **49%** of the variance from that top 1%

85,080 triggered customers, 561,609 test-period orders. About one order in a hundred is a group order worth many baskets.

> **Recap.** An outlier is a value far from the rest. These outliers are real orders, not errors.

> **Why it matters.** The width of the interval grows with this variance. So a few large orders decide how precise the revenue test is.

#### [day2#capping-rule] Capping counts each order up to a limit, the cap, set from both arms pooled

*Limiting the giant orders*

```python
# file: Lab 2.1
cap = orders.value.quantile(0.99)   # pooled
v = orders.value.clip(upper=cap)
revenue = v.groupby(orders.customer_id).sum()
```

| Cap | SAR |
| --- | --- |
| 99.9th percentile | 1,402 |
| 99th percentile | 337 |
| 95th percentile | 184 |

An order above the cap counts as the cap. At the 99th percentile, a SAR 2,000 order counts as SAR 337. Capping is also called winsorising.

> **Never set the cap per arm.** A cap that depends on the treatment can create a difference on its own.

#### [day2#cap-changes-estimand] A capped metric estimates a different, smaller effect

*The price of a cap*

> **Recap.** The estimand is the quantity a test sets out to estimate.

- The ranking adds orders, some of them group orders.
- Capped, those orders count for less: the effect on the capped metric is smaller than on revenue.
- That gap is a **bias** if the decision is about revenue.

- **Only in synthetic data.** The generator knows every customer's orders under both arms, so the true effect of each cap is exact. No real test can measure this bias; a simulation can.

#### [day2#cap-tradeoff] Four caps: which gives the smallest total error?

*Noise against bias*

| Cap | Estimate | Standard error | True effect | Bias against uncapped | Root mean square error |
| --- | --- | --- | --- | --- | --- |
| none | 20.13 | 5.16 | 17.91 | 0 | 5.16 |
| 99.9th | 19.71 | 4.34 | 17.37 | -0.54 | 4.37 |
| 99th | 19.11 | 4.02 | 16.70 | -1.21 | 4.20 |
| 95th | 17.92 | 3.72 | 15.91 | -1.99 | 4.23 |

SAR per triggered customer over 28 days. Bias: each cap's true effect minus the uncapped one, 17.91.

> **In plain words.** Root mean square error joins both errors: the square root of bias² plus standard error².

Smallest at the 99th percentile: less noise is worth a small bias.

#### [day2#cap-interval-worked] How much narrower is the revenue interval with the 99th-percentile cap?

*The interval, worked*

1. Uncapped: 20.13 ± 1.96 × 5.16 = 20.13 ± 10.1, so SAR 10.0 to 30.2.
2. Capped at the 99th percentile: 19.11 ± 1.96 × 4.02 = 19.11 ± 7.9, so SAR 11.2 to 27.0.
3. The width falls from SAR 20.2 to SAR 15.8: 22% narrower.
4. Without a cap, this precision needs (5.16 / 4.02)² = 1.65 times the customers.
5. The price: the capped interval is about a smaller effect, 16.70 instead of 17.91.

> **In plain words.** The cap buys the precision of 65% more customers. It costs a small bias, which the report must name.

#### [day2#cap-reporting] Pre-register the cap, report the uncapped result beside it

*Writing it down*

1. The percentile and the data it comes from: pooled, before the test.
2. What the metric now means: revenue with each order counted up to SAR 337.
3. The uncapped estimate in the appendix, so nobody wonders what was hidden.

> **Capping is not deleting.** The large orders stay in the data; they just stop deciding the interval.

#### [day2#check-capping] Where does the cap come from?

*Checkpoint*

**Question:** The analyst wants to cap order value at the 99th percentile for T-101's revenue metric. Which data should set the cap?

- A. Order values from both arms pooled, or from history before the test
- B. Control's order values, to cap the control arm only
- C. Each arm's own 99th percentile
- D. Whichever cap gives the smallest p-value

#### [day2#lab-2-1] Capping order value

Lab 2.1 · 25 min

Measure how capping order value changes variance and bias, using the potential outcomes the generator knows.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D2_1_capping.ipynb)

- [ ] Where the variance of revenue comes from (5 min)
- [ ] Cap at the pooled 99th and 99.9th percentiles (5 min)
- [ ] Effect and standard error under each cap (6 min)
- [ ] Bias against the true uncapped effect (5 min)
- [ ] Choose a cap and write the reason (4 min)
- [ ] ✱ Stretch: Cap per customer instead of per order and compare

### Session 2: Regression adjustment

#### [day2#s2] Regression adjustment

*Session 2*

- Estimate the CUPED coefficient from pre-period data
- Compute adjusted and unadjusted intervals
- Report the variance reduction as an effective sample-size gain

Course map: Day 2 of 4, session 2 of 4

#### [day2#habits-persist] Do last month's orders predict this month's?

*The idea*

> **Recap.** A correlation, from -1 to 1, measures how closely two quantities move together along a straight line.

**0.85** correlation between orders in the 28 pre-period days and the 28 test days, triggered customers

- Most of the variance between customers is habit, and habit was there before the test.
- Remove what the pre-period predicts and the remaining noise is small.
- The pre-period cannot carry the effect: it ended before assignment.

#### [day2#cuped-formula] Subtract theta times the centred pre-period metric

*Using the pre-period*

```python
# file: Lab 2.2
theta = cov(y, x) / var(x)       # both arms pooled
y_cuped = y - theta * (x - x.mean())
diff_ci(y_cuped, t)
```

- Same expected difference: the term has mean zero in each arm.
- The variance is multiplied by 1 - rho², where rho is the correlation of pre-period and test orders: here 0.27.
- theta = 0.864 for orders in T-101.

> **In plain words.** Each result goes down by theta per past order above the average, and up per order below it. The method is called CUPED: controlled-experiment using pre-experiment data.

#### [day2#cuped-result] T-101's orders, with and without CUPED

*Adjusted against unadjusted*

| Orders per triggered customer | Difference | Standard error | 95% interval |
| --- | --- | --- | --- |
| Unadjusted | +0.253 | 0.046 | +0.163 to +0.343 |
| Adjusted (CUPED) | +0.226 | 0.024 | +0.179 to +0.273 |

- **73%** less variance
- **3.7×** the customers an unadjusted test would need for the same precision

> **Why the estimate moved.** By chance, the treatment arm ordered slightly more before the test. The adjustment removes that head start.

#### [day2#cuped-worked] CUPED by hand on T-101's orders

*CUPED, worked*

1. Before the test, treatment customers averaged 6.449 orders and control 6.418.
2. So the treatment arm started with a head start of 0.031 orders.
3. Theta, from both arms pooled, is 0.864: the head start explains 0.864 × 0.031 = 0.027.
4. Adjusted difference: 0.253 - 0.027 = 0.226 orders per triggered customer.
5. Standard error: 0.046 × √(1 - 0.726) = 0.046 × 0.52 = 0.024.
6. Interval: 0.226 ± 1.96 × 0.024, so 0.179 to 0.273.

> **Where 0.726 comes from.** The correlation of pre-period and test orders is 0.852, and 0.852² = 0.726. It is the share of variance removed.

#### [day2#cuped-regression] One fitted line gives the same number to four decimals

*Another route*

> **Recap.** A regression predicts an outcome from other variables, with one coefficient for each.

```python
# file: Lab 2.2, step 4
d = df.assign(xc=df.orders_pre - df.orders_pre.mean())
fit = smf.ols("orders ~ treat + xc", data=d).fit(cov_type="HC2")
fit.params["treat"], fit.bse["treat"]    # 0.2261, 0.0241
```

- Fitting the outcome on the arm and a measure taken before the test is regression adjustment; CUPED is its one-variable case.
- A covariate is such a variable that helps predict the outcome; the form extends to several: pre-period orders, revenue, city.
- Centre the covariate, so the treatment coefficient is the average effect, and use robust standard errors (HC2 is one kind), which allow unequal spreads.

#### [day2#effective-n] Report the gain as customers: it is what the business buys

*Reporting the saving*

Effective sample size: the customers an unadjusted test would need for the same precision.

| Item | Value |
| --- | --- |
| Orders, 28 pre-period days | 3.7× the customers |
| Revenue, 28 pre-period days | about 1.5× |

Gain = 1 / (1 - rho²). Orders: rho = 0.85. Revenue: rho = 0.59, so 1 / (1 - 0.34) ≈ 1.5.

> **For T-101**: a revenue test that needed 55 days on Day 1 needs far fewer with capping and adjustment together.

#### [day2#check-cuped] What can go into the adjustment?

*Checkpoint*

**Question:** The analyst wants a stronger adjustment for T-101 and considers adding one more covariate to the regression. Which one is safe?

- A. Number of searches during the test
- B. Revenue during the test
- C. Day of the last search in the test
- D. Revenue in the 28 pre-period days

#### [day2#lab-2-2] Regression adjustment with 28 pre-period days

Lab 2.2 · 25 min

Adjust for pre-period behaviour and report the reduction in interval width and the effective sample-size gain.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D2_2_cuped.ipynb)

- [ ] The unadjusted effect and interval (4 min)
- [ ] Theta from the pooled pre-period (5 min)
- [ ] The adjusted effect and interval (6 min)
- [ ] The same with a regression (5 min)
- [ ] Variance reduction and effective sample size (5 min)
- [ ] ✱ Stretch: Use 14 pre-period days, the default of one platform, and compare

### Session 3: Ratio metrics

#### [day2#s3] Ratio metrics

*Session 3*

- Explain why a session-level interval is too narrow when customers are randomised
- Compute a delta-method interval for a ratio metric
- Check it with a bootstrap over customers

Course map: Day 2 of 4, session 3 of 4

#### [day2#ratio-metrics] Orders per session: the numerator and the denominator both vary

*Orders per session*

> **Recap.** The unit of randomisation is what the coin assigns; the unit of analysis is what the analysis counts as one observation.

- Randomised: customers. Counted: sessions and orders.
- The metric: all orders over all sessions in the arm, a ratio metric.
- Not the mean of each customer's own rate, which weights a one-session customer like a fifty-session one.

**0.2036 vs 0.1964** orders per session, treatment and control: +3.7%

#### [day2#naive-too-narrow] How wide is the interval when every session counts as independent?

*The trap*

| Item | Value |
| --- | --- |
| Naive, sessions as trials | ± 0.0009 |
| Customers as the unit | ± 0.0024 |

The naive, binomial formula treats 2.8 million sessions as independent yes-or-no trials. But one customer's sessions are alike, so only the 85,080 customers are independent.

> **Why it matters.** An interval 2.6 times too narrow turns noise into wins. The A/A test of Day 1, with two identical arms, would show far more than 5% false wins.

#### [day2#naive-aa-worked] How often would an A/A test analysed by sessions look like a win?

*False wins, worked*

1. Lab 2.3's standard errors: naive 0.00048, by customer 0.00124. The ratio is 2.6.
2. With no effect, the naive z, the difference over its standard error, is always 2.6 times the honest z.
3. p falls below 0.05 when |z| passes 1.96; the naive |z| passes it when the honest |z| passes 1.96 / 2.6 = 0.75.
4. An honest |z| above 0.75 happens in 45% of A/A tests.
5. In variance, 2.6² ≈ 6.8: the 2.8 million sessions count like about 414,000 independent ones.

> **So.** Analysed by sessions, almost one A/A test in two would report a win.

#### [day2#delta-method] Compute the variance of a ratio from customer-level sums

*A ratio's variance*

```python
# file: Lab 2.3, step 3
o, s = arm.orders, arm.sessions          # one row per customer
r = o.mean() / s.mean()
c = np.cov(o, s)
var_r = (c[0,0] - 2*r*c[0,1] + r**2*c[1,1]) / (n * s.mean()**2)
```

- A first-order Taylor expansion of mean(O) / mean(S) around its expectation: a straight-line approximation.
- Every term is per customer, the unit that was randomised.

> **In plain words.** The delta method approximates the variance of a ratio from the spread of its two parts. Here the parts are each customer's orders and sessions.

#### [day2#bootstrap-check] Does resampling customers give the same interval?

*The check*

> **Recap.** A bootstrap resamples the data many times and reads an estimate's spread across the resamples.

| Method | Standard error | 95% interval of the difference |
| --- | --- | --- |
| Naive, sessions | 0.00048 | +0.0063 to +0.0081 |
| Delta method | 0.00124 | +0.0048 to +0.0096 |
| Bootstrap, 1,000 resamples of customers | 0.00120 | +0.0048 to +0.0095 |

Poisson bootstrap: each customer gets a weight from Poisson(1), all their sessions and orders with it. A weight of zero leaves a customer out; two counts them twice.

> **Why it matters.** Two different methods agree, within 4%, so the delta method's approximation holds here.

#### [day2#check-ratio] Which interval is right for clicks per view?

*Checkpoint*

**Question:** A test randomises customers and reports clicks per page view: 1.9 million views, 80,000 customers. Which standard error should the analysis use?

- A. The binomial standard error over 1.9 million views
- B. A delta-method standard error over the 80,000 customers
- C. The standard error of the mean of each customer's click rate
- D. A bootstrap that resamples page views

#### [day2#lab-2-3] Orders per session: delta method and bootstrap

Lab 2.3 · 25 min

Compute a delta-method interval for orders per session and check it by a bootstrap over customers.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D2_3_delta_method.ipynb)

- [ ] Orders per session in each arm (3 min)
- [ ] The naive interval, sessions as independent (5 min)
- [ ] The delta-method interval (7 min)
- [ ] A bootstrap over customers (6 min)
- [ ] Two agreeing intervals and why the naive one is narrow (4 min)
- [ ] ✱ Stretch: Compute the interval for the relative difference

### Session 4: Stratification

#### [day2#s4] Stratification

*Session 4*

- Distinguish stratified assignment from post-stratification
- Compute a post-stratified estimate and its standard error
- Judge when strata help and when pre-period data helps more

Course map: Day 2 of 4, session 4 of 4

#### [day2#two-ways-strata] Use the cities in the design, or in the analysis

*Cities as groups*

> **Recap.** A stratum is a group of similar units, here a city; stratified assignment randomises inside each one.

- **Stratified assignment.** Randomise 50/50 inside each city. The arms cannot differ in their city mix.
- **Post-stratification.** Randomise simply, then estimate city by city and weight by each city's share.

Both remove the noise that comes from differences between cities. Neither can remove more than the cities explain.

#### [day2#post-strat-formula] Estimate per city, weight by each city's share

*Post-stratification in code*

```python
# file: post_strat
g = d.groupby(["city", "treat"]).orders.agg(["mean", "var", "size"]).unstack("treat")
w = (g["size"][0] + g["size"][1]) / len(d)
est = (w * (g["mean"][1] - g["mean"][0])).sum()
se = sqrt((w**2 * (g["var"][1]/g["size"][1] + g["var"][0]/g["size"][0])).sum())
```

1. Mean, variance and count of orders for each city and arm.
2. Each city's weight: its share of all triggered customers.
3. The estimate: the city differences, weighted and added.
4. The standard error: each city's variance of the difference, times its share squared, added, then the square root.

#### [day2#cities-differ] Orders per triggered customer, city by city

*Six cities*

| Item | Value |
| --- | --- |
| City C1 | 7.36 |
| City C2 | 6.90 |
| City C3 | 6.39 |
| City C4 | 5.87 |
| City C5 | 5.63 |
| City C6 | 5.09 |

The spread inside each city (standard deviations of 5 to 7.4) dwarfs the spread between them: cities explain 1.2% of the variance.

> **In plain words.** A customer's city says little about how much they order. So city strata can remove little noise.

#### [day2#strata-result] Four estimators on the same test: the standard errors

*What strata buy*

| Estimator, orders per triggered customer | Estimate | Standard error |
| --- | --- | --- |
| Simple difference | +0.253 | 0.046 |
| Post-stratified by city | +0.258 | 0.046 |
| Post-stratified by pre-period deciles | +0.227 | 0.028 |
| CUPED, pre-period orders (Lab 2.2) | +0.226 | 0.024 |

Deciles: ten equal groups of customers, ranked by pre-period orders.

On a 3,000-customer pilot repeated 1,000 times, city post-stratification cut the variance by 1.3%.

> **In plain words.** Strata help only as much as they predict the outcome.

#### [day2#strata-worked] How much variance does each set of strata remove?

*The gain, worked*

1. Divide each standard error by the simple one, 0.04600, then square the ratio.
2. City strata: 0.04572 / 0.04600 = 0.994, and 0.994² = 0.988. They remove 1.2% of the variance.
3. Pre-period deciles: 0.02752 / 0.04600 = 0.598, and 0.598² = 0.36. They remove 64%.
4. In customers: 1 / 0.988 = 1.01 times for cities, 1 / 0.36 = 2.8 times for deciles.
5. CUPED on the same pre-period orders gave 3.7 times (Lab 2.2).

> **In plain words.** Ten coarse groups use most of what the pre-period knows. A straight line through it uses a little more.

#### [day2#check-strata] When does stratifying by city pay off?

*Checkpoint*

**Question:** The marketplace plans a 2,000-customer pilot in two cities whose customers order at very different rates. Which design reduces the variance of the estimate most?

- A. A simple 50/50 randomisation, analysed as a simple difference
- B. Strata for every district, analysed per district
- C. Randomisation within each city, analysed with the city strata
- D. A separate test in each city, reported side by side

#### [day2#lab-2-4] City strata in the search test

Lab 2.4 · 25 min

Estimate the search test with and without post-stratification by city, on the full test and on a small pilot.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D2_4_stratification.ipynb)

- [ ] Orders by city: how much the cities differ (4 min)
- [ ] The simple difference and its standard error (4 min)
- [ ] The post-stratified estimate and standard error (7 min)
- [ ] A 3,000-customer pilot, 1,000 times (6 min)
- [ ] When strata help: write two sentences (4 min)
- [ ] ✱ Stretch: Stratify on deciles of pre-period orders and compare with Lab 2.2

#### [day2#wrap-up] Three things to keep

*Day 2*

- **Cap, and say so.** A pooled cap trades a small, stated bias for less noise.
- **Use the pre-period.** Regression adjustment halved T-101's interval: 3.7 times the customers for free.
- **Respect the unit.** Compute every interval over the unit that was randomised.

#### [day2#next] Next: watching tests every day, and tests where customers share couriers

*Day 3*

- Why looking at a test every day invents wins, and two ways to look safely
- A dispatch test whose customer-randomised result is mostly stealing
- Switching whole cities between the arms hour by hour, and the power of that design

## Day 3: Monitoring and interference

Watch a test every day without inventing wins, and test a marketplace where customers share couriers

#### [day3#title] Monitoring and interference

*SDAIA Academy · Online Experiments and A/B Testing*

Day 3: Watch a test every day without inventing wins, and test a marketplace where customers share couriers

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-302

#### [day3#agenda] Monitoring and interference

*Today*

- **Session 1 · Group sequential designs**: Looking every day and stopping at the first p below 0.05 inflates false wins; spending alpha across looks does not
- **Session 2 · Always-valid tests**: A test that stays valid at every look, whenever you stop, at a price in power
- **Session 3 · Interference in marketplaces**: When treated and control customers share couriers, a customer-randomised test measures stealing, not the change
- **Session 4 · Switchback designs**: Randomise what shares the couriers, city by hour, and pay for it in power

#### [day3#review-day2] Which change narrows T-101's interval without changing the estimand?

*Review of Day 2*

**Question:** The analyst must narrow the interval of revenue per triggered customer in T-101 and keep estimating exactly the effect on revenue. Which method does that?

- A. Capping each order at the 99th percentile
- B. Regression adjustment on revenue in the 28 pre-period days
- C. Dropping the customers with the largest orders
- D. Switching to revenue per order

### Session 1: Group sequential designs

#### [day3#s1] Group sequential designs

*Session 1*

- Measure the false-positive rate of daily peeking by simulation
- Compute boundaries from an alpha-spending function
- Report the false-positive rate, power and expected stopping day of a group sequential test

Course map: Day 3 of 4, session 1 of 4

#### [day3#peeking-cost] Stop at the first p below 0.05: how many false wins?

*Looking every day*

> **Recap.** Peeking, also called optional stopping, is checking a running test and stopping as soon as p falls below 0.05.

**28.1%** of 4,000 simulated tests with no effect cross 1.96 on at least one of 28 daily looks

- Each look is another chance for noise to cross the line.
- The daily z values are correlated, so the rate is not 1 - 0.95²⁸, but it is still far above 5%.
- The fixed test, one look on day 28: 5.3%.

#### [day3#alpha-spending] Spend the 5% across the looks, on a schedule fixed in advance

*A plan for the looks*

```python
# file: Lan-DeMets, O'Brien-Fleming type
def obf(t, alpha=0.05):   # t: share of the plan
    z = norm.ppf(1 - alpha / 2)
    return 2 - 2 * norm.cdf(z / sqrt(t))
```

| Day | Alpha spent |
| --- | --- |
| 7 | 0.0001 |
| 14 | 0.0056 |
| 21 | 0.0236 |
| 28 | 0.0500 |

Almost nothing early, when the data is thin; nearly all at the end.

> **The names.** A group sequential test shares the 5% among planned looks: alpha spending. A spending function sets each share; O'Brien-Fleming is one type. Its input t, the information fraction, is the share of planned data seen: day 14 of 28 is 0.5.

#### [day3#boundaries-by-simulation] Compute each day's stopping threshold by simulation

*Each day's threshold*

1. Simulate 40,000 tests with no effect.
2. At day k, among tests not yet stopped, find the |z| that stops exactly the alpha spent at day k, as a share of all tests.
3. Stop those tests; move to day k + 1.

| Item | Value |
| --- | --- |
| Day 7 | 3.80 |
| Day 14 | 2.91 |
| Day 21 | 2.44 |
| Day 28 | 2.14 |

> **In plain words.** A boundary is the |z| a test must pass on that day to stop and declare a win. Day 28 needs 2.14, not 1.96, because earlier looks used some alpha.

#### [day3#spending-by-hand] How much of the 5% may the look on day 14 spend?

*One look, worked*

1. Day 14 of 28 gives t = 0.5. Divide 1.96 by √0.5: 2.77.
2. Both tails beyond 2.77 hold 0.0056. That is all the alpha spent by day 14.
3. Day 13 gives t = 0.46. The same steps give 0.0040 spent by day 13.
4. So the look on day 14 alone may spend 0.0056 - 0.0040 = 0.0016.
5. The simulation finds the |z| that stops 0.0016 of all tests on that day: 2.91.

> **In plain words.** Each look gets a small, fixed share of the 5%. A small share means a high boundary.

#### [day3#gst-result] Fixed, peeking and group sequential: false wins, power and stopping day

*Three designs, fresh simulations*

| Design | False-positive rate | Power, true lift 1.6% | Mean stopping day |
| --- | --- | --- | --- |
| Fixed, one look on day 28 | 0.053 | 0.777 | 28 |
| Daily peeking at 1.96 | 0.281 | not valid | not valid |
| Group sequential, O'Brien-Fleming | 0.052 | 0.759 | 21.1 |

The plan keeps false wins at 5%. Two points of power buy about a week.

#### [day3#gst-rules] A group sequential plan is a contract written before day 1

*What the pre-registration fixes*

- **The looks.** How many and when, or the information fractions.
- **The spending.** O'Brien-Fleming, Pocock or another function, with alpha.
- **The maximum.** The longest the test may run: 28 days for T-101.

> **Guardrails can stop a test too.** A harm guardrail is usually monitored with its own, looser boundary: stopping for harm should be easy.

#### [day3#check-gst] Day 5: the dashboard is green

*Checkpoint*

**Question:** A 28-day test with an O'Brien-Fleming plan shows z = 2.4 on day 5. The boundary on day 5 is infinite. The search product manager wants to launch. What is your answer?

- A. The result is significant at 5%, so launch
- B. We should not have looked at day 5 at all
- C. Keep running: the evidence has not crossed the planned boundary
- D. Switch to a Pocock plan, whose day-5 boundary is lower

#### [day3#lab-3-1] Group sequential boundaries

Lab 3.1 · 25 min

Add group sequential boundaries to the daily-peeking simulator and measure the false-positive rate and the stopping day.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D3_1_group_sequential.ipynb)

- [ ] Daily peeking with no effect: the false-win rate (4 min)
- [ ] The O'Brien-Fleming spending function (4 min)
- [ ] Boundaries by simulation, look by look (8 min)
- [ ] False-positive rate and power with the boundaries (5 min)
- [ ] Expected stopping day with a true effect (4 min)
- [ ] ✱ Stretch: Use weekly looks only and compare power and stopping day

### Session 2: Always-valid tests

#### [day3#s2] Always-valid tests

*Session 2*

- Compute a mixture sequential probability ratio statistic
- Measure its false-positive rate under daily monitoring
- Compare stopping times and power with the group sequential test

Course map: Day 3 of 4, session 2 of 4

#### [day3#always-valid-idea] An always-valid test lets you look and stop at any time

*The other family*

- No plan of looks, no maximum duration.
- Its statistic is a likelihood ratio, how likely the data are with an effect against without one, averaged over possible effects.
- Under no effect, its expected next value, given the looks so far, equals its current value, and it starts at 1: a martingale, so the chance it ever reaches 1 / alpha is at most alpha.

- **Names you will meet.** mixture sequential probability ratio test (mSPRT), confidence sequences, anytime-valid inference.

> **In plain words.** An always-valid p-value may be read at every look. Stopping when it falls below 0.05 keeps false wins at or below 5%.

#### [day3#msprt-formula] The mSPRT statistic needs the estimate, its variance and a width

*The mSPRT in code*

```python
# file: msprt
v = se**2
lam = sqrt(v / (v + tau**2)) * exp(tau**2 * est**2 / (2 * v * (v + tau**2)))
stop = lam >= 1 / alpha                     # 20 for alpha = 0.05
```

- **est** is the difference in mean orders, **se** its standard error, **lam** the mixture likelihood ratio.
- **tau**, the mixture width, says which effects the test is tuned to: here 0.08 orders, the effect we hope for.
- Platforms expose it as a tuning parameter; GrowthBook's default is 5,000 observations.

#### [day3#msprt-result] Group sequential against mSPRT, 28 daily looks

*Two families, one simulator*

| Design, daily looks | False-positive rate | Power | Mean stopping day |
| --- | --- | --- | --- |
| Group sequential (O'Brien-Fleming) | 0.052 | 0.759 | 21.1 |
| mSPRT, tau = 0.08 | 0.014 | 0.459 | 23.1 |
| mSPRT, tau = 0.04 | 0.004 | 0.333 | 25.5 |
| mSPRT, tau = 0.32 | 0.018 | 0.378 | 23.3 |

The always-valid test spends far less than its 5%: it is built to stay valid beyond day 28 too. That unused alpha is the power it gives up.

#### [day3#msprt-day28-worked] Day 28, the hoped-for effect: which test stops?

*Day 28, worked*

1. Day 28: 84,000 customers per arm, standard deviation 6.0, so se = 0.029.
2. Suppose the estimate is exactly the hoped-for effect, 0.08 orders: z = 2.73.
3. Group sequential: the day-28 boundary is 2.14. The test stops with a win.
4. mSPRT with tau = 0.08: its ratio Λ (lam in the code) = 0.34 × e3.29 = 9.2. Below 20, it keeps running.
5. Λ reaches 20 only from an estimate of 0.089, that is z = 3.04.

> **In plain words.** The always-valid test asks for stronger evidence on every day. That is the power it gives up.

#### [day3#choose-family] Choose by what you can promise in advance

*Choosing*

| If | Use |
| --- | --- |
| The maximum duration and the looks can be fixed | Group sequential: more power for that plan |
| People will look whenever they like, and stop whenever | Always valid: the guarantee survives any behaviour |
| One look at the end is enough | The fixed test: the most power of all |

> **For the capstone.** The sequential plan names its family and gives the reason in one line.

#### [day3#check-avi] Which design for a test nobody can stop people watching?

*Checkpoint*

**Question:** The team of the in-app chat assistant will check results on a public dashboard several times a day and may stop at any moment. The test has no fixed end date. Which design keeps the false-win rate at 5%?

- A. A fixed test at alpha = 0.01
- B. A group sequential test with daily looks
- C. A Bonferroni correction: 5% divided by the expected number of looks
- D. An always-valid test such as mSPRT

#### [day3#lab-3-2] An always-valid test on the same simulator

Lab 3.2 · 25 min

Run an always-valid sequential test on the same simulator and compare its error rate and stopping times with the group sequential design.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D3_2_always_valid.ipynb)

- [ ] The mSPRT statistic for a difference in means (7 min)
- [ ] False-positive rate under daily looks (5 min)
- [ ] Power and stopping day with a true effect (5 min)
- [ ] The mixture width: three values (4 min)
- [ ] One table: fixed, GST, always-valid (4 min)
- [ ] ✱ Stretch: Turn the statistic into an always-valid interval and plot it

### Session 3: Interference in marketplaces

#### [day3#s3] Interference in marketplaces

*Session 3*

- Explain how shared couriers break the no-interference assumption
- Measure the naive effect of a customer-randomised dispatch test
- Compare it with the global effect and report the bias

Course map: Day 3 of 4, session 3 of 4

#### [day3#shared-couriers] In a marketplace, treated and control orders wait for the same couriers

*Shared couriers*

> **Recap.** Interference: one unit's treatment changes another unit's outcome.

1. **Treated order** Goes to the next free courier first
2. **Same couriers** Busy with treated orders
3. **Control order** Waits longer than it would without the test

It appears whenever units share a limited resource: couriers, kitchen capacity, a budget, stock.

> **No interference is an assumption.** A randomised comparison is unbiased only if a unit's outcome depends on its own treatment alone: the stable unit treatment value assumption (SUTVA).

#### [day3#naive-dispatch] T-301: half the customers on a new dispatch rule

*The customer-randomised test*

- **-10.4 min** delivery time, treated minus control, mean of 30 simulated runs
- **+4.4 points** conversion, orders per session

Six cities, 14 operating hours a day, 14 days. Half the customers on the new dispatch rule.

#### [day3#global-vs-naive] Run for everyone, how many minutes does the rule save?

*All against none*

The global effect compares everyone on the rule with no one on it.

| Item | Value |
| --- | --- |
| Naive, customer-randomised | -10.4 min |
| Global, all against none | -1.8 min |
| Bias | -8.6 min |

Conversion: +4.4 points naive, +0.7 global. The naive test overstates the delivery gain 5.8 times.

> **In plain words.** Priority creates no couriers: it moves waiting from control orders to treated ones.

#### [day3#naive-decomposed] Where do the 10.4 minutes come from?

*The 10.4 minutes, worked*

1. No order on the rule: 33.65 minutes from order to door. Every order: 31.87.
2. The real gain, from batching, is 33.65 - 31.87 = 1.78 minutes.
3. In the 50/50 test, treated orders took 26.91 minutes: 4.96 faster than all on the rule.
4. Control orders took 37.30 minutes: 3.65 slower than none on the rule.
5. The naive difference adds all three: 1.78 + 4.96 + 3.65 = 10.39, about 10.4.

> **So.** The test counts the moved waiting twice: once as a gain for treated orders, once as a loss for control.

#### [day3#memo-part1] The memo states the claim, the real effect and why they differ

*The memo, first half*

- "The customer-randomised test showed treated orders arriving 10.4 minutes sooner. Run for everyone, the simulator gives a gain of only 1.8 minutes. The test overstated the gain by 8.6 minutes because treated and control customers share couriers: the rule moved waiting from control orders to treated ones."

From the solution of Lab 3.3, step 5, shortened. Lab 3.4 adds the design.

#### [day3#check-interference] Which marketplace test is most at risk of interference?

*Checkpoint*

**Question:** Four tests are planned, each randomised by customer. Which result is most likely biased by interference between customers?

- A. A new wording on the checkout button
- B. A delivery-fee discount that raises orders at peak hours
- C. A dark mode for the app
- D. AI-ranked search for one customer's results

#### [day3#lab-3-3] The bias of a customer-randomised dispatch test

Lab 3.3 · 25 min

Measure the bias of a customer-randomised dispatch test in the marketplace simulator against the effect of running the change everywhere.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D3_3_courier_interference.ipynb)

- [ ] Run the customer-randomised test (4 min)
- [ ] The naive effect on delivery time and conversion (5 min)
- [ ] The global effect: all treated against none (6 min)
- [ ] The bias, over 30 runs (6 min)
- [ ] Write the first half of the memo (4 min)
- [ ] ✱ Stretch: Treat 10% of customers instead of 50% and see the bias change

### Session 4: Switchback designs

#### [day3#s4] Switchback designs

*Session 4*

- Design a city-by-hour switchback
- Estimate its effect with city and hour adjustments
- Simulate its power and the bias from carryover

Course map: Day 3 of 4, session 4 of 4

#### [day3#randomise-the-cluster] Randomise what shares the couriers

*Choosing the unit*

> **Recap.** Cluster randomisation puts whole groups of units on one arm.

- **Whole cities.** Each city on one arm for the whole test: six units, hopeless power.
- **Switchback.** Each city switches between rules hour by hour, at random. One city in one hour is a block: 6 cities × 14 hours × 14 days = 1,176 blocks.

Inside a block every order has the same rule, so nobody jumps a queue of the other arm.

A switchback reuses each city many times. The price: one period can spill into the next, called carryover.

#### [day3#switchback-schedule] One random schedule: City C1, day 1

*One schedule*

1. **Hours 1 to 3** new rule
2. **Hours 4 to 6** old rule
3. **Hours 7 to 9** new rule
4. **Hour 10** old rule
5. **Hour 11** new rule
6. **Hours 12 to 14** old rule

Each operating hour of each city and day is assigned by a coin flip; runs of the same rule happen by chance. Each city has its own schedule.

#### [day3#switchback-estimate] Estimate over blocks, comparing within cities and within hours

*The analysis*

```python
# file: estimate
fit = smf.ols("delivery_min ~ treat + C(city) + C(hour)",
              data=blocks).fit(cov_type="HC1")
fit.params["treat"], fit.bse["treat"]      # one run: -1.19, se 0.30
```

- One row per city-hour block, not per order: the block was randomised.
- Each block counts once; weight by orders when the decision is about orders.

> **In plain words.** Fixed effects add one term per city and per hour of the day. They remove the gaps between cities and between hours.

#### [day3#switchback-power] How many days does the switchback need?

*Power of the design*

| Days | Mean estimate (min) | Spread | Power | False wins, no effect |
| --- | --- | --- | --- | --- |
| 3 | -1.42 | 0.51 | 0.80 | 0.050 |
| 7 | -1.53 | 0.41 | 0.95 | 0.050 |
| 14 | -1.51 | 0.30 | 1.00 | 0.035 |

Power is the share of runs that found the real gain. Spread is how much the estimate varies between runs.

#### [day3#switchback-one-run] One 14-day switchback, from estimate to interval

*One run, worked*

1. 1,176 city-hour blocks; a coin gave 579 of them the new rule.
2. The regression with city and hour effects gives -1.188 minutes, standard error 0.297.
3. z = -1.188 / 0.297 = -4.0, so p = 0.00006.
4. 95% interval: -1.188 ± 1.96 × 0.297 = -1.188 ± 0.582, so -1.77 to -0.61 minutes.
5. Check the error: 200 reruns of 14 days spread by 0.30 too.

> **So.** With blocks as the unit, the standard error matches the real spread. The interval covers the design's mean, -1.51.

#### [day3#carryover] How much does carryover move the estimate here?

*Spill between hours*

- Unfinished deliveries spill into the next hour, whichever rule it has.
- Measured: switchback with carryover -1.51 minutes, without -1.49.
- In a real city the spill can be larger: test two-hour blocks, or drop the first hour after each switch.

> **An honest finding.** The design choice here is the weighting, not the block length. Your marketplace may differ: simulate yours.

#### [day3#check-switchback] Which unit must a switchback's standard error count?

*Checkpoint*

**Question:** The courier team's switchback randomised 1,176 city-hour blocks; they contain about 83,000 orders. The analyst computes the standard error from the 83,000 orders as independent rows. What is wrong?

- A. The block was randomised, so the standard error must be computed over blocks
- B. The estimate is biased by interference
- C. Nothing: more rows give a more precise estimate
- D. The first hour after each switch must always be dropped

#### [day3#lab-3-4] A city-by-hour switchback and its power

Lab 3.4 · 25 min

Design a city-by-hour switchback for the dispatch change and simulate its power.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D3_4_switchback_power.ipynb)

- [ ] One switchback run: blocks and arms (4 min)
- [ ] The estimate with city and hour adjustment (6 min)
- [ ] Power over 200 runs, with and without an effect (7 min)
- [ ] Carryover: the bias of one-hour blocks (4 min)
- [ ] Finish the memo: bias and power (4 min)
- [ ] ✱ Stretch: Use two-hour blocks and drop the first hour after a switch

#### [day3#wrap-up] Three things to keep

*Day 3*

- **Plan the looks.** Daily peeking gave 28% false wins; a spending plan gave 5% and stopped a week early.
- **Or pay for freedom.** Always-valid tests survive any looking, at a large cost in power over a fixed horizon.
- **Randomise what is shared.** Shared couriers made a 1.8-minute gain look like 10.4.

#### [day3#next] Next: deciding, and defending the decision

*Day 4*

- The chat-assistant test and its harm guardrail
- Many metrics, twenty segments and the false wins hiding in them
- A one-page recommendation and the review board

## Day 4: Decide and review

From numbers to a decision: AI-feature tests, many segments, the recommendation and the review board

#### [day4#title] Decide and review

*SDAIA Academy · Online Experiments and A/B Testing*

Day 4: From numbers to a decision: AI-feature tests, many segments, the recommendation and the review board

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-302

#### [day4#agenda] Decide and review

*Today*

- **Session 1 · Testing AI features**: An AI feature adds latency, cost and new harms; the review board stops a test whose harm guardrail worsens
- **Session 2 · Many metrics and segments**: Many metrics or twenty segments at 5% each will show false wins; control the family or the false discovery rate
- **Session 3 · Writing the recommendation**: One page: the decision, the effect with its interval, the guardrails, the risks, the rule that decided
- **Session 4 · The review board**: A board reads write-ups for faults before it reads their results, and decides launch, iterate or stop

#### [day4#review-day3] Which design measures the courier-priority rule as it would run for everyone?

*Review of Day 3*

**Question:** The head of courier operations wants the effect of giving priority to orders under a new dispatch rule, as it would be if every order in a city used it. Customer randomisation showed a 10.4-minute gain. Which design answers that question?

- A. Customer randomisation with twice the traffic
- B. Order randomisation within each customer
- C. A city-by-hour switchback, analysed over blocks
- D. Customer randomisation with a Bonferroni correction

### Session 1: Testing AI features

#### [day4#s1] Testing AI features

*Session 1*

- Analyse an AI-feature test with latency, cost and harm guardrails
- Detect novelty decay in a weekly effect
- Apply a decision rule in which harm overrides the primary metric
- Choose between a proxy metric and a long-term holdout to judge a lasting effect

Course map: Day 4 of 4, session 1 of 4

#### [day4#ai-features-differ] What does an AI feature need that a button never did?

*What changes when the treatment is a model*

- **Latency.** A model answers in seconds, not milliseconds; the tail is where customers leave.
- **Cost.** Every call is paid for; cost per conversation is a metric with a limit.
- **Harm.** A fluent answer can be wrong: an ingredient that is not there, an allergen missed.

> **National reference.** The SDAIA Generative AI Guidelines list misinformation among the risks and ask for monitoring and human supervision of a deployed system.

#### [day4#chat-assistant-test] T-401: an in-app chat assistant replaces the help menu for half the customers

*The chat-assistant test*

- 59,797 customers with the chat assistant, 60,203 with the old help menu, four weeks.
- Primary: orders per customer over the four weeks.
- Guardrails: p95 response time at most 5 s, cost per conversation at most 0.12 SAR, complaints at most +1.0 per 1,000 orders.
- **Harm guardrail:** wrong ingredient or allergen complaints at most +0.3 per 1,000 orders, judged on the upper bound.

- **The written rule.** Stop if the harm guardrail fails. Otherwise launch if the primary interval is above zero and every guardrail holds; iterate if a non-harm guardrail fails.

#### [day4#chat-assistant-results] T-401 against its plan, metric by metric

*Four weeks of results*

| Metric | Old help menu | Chat assistant | Against the plan |
| --- | --- | --- | --- |
| Orders per customer, 4 weeks | 5.08 | 5.19 (+2.1%) | difference +0.105, interval 0.034 to 0.176: above zero |
| p95 response time | 0.98 s | 3.94 s | holds (limit 5 s) |
| Cost per conversation | 0.00 SAR | 0.07 SAR | holds (limit 0.12) |
| Complaints per 1,000 orders | 5.58 | 6.03 | upper bound +0.83: holds |
| Wrong ingredient or allergen, per 1,000 | 1.34 | 2.15 | upper bound +1.02: **fails** (limit +0.3) |

#### [day4#novelty] The chat assistant's lift in orders, week by week

*Week by week*

| Item | Value |
| --- | --- |
| Week 1 | +5.8% |
| Week 2 | +2.5% |
| Week 3 | +0.5% |
| Week 4 | -0.5% |

> **This is novelty.** Reporting the four-week average, +2.1%, as the long-run effect is the error: weeks 3 and 4 have intervals that include zero.

#### [day4#holdout-idea] Measure what the launches still deliver months later

*After the launch*

- At the start of a quarter, 10% of customers stay on the current app for six months: a holdout.
- Every feature that wins its 14-day test ships to the other 90%.
- Each month: orders per customer, launched group against holdout, adjusted with the 28 days before the quarter (Lab 2.2).

- **What it answers.** The combined, settled effect of everything launched: after novelty fades, with the features competing for the same orders.

> **The marketplace's rules.** Share, length and metric fixed before the quarter. Nobody moves in or out. Harm fixes, such as an allergen checker, reach the holdout too.

#### [day4#holdout-read] Four test wins, then six months of the holdout

*One quarter, read from the holdout*

| Feature, 14-day test | Lift |
| --- | --- |
| Spice-level labels | +2.0% |
| Delivery-time estimates | +1.1% |
| Saved baskets | +1.0% |
| Cuisine filters | +0.9% |
| Sum of the wins | +5.0% |

| Month | Launched over holdout | 95% interval |
| --- | --- | --- |
| 1 | +1.9% | 1.0 to 2.8 |
| 2 | +1.8% | 0.9 to 2.7 |
| 3 | +2.2% | 1.3 to 3.1 |
| 4 | +1.9% | 1.0 to 2.8 |
| 5 | +1.6% | 0.7 to 2.5 |
| 6 | +1.5% | 0.6 to 2.4 |

> **Decision.** Report +1.5% (0.6% to 2.4%) as what the quarter delivers, and plan on it, not on +5.0%. Each test answered its own 14-day question; none was wrong.

#### [day4#proxy-or-holdout] Two ways to judge a feature beyond its own test

*Early or late*

|  | Proxy metric | Long-term holdout |
| --- | --- | --- |
| **What it is** | A short-term metric chosen because it predicts the goal | Customers kept off every launch for months |
| **When it answers** | Inside the test, in weeks | Months later, for all launches together |
| **How it fails** | The feature moves the proxy, not the goal | A wide interval; the held-out customers miss improvements |

> **Use both.** Trust a proxy only where past tests show it moved with the goal. The holdout is how you check.

#### [day4#harm-overrides] T-401's lift is real: what does the written rule say?

*The written rule*

1. **1 · Harm guardrail** Fails: +0.81 per 1,000, upper bound +1.02
2. **2 · The rule** Stop, before reading the primary
3. **3 · What next** Fix the cause: capstone change C2 adds an allergen checker

> **Takeaway.** A harm guardrail is judged on its upper bound: the test must show the harm is below the limit, not merely fail to show it is above.

#### [day4#check-harm] The harm estimate is small. Is that enough?

*Checkpoint*

**Question:** A new AI menu search raises allergen complaints by +0.10 per 1,000 orders, 95% interval -0.20 to +0.40. The pre-registered limit is +0.30 on the upper bound. What does the rule say?

- A. It holds: the difference is not significantly above zero
- B. It fails: the upper bound, +0.40, is above the limit
- C. It holds: the estimate, +0.10, is below the limit
- D. It cannot be judged without a longer test

#### [day4#lab-4-1] The chat-assistant test

Lab 4.1 · 25 min

Analyse a chat-assistant test with latency, cost and complaint guardrails, check the lift week by week and apply the harm rule.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D4_1_chat_assistant_test.ipynb)

- [ ] The primary metric with its interval (5 min)
- [ ] Latency and cost guardrails (5 min)
- [ ] Complaints and wrong-information complaints (6 min)
- [ ] The lift by week: novelty (5 min)
- [ ] The decision and its reason (4 min)
- [ ] ✱ Stretch: Find the city where the harm is largest and say what you would ask the chat assistant's team

### Session 2: Many metrics and segments

#### [day4#s2] Many metrics and segments

*Session 2*

- Compute how many false wins many uncorrected metrics or segments produce
- Apply Holm and Benjamini-Hochberg corrections
- Report the metrics and segments that survive and what that means for the decision

Course map: Day 4 of 4, session 2 of 4

#### [day4#many-metrics] Twelve diagnostic metrics and no real change: how likely is a false win?

*Many metrics*

> **Recap.** Running many tests on the same data is multiple comparisons: each extra test adds a chance of a false win.

**46%** chance that at least one of 12 independent diagnostic metrics shows p below 0.05 when nothing changed: 1 - 0.95¹²

> **What goes wrong.** "The primary did not move, but four other metrics did." Those four are where false wins hide.

#### [day4#twenty-segments] T-205, cut by twenty cuisine segments

*Twenty cuts*

- T-205 added photos to menus. Overall: a small lift.
- After the test, the team cut the result by the cuisine of each customer's favourite restaurant: 20 post-hoc subgroups.
- Below 0.05: Mandi (p = 0.00001), Coffee (0.001), Indian (0.040, a drop), Desserts (0.049).

**64%** of 20-test analyses with no effect anywhere show at least one p below 0.05; 1.0 false win on average

#### [day4#fwer-vs-fdr] Which correction for each part of an experiment's scorecard?

*Two error rates*

> **Recap.** Holm holds the family-wise error rate, the chance of any false win, at 5%. Benjamini-Hochberg holds the false discovery rate, the expected share of false wins among those reported.

| On the scorecard | Correction |
| --- | --- |
| One primary metric, named in advance | None |
| Guardrails, read against their written limits | None, or Holm if any breach stops the test |
| Diagnostics reported as findings; segments | Holm for claims, Benjamini-Hochberg for leads |

#### [day4#what-survives] The four segments under three corrections

*What survives*

| Segment | Difference | p | Bonferroni | Holm | Benjamini-Hochberg |
| --- | --- | --- | --- | --- | --- |
| Mandi | +0.449 | 0.00001 | kept | kept | kept |
| Coffee | +0.317 | 0.0010 | kept | kept | kept |
| Indian | -0.145 | 0.040 | dropped | dropped | dropped |
| Desserts | +0.137 | 0.049 | dropped | dropped | dropped |

> **What a survivor earns.** A new test, pre-registered on that segment. Not a launch.

#### [day4#segment-alarms] Twenty segments watched for harm: how often does a false alarm sound?

*Harm alarms, worked*

1. The team adds an alarm: any segment that drops with p below 0.05.
2. With no effect anywhere, Lab 4.2's simulation finds 1.0 false win per twenty tests.
3. Half of those point down: 0.5 false drop alarms per test, one every two tests on average.
4. T-205 raised one: Indian, -0.145 orders, p = 0.040. It survives no correction.
5. Kabsa fell more, -0.189, with p = 0.062: no alarm. Here both drops are noise.

> **Write the alarm before the test.** One harm guardrail on all customers stops the test. A segment drop is a lead to check, not a stop.

#### [day4#check-segments] Two diagnostics below 0.05

*Checkpoint*

**Question:** The primary metric did not move (p = 0.31); the guardrails held. Two of twelve diagnostics show p = 0.02 and 0.04, and the product manager wants them reported as wins. What should the analyst say?

- A. Report both as wins: each is below 0.05
- B. Make the stronger one the new primary metric
- C. Report both as wins, since the guardrails held
- D. Neither survives a correction for twelve diagnostics

#### [day4#lab-4-2] Twenty segment results, corrected

Lab 4.2 · 25 min

Correct 20 segment results for false discoveries and report what survives.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D4_2_segment_fdr.ipynb)

- [ ] Twenty z-tests from the segment table (5 min)
- [ ] How many false wins by chance: simulate (5 min)
- [ ] Bonferroni and Holm (5 min)
- [ ] Benjamini-Hochberg (5 min)
- [ ] What survives, in two sentences (5 min)
- [ ] ✱ Stretch: Shrink the segment effects toward the overall effect and compare

### Session 3: Writing the recommendation

#### [day4#s3] Writing the recommendation

*Session 3*

- Compute every number the pre-registration asks for
- Apply the written decision rule without exception
- Write a one-page recommendation a decision maker can act on

Course map: Day 4 of 4, session 3 of 4

#### [day4#one-page] One page, in the order the reader decides

*The recommendation*

1. **1 · Decision** Launch, iterate or stop, and why, in two sentences
2. **2 · Effect** With its interval, in units a manager uses
3. **3 · Guardrails** Each against its pre-registered limit
4. **4 · Risks, next step** What would change the decision; who does what

> **Takeaway.** The rule that decided is the pre-registered one, applied literally.

#### [day4#t101-numbers] T-101: the effect, then each guardrail

*T-101's numbers*

**+3.5%** orders per triggered customer, +0.226 (95% interval 0.179 to 0.273), adjusted with 28 pre-period days

| Guardrail | Value | Limit |
| --- | --- | --- |
| Search p95 latency, difference | +405 ms | at most 300: **fails** |
| Inference cost per 1,000 searches | 5.80 SAR | at most 8.0: holds |
| Complaints per 1,000, upper bound | +0.36 | at most 1.0: holds |
| Revenue, lower bound, relative | +1.6% | at least -1%: holds |

#### [day4#t101-in-orders] +0.226 orders per customer: how many orders is that?

*In orders, worked*

1. 85,080 of the 200,000 assigned customers searched: they are the triggered customers.
2. Each of them placed 0.226 more orders over 28 days, interval 0.179 to 0.273.
3. For all of them: 0.226 × 85,080 = 19,228, about 19,000 orders.
4. The interval in orders: 0.179 × 85,080 to 0.273 × 85,080, about 15,000 to 23,000.
5. As a share: 0.226 over the control mean of 6.47 orders is +3.5%.

> **For the page.** A manager plans in orders and in percent. Give both, each with its interval.

#### [day4#t101-decision] What does the written rule say for T-101?

*The decision*

```python
# file: decide()
if primary["lo"] <= 0 or harm_failed:
    return "stop"
return "launch" if all_hold else "iterate"
```

- The primary interval is far above zero: not a stop.
- Latency is not the harm guardrail: not a stop.
- One guardrail failed: not a launch.
- Next step: cut p95 latency by at least 105 ms, then a 14-day confirmation.

> **What goes wrong.** "The lift is so large that 405 ms is fine." That argument belonged in the pre-registration; after the test it is a moved goalpost.

#### [day4#t101-page-opening] The page's first three sentences carry the decision, the reason and the rule

*The opening, worked*

- "**Decision: iterate.** The AI ranking raises orders among customers who search, but it slows the search screen beyond the limit we set before the test: p95 latency is 405 ms worse against a limit of 300 ms. The pre-registered rule says iterate: fix the latency, then confirm with a short test."

1. Sentence 1 is the decision, in one word the board can act on.
2. Sentence 2 gives the reason, with the number and the limit side by side.
3. Sentence 3 names the rule that decided, and the next step.

#### [day4#check-page] What goes first on the page?

*Checkpoint*

**Question:** The review board reads one page per test. The analyst's draft for T-101 opens with the method, then the data, then the effect, and ends with the decision. What should change?

- A. Put the decision and its reason first; the evidence follows
- B. Put the guardrail table first, because it decided
- C. Drop the interval and keep the point estimate
- D. Add a methods appendix to the page

#### [day4#lab-4-3] A one-page recommendation for T-101

Lab 4.3 · 25 min

Draft a one-page launch recommendation for the AI-ranked search test with effect, interval and guardrails, from its pre-registration.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D4_3_launch_recommendation.ipynb)

- [ ] Read the pre-registration (3 min)
- [ ] The primary effect, adjusted, with its interval (6 min)
- [ ] The four guardrails against their thresholds (6 min)
- [ ] Apply the decision rule (4 min)
- [ ] Write and save the one page (6 min)
- [ ] ✱ Stretch: Add the effect in City C1 only and say why it does not change the decision

### Session 4: The review board

#### [day4#s4] The review board

*Session 4*

- Check a write-up for sample ratio mismatch, peeking and novelty
- Decide launch, iterate or stop with a stated reason
- Choose and scope the capstone change

Course map: Day 4 of 4, session 4 of 4

#### [day4#board-checklist] Read for faults before you read the result

*The review board*

1. Did the split work? Sample ratio (Lab 1.2).
2. Is the analysis the pre-registered one, at the planned time? (Labs 1.4, 3.1)
3. Is the effect settled, or fading? (Lab 4.1; after launch, the holdout)
4. Did every guardrail hold, the harm guardrail above all? (Labs 1.3, 4.1)
5. Was a segment or a metric picked after the fact? (Lab 4.2)

> **Why this order.** A fault early in the list makes every later number suspect.

#### [day4#w1-w2] W1 and W2: where does each fail?

*The first two write-ups*

- **W1 · One-tap reorder banner.** +2.1%, interval 0.9% to 3.3%. Users 50,912 against 49,088. Chi-square p = 8 × 10⁻⁹. **Iterate:** find the cause, rerun.
- **W2 · Dish of the day carousel.** Stopped on day 9 at z = 2.19. The planned boundary there was 3.47. The planned day-28 analysis: z = 0.27. **Stop:** no effect.

#### [day4#w1-by-hand] W1's sample ratio check, by hand

*W1, worked*

1. W1 planned a 50/50 split of 100,000 users: 50,000 expected in each arm.
2. It observed 50,912 and 49,088. Each arm is 912 away from its expected count.
3. Chi-square: 912² / 50,000 + 912² / 50,000 = 16.6 + 16.6 = 33.3.
4. For a chi-square test on two counts, 33.3 gives p = 8 × 10⁻⁹.
5. A gap of under 1% of users is still far beyond chance at this size.

> **So.** W1's clean interval cannot repair a broken split. Iterate: find the cause, then run again.

#### [day4#w5-harm-interval] W5: courier earnings against the harm limit

*W5, worked*

1. The harm guardrail: courier earnings per online hour may fall by at most 2%.
2. W5 reports -4.2%, with a 95% interval from -5.9% to -2.5%.
3. Judge harm on its worse end, as in T-401: -5.9% is beyond -2%.
4. Even the better end, -2.5%, is beyond the limit. The harm is shown, not only possible.
5. The 6% cost saving never enters: a failed harm guardrail stops the test first.

> **The board's answer.** Stop. A new batching design must protect earnings before it is tested again.

#### [day4#choose-capstone] Choose the capstone change, knowing what 28 days can detect

*Your capstone*

| Change | Customers | Detectable lift, raw | With pre-period |
| --- | --- | --- | --- |
| C1 · AI-written dish descriptions | 160,000 | 1.7% | 0.85% |
| C2 · The chat assistant with an allergen checker | 120,000 | 2.0% | 0.98% |
| C3 · AI-ranked restaurant list | 200,000 | 1.5% | 0.76% |

5% two-sided, 80% power, orders per customer over 28 days; the pre-period correlation is about 0.87.

#### [day4#check-board] A write-up with a fading lift

*Checkpoint*

**Question:** A write-up reports +3.0% over four weeks, interval 1.6% to 4.4%, and recommends launch. Its weekly lifts are 7.1%, 2.8%, 0.9% and 0.2%, each with a standard error of 0.8 points. What does the board decide?

- A. Launch: the four-week interval is above zero
- B. Stop: the result is novelty, so there is no effect
- C. Iterate: run longer, because the settled effect is not shown to be above zero
- D. Apply Benjamini-Hochberg to the four weeks

#### [day4#lab-4-4] Two write-ups, and the capstone change

Lab 4.4 · 25 min

Decide two seeded write-ups, score the review log against the reference decisions, and choose the capstone change.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-302/blob/main/labs/D4_4_review_board.ipynb)

- [ ] The review checklist (3 min)
- [ ] W1: check, decide, log (6 min)
- [ ] W2: check, decide, log (6 min)
- [ ] Score the log (3 min)
- [ ] Choose the capstone change and its primary metric (7 min)
- [ ] ✱ Stretch: Decide W3, W4 and W5

#### [day4#wrap-up] Three things to keep

*Day 4*

- **Harm decides first.** The chat assistant's lift was real; the wrong-information guardrail stopped it.
- **Correct the cuts.** Of four "significant" segments, two survived.
- **Faults before results.** Sample ratio, timing, novelty, guardrails: then the effect.

#### [day4#next] Next: the capstone review board

*Capstone*

- Design and analyse your chosen change with `U.capstone_data()`
- Seven minutes to present, three for the board's questions
- The brief and the rubric are in `labs/capstone/README.md`

## Capstone: The capstone review board

Each participant defends a design and analysis pack in ten minutes: seven to present, three for the board

#### [capstone#title] The capstone review board

*SDAIA Academy · Online Experiments and A/B Testing*

Capstone: Each participant defends a design and analysis pack in ten minutes: seven to present, three for the board

Data Science Track · 4 teaching days + capstone day · 7 min talk and demo · 3 min Q&A · DS-302

#### [capstone#agenda] How the review board runs

*Capstone*

- **The brief and final prep**: the rubric, the board's questions, a last rerun of each analysis
- **Defences**: seven minutes to present, three for the board, one participant at a time
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#the-brief] One AI-feature change, designed, analysed and decided

*The brief*

| Change | Goal | Harm to guard against |
| --- | --- | --- |
| C1 · AI-written dish descriptions | more orders from menus without a description | an ingredient the dish does not have |
| C2 · The chat assistant with an allergen checker | keep the chat assistant's lift without T-401's harm | a wrong ingredient or allergen answer |
| C3 · AI-ranked restaurant list | more first orders in a session | small restaurants pushed off the first screen |

The pack: pre-registration, sequential plan, trust checks, variance-reduced analysis, guardrails, one-page recommendation. Data from `marketplace.capstone_data()`; brief in `labs/capstone/README.md`.

#### [capstone#rubric] The rubric

*How packs are scored*

| Item | Value |
| --- | --- |
| Design and power | 25% |
| Analysis | 25% |
| Monitoring and guardrails | 20% |
| Recommendation | 20% |
| Reproducibility | 10% |

> **Every number reruns.** A number the board cannot regenerate from the repository scores as a claim, not a result.

#### [capstone#format] Ten minutes: seven to present, three for the board

*Format*

- **1 · The change and its risk.** Who it is for, what could go wrong, the harm guardrail. One slide.
- **2 · The design.** Unit, metrics, limits, power, the sequential plan, the rule.
- **3 · The result and the decision.** The effect with its interval, the guardrails, launch, iterate or stop.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#board-questions] One live change, then two questions

*What the board asks*

- **The live change.** The assessor changes the traffic (for example, halves it) or the pre-period (for example, 14 days in place of 28). The participant reruns the power calculation and says what can still be detected and what they would change.

- "Your harm rate is lower in treatment. Is that evidence the harm is gone?"
- "Why this spending function, not a fixed horizon?"
- "Your raw interval includes zero and the adjusted one does not. Which do you report?"
- "What would make you stop this test on day 10?"

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | Change |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Rerun your analysis from a clean clone, rehearse once, open your repository on this screen.

#### [capstone#now-presenting] Present

*Now defending*

##### The board

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several packs got right.
- **Common gaps.** What most packs would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Follow-up task:** review one experiment from your workplace, or a public write-up, against the board's checklist of Lab 4.4.
- **Your pack stays yours:** keep it rerunnable and add the next design you named today.
- **When you cannot randomise:** DS-303 Causal Inference from Observational Data.
- **Deciding with heterogeneous effects:** DS-402 Causal Machine Learning and Policy Evaluation.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Online Experiments and A/B Testing
