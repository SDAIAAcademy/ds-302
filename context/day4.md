---
course: "Online Experiments and A/B Testing"
code: "DS-302"
version: "2027.4.1"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-302/slides/day4.html"
---

# Online Experiments and A/B Testing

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

#### [day4#ai-features-differ] An AI feature brings three guardrails a button never needed

*What changes when the treatment is a model*

- **Latency.** A model answers in seconds, not milliseconds; the tail is where customers leave.
- **Cost.** Every call is paid for; cost per conversation is a metric with a limit.
- **Harm.** A fluent answer can be wrong: an ingredient that is not there, an allergen missed.

> **National reference.** The SDAIA Generative AI Guidelines list misinformation among the risks and ask for monitoring and human supervision of a deployed system.

#### [day4#chat-assistant-test] T-401: an in-app chat assistant replaces the help menu for half the customers

*Lab 4.1 · the case*

- 60,203 customers with the chat assistant, 59,797 with the old help menu, four weeks.
- Primary: orders per customer over the four weeks.
- Guardrails: p95 response time at most 5 s, cost per conversation at most 0.12 SAR, complaints at most +1.0 per 1,000 orders.
- **Harm guardrail:** wrong ingredient or allergen complaints at most +0.3 per 1,000 orders, judged on the upper bound.

- **The written rule.** Stop if the harm guardrail fails. Otherwise launch if the primary interval is above zero and every guardrail holds; iterate if a non-harm guardrail fails.

#### [day4#chat-assistant-results] Customers order more, and wrong answers about food rise

*Lab 4.1, steps 1 to 3*

| Metric | Old help menu | Chat assistant | Against the plan |
| --- | --- | --- | --- |
| Orders per customer, 4 weeks | 5.08 | 5.19 (+2.1%) | difference +0.105, interval 0.034 to 0.176: above zero |
| p95 response time | 0.98 s | 3.94 s | holds (limit 5 s) |
| Cost per conversation | 0.00 SAR | 0.07 SAR | holds (limit 0.12) |
| Complaints per 1,000 orders | 5.58 | 6.03 | upper bound +0.83: holds |
| Wrong ingredient or allergen, per 1,000 | 1.34 | 2.15 | upper bound +1.02: **fails** (limit +0.3) |

#### [day4#novelty] The lift fades week by week: novelty, not a settled effect

*Lab 4.1, step 4*

| Item | Value |
| --- | --- |
| Week 1 | +5.8% |
| Week 2 | +2.5% |
| Week 3 | +0.5% |
| Week 4 | -0.5% |

> **What goes wrong.** Reporting the four-week average, +2.1%, as the long-run effect. Weeks 3 and 4 have intervals that include zero.

#### [day4#holdout-idea] A persistent holdout measures what the launches still deliver months later

*After the launch*

- At the start of a quarter, 10% of customers stay on the current app for six months.
- Every feature that wins its 14-day test ships to the other 90%.
- Each month: orders per customer, launched group against holdout, adjusted with the 28 days before the quarter (Lab 2.2).

- **What it answers.** The combined, settled effect of everything launched: after novelty fades, with the features competing for the same orders.

> **The food-delivery marketplace's rules.** Share, length and metric fixed before the quarter. Nobody moves in or out. Harm fixes, such as an allergen checker, reach the holdout too.

#### [day4#holdout-read] Four test wins add up to +5.0%; the holdout settles below +2%

*One quarter of launches, read from the holdout*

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

#### [day4#proxy-or-holdout] A proxy metric answers early; a long-term holdout answers late

*Seeing past the test*

|  | Proxy metric | Long-term holdout |
| --- | --- | --- |
| **What it is** | A short-term metric chosen because it predicts the goal | Customers kept off every launch for months |
| **When it answers** | Inside the test, in weeks | Months later, for all launches together |
| **How it fails** | The feature moves the proxy, not the goal | A wide interval; the held-out customers miss improvements |

> **Use both.** Trust a proxy only where past tests show it moved with the goal. The holdout is how you check.

#### [day4#harm-overrides] The rule says stop, and it would say so with any lift

*Lab 4.1, step 5*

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

#### [day4#many-metrics] A scorecard of many metrics is many chances of a false win

*Many metrics*

**46%** chance that at least one of 12 independent diagnostic metrics shows p below 0.05 when nothing changed: 1 - 0.95¹²

| Role | How to read it |
| --- | --- |
| **Primary** | One, named in advance: no correction |
| **Guardrails** | Against their written limits |
| **Diagnostics** | Explain only; correct them if you report them as findings |

> **What goes wrong.** "The primary did not move, but four other metrics did." Those four are where false wins hide.

#### [day4#twenty-segments] Twenty cuisine segments, four of them "significant"

*Lab 4.2 · the case*

- T-205 added photos to menus. Overall: a small lift.
- The team cut the result by the cuisine of each customer's favourite restaurant: 20 segments.
- Below 0.05: Mandi (p = 0.00001), Coffee (0.001), Indian (0.040, a drop), Desserts (0.049).

**64%** of 20-test analyses with no effect anywhere show at least one p below 0.05; 1.0 false win on average

#### [day4#fwer-vs-fdr] DS-201's two error rates, placed on an experiment's scorecard

*Recall · DS-201, Thirty districts, many false alarms*

- **Family-wise error: Holm.** The chance of even one false win stays at 5%. For claims where one false win is costly.
- **False discovery rate: Benjamini-Hochberg.** The expected share of false wins among those reported stays at 5%. For leads, each tested again.

| On the scorecard | Correction |
| --- | --- |
| One primary metric, named in advance | None |
| Guardrails, read against their written limits | None, or Holm if any breach stops the test |
| Diagnostics reported as findings; segments | Holm for claims, Benjamini-Hochberg for leads |

#### [day4#what-survives] Two segments survive every correction; two are chance

*Lab 4.2, steps 3 to 5*

| Segment | Difference | p | Bonferroni | Holm | Benjamini-Hochberg |
| --- | --- | --- | --- | --- | --- |
| Mandi | +0.449 | 0.00001 | kept | kept | kept |
| Coffee | +0.317 | 0.0010 | kept | kept | kept |
| Indian | -0.145 | 0.040 | dropped | dropped | dropped |
| Desserts | +0.137 | 0.049 | dropped | dropped | dropped |

> **What a survivor earns.** A new test, pre-registered on that segment. Not a launch.

#### [day4#segment-alarms] Twenty segments watched for harm raise a false alarm in every second test

*Lab 4.2, worked*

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

#### [day4#t101-numbers] T-101: a clear lift, and latency beyond the limit

*Lab 4.3, steps 2 and 3*

**+3.5%** orders per triggered customer, +0.226 (95% interval 0.179 to 0.273), adjusted with 28 pre-period days

| Guardrail | Value | Limit |
| --- | --- | --- |
| Search p95 latency, difference | +405 ms | at most 300: **fails** |
| Inference cost per 1,000 searches | 5.80 SAR | at most 8.0: holds |
| Complaints per 1,000, upper bound | +0.36 | at most 1.0: holds |
| Revenue, lower bound, relative | +1.6% | at least -1%: holds |

#### [day4#t101-in-orders] +0.226 orders per customer means about 19,000 more orders every 28 days

*Lab 4.3, worked*

1. 85,080 of the 200,000 assigned customers searched: they are the triggered customers.
2. Each of them placed 0.226 more orders over 28 days, interval 0.179 to 0.273.
3. For all of them: 0.226 × 85,080 = 19,228, about 19,000 orders.
4. The interval in orders: 0.179 × 85,080 to 0.273 × 85,080, about 15,000 to 23,000.
5. As a share: 0.226 over the control mean of 6.47 orders is +3.5%.

> **For the page.** A manager plans in orders and in percent. Give both, each with its interval.

#### [day4#t101-decision] The rule says iterate: a non-harm guardrail failed

*Lab 4.3, step 4*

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

*Lab 4.3, worked*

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

#### [day4#w1-w2] W1 fails on the split; W2 fails on the timing

*Lab 4.4, steps 2 and 3*

- **W1 · One-tap reorder banner.** +2.1%, interval 0.9% to 3.3%. Users 50,912 against 49,088: chi-square p = 8 × 10⁻⁹. **Iterate:** find the cause, rerun.
- **W2 · Dish of the day carousel.** Stopped on day 9 at z = 2.19; the planned boundary there was 3.47. The planned day-28 analysis: z = 0.27. **Stop:** no effect.

#### [day4#w1-by-hand] W1's sample ratio check by hand gives p = 8 × 10⁻⁹

*Lab 4.4, worked*

1. W1 planned a 50/50 split of 100,000 users: 50,000 expected in each arm.
2. It observed 50,912 and 49,088. Each arm is 912 away from its expected count.
3. Chi-square: 912² / 50,000 + 912² / 50,000 = 16.6 + 16.6 = 33.3.
4. With one degree of freedom, 33.3 gives p = 8 × 10⁻⁹.
5. A gap of under 1% of users is still far beyond chance at this size.

> **So.** W1's clean interval cannot repair a broken split. Iterate: find the cause, then run again.

#### [day4#w5-harm-interval] W5's whole earnings interval lies beyond the limit, so the board stops it

*Lab 4.4 stretch, worked*

1. The harm guardrail: courier earnings per online hour may fall by at most 2%.
2. W5 reports -4.2%, with a 95% interval from -5.9% to -2.5%.
3. Judge harm on its worse end, as in T-401: -5.9% is beyond -2%.
4. Even the better end, -2.5%, is beyond the limit. The harm is shown, not only possible.
5. The 6% cost saving never enters: a failed harm guardrail stops the test first.

> **The board's answer.** Stop. A new batching design must protect earnings before it is tested again.

#### [day4#choose-capstone] Choose the capstone change, knowing what 28 days can detect

*Lab 4.4, step 5*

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
