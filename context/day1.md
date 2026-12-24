---
course: "Online Experiments and A/B Testing"
code: "DS-302"
version: "2027.6.1"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-302/slides/day1.html"
---

# Online Experiments and A/B Testing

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
