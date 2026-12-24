# Changes

## 2027.6.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.6.0 (2026-12-20)

The course now promises only what it holds. Text only: no lab code, data, outcome, checkpoint key or practice question changed.

- Assessment: the supervised entry and exit checks are no longer promised, because the course holds no items for them. Their 20% is shared between the other two parts: the capstone counts for 75% and the review-board defence for 25%. Passing is 70% overall and at least 60% on the capstone rubric. Changed in the README, the capstone brief and a note of the capstone deck.
- Before Day 1: the two hours of pre-work and the entry quiz had no file of their own. A short revision list takes their place, with the setup check and the practice questions as a self-check without marks. Changed in the README, the labs' README, the prerequisites, the format line and the notes of three Day 1 slides.

## 2027.5.1 (2026-12-20)

Source: a check of every figure in the course against the labs' own full-mode runs.

- Accuracy, slides: `chat-assistant-test` had the two arms of T-401 swapped; 59,797 customers had the chat assistant and 60,203 the old help menu (Lab 4.1).
- Accuracy, notes: `lab-3-1` said that counting only the tests still alive gives boundaries that are too low and a false-positive rate near 7%; it gives boundaries slightly too high (2.161 against 2.145 on day 28), a rate still near 5% and a little less power. `lab-1-1` now gives the arm sizes that show the inner-join bug, about 80,000 per arm in place of 100,417 and 99,583. `formula-vs-sim` says which size used 400 simulations and which used 200.
- Accuracy, labs: the first checkpoint answer of Lab 4.2 says when Benjamini-Hochberg would keep p = 0.01 among twenty segments; the text under the first output of Lab 2.2 says the pre-period means are equal apart from a small chance gap. Text only, changed identically in the source and both notebooks.
- Accuracy, manifest and READMEs: Lab 2.4's summary no longer calls T-101 a city-stratified test; LO5 in `README.md` has the wording of `course.json`; the quick start of `labs/README.md` enters the folder the clone creates, and its data table says that no lab reads `tests_registry.json`.
- Checkpoints: one wrong option of `check-capping` and one of `check-cuped` could be defended, so they were replaced: a cap on the control arm only, and the day of the last search. The keys and their positions are unchanged.

## 2027.5.0 (2026-12-16)

Teaching standard of 15 Dec 2026: the course stands alone, every term is introduced before it is used, and slides reveal in speaking order.

- Added: the course map (`course-map`) after the day 1 agenda, and an opening refresher (`course-assumes`) after the case slide: an A/B test and its arms, variance and standard deviation, standard error and the 95% interval, p-value and significant, power, bias. Recap callouts where a prerequisite idea is first needed: chi-square test (`counterfactual-logging`, with Lab 1.1's trigger check now on the slide), t-test (`aa-tests`), primary metric and guardrail (`primary-vs-guardrail`), pre-registration (`guardrail-spec`), the sample-size formula and two-sided (`power-recap`), outlier, estimand, correlation, regression, the units of randomisation and analysis, bootstrap, stratum and stratified assignment (day 2), peeking, interference and cluster randomisation (day 3), multiple comparisons and the two error rates (day 4).
- Changed: each of the 63 terms of the course is introduced once with `<dfn>`, where the room first meets it, and `course.json` lists them in `"terms"`. Uses before the definition were reworded, for example "heavy-tailed" on `aa-tests`, "capping" and "ratio metric" on `power-by-simulation` and the day 1 `next`, "multiple testing" in an option of `check-srm`, "regression adjustment" and "false discovery" in options of `review-day1`, "delta method" on `naive-too-narrow` and `naive-aa-worked`, "peeking" and "switchback" on the day 2 `next`, and "one degree of freedom" on `w1-by-hand`. Bonferroni (an option of `check-avi`), binomial, robust standard errors, z and the central limit theorem are glossed where first used, and the martingale of Lab 3.2 is named on `always-valid-idea`. Breadcrumbs and kickers that gave an answer away were renamed (`formula-vs-sim`, `global-vs-naive`, `naive-dispatch`, `msprt-result`, `novelty`, `harm-overrides`).
- Changed: `heavy-tail` now comes before `power-recap` on day 1, so that the tail is met before the slide about what it costs; `power-recap` makes that point with the formula in one recap line.
- Changed: predict and result slides have a neutral heading and the result as a reveal (among others `counterfactual-logging`, `srm-what`, `srm-by-build`, `diluted-vs-triggered`, `ramp-baselines`, `formula-vs-sim`, `small-sample-sd`, `traffic`, `variance-sources`, `cap-tradeoff`, `cuped-result`, `naive-too-narrow`, `bootstrap-check`, `cities-differ`, `strata-result`, `peeking-cost`, `gst-result`, `msprt-result`, `global-vs-naive`, `switchback-power`, `carryover`, `chat-assistant-results`, `novelty`, `holdout-read`, `what-survives`, `t101-numbers`, `t101-decision`, `w1-w2` and every worked slide); answer rows are no longer highlighted before their reveal. `check-switchback` no longer asks "What is".
- Changed: content slides reveal step by step and their speaker notes follow the presses; kickers name the idea instead of the lab step, and lab references moved to the notes. The day 4 `many-metrics` table, which `fwer-vs-fdr` repeats with its corrections, was removed; `fwer-vs-fdr` keeps it.
- Changed: pointers to other courses left the slides and the labs: the DS-205 lines of `srm-what`, `power-recap`, `peeking-cost` and `randomise-the-cluster` and the DS-201 kicker and heading of `fwer-vs-fdr` are gone, with "depth is in" pointers in the notes; Lab 1.4 no longer says "DS-205 gave you" (two markdown lines) and Lab 4.2 no longer says "Recall from DS-201" (two lines), each changed identically in the source and both notebooks; the pre-work says "Study" in place of "Revise".
- Changed, after a separate review: five slides no longer show the answer to the question asked before their first reveal (`day1#novelty` heading, the breadcrumbs of `counterfactual-logging`, `randomise-the-cluster` and `holdout-idea`, the question of `two-ways-strata`); the chi-square recap on `counterfactual-logging` fits both of its uses, against a 50/50 plan and against equal rates in both arms; the martingale line states the martingale property; "normal", "hypotheses" and "multiplicity" left day 1 and the `many-metrics` recap; four lab lines (Labs 1.1, 1.2 and 1.4) no longer use a term before the slides introduce it.

## 2027.4.1 (2026-12-15)

Source: a check of the Lab 4.4 write-ups against their own numbers.

- Accuracy: write-up W4 says sample ratio p = 0.76 against the planned 50/50 split (it said 0.62). The chi-square test of its own counts, 61,210 control against 61,105 treatment, gives a statistic of 0.090 on one degree of freedom, p = 0.76; the board's decision, launch, does not change. No slide, note, answer key or practice question quoted the value.
- Accuracy: write-up W5's test unit is the one-hour block within a city, the unit a city-by-hour switchback randomises (it said customer). `prepare_data.py` now writes each write-up's own unit; rerun, it changes only W4 and W5.

## 2027.4.0 (2026-12-15)

Source: the follow-up on pace after the review of the Data Science experiments courses.

- Pace: thirteen worked-example slides, each built from a lab's own output, in the sessions that had five or fewer content slides on days 2 to 4. Day 2: `cap-interval-worked` (the 99th-percentile cap makes the revenue interval 22% narrower, worth 1.65 times the customers), `cuped-worked` (theta removes the treatment arm's head start of 0.031 orders; the interval from 0.179 to 0.273 by hand), `naive-aa-worked` (an interval 2.6 times too narrow makes 45% of A/A tests look like wins) and `strata-worked` (strata gain the variance they explain: 1.2% for cities, 64% for pre-period deciles). Day 3: `spending-by-hand` (day 14 may spend 0.0016 of the 5%, so its boundary is 2.91), `msprt-day28-worked` (on day 28 the hoped-for effect stops the group sequential test, not the mSPRT), `naive-decomposed` (the 10.4 minutes are 1.78 real minutes and 8.6 minutes of moved waiting) and `switchback-one-run` (one 14-day run, its interval and its honest standard error). Day 4: `segment-alarms` (twenty segments watched for harm raise a false drop alarm in every second test; DS-302's angle on many guardrails, with the corrections left to DS-201), `t101-in-orders` (+0.226 orders per triggered customer is about 19,000 orders every 28 days), `t101-page-opening` (the page's first three sentences carry the decision, the reason and the rule), `w1-by-hand` (W1's sample ratio check by hand) and `w5-harm-interval` (W5's whole earnings interval lies beyond the limit). Words on the slides, tables and code not counted: day 2 from 1,760 to 2,188, day 3 from 1,797 to 2,226, day 4 from 1,676 to 2,194.

## 2027.3.1 (2026-12-15)

Source: the independent review of the Data Science experiments courses.

- Questions: the 41 earlier short questions are back in the practice pool, then 25 retired: 11 repeated a deck checkpoint, 5 asked for an answer printed on a slide, 6 repeated a new exam-style question, 2 were trivial recall of a lab checkpoint and 1 (`cuped-theta-pooled`) had a doubtful key. 12 were rewritten as exam-style scenario or artifact questions with figures, four parallel options and a reason for each wrong option (same id, outcome, day and session, same key meaning); 3 short direct questions (`ratio-naive-when-right`, `obf-shape`, `msprt-guarantee`) got parallel options so that the key is no longer the longest; `holdout-report` got a clearer prompt. `cuped-gain` no longer has two near-identical options. The practice pool is 36 questions.
- Accuracy: `dilution-formula` says the effect shrinks to 0.425 of its size (it said "dividing"); the `heavy-tail` notes say the mean is 1.7 times the median (511 against 295); the `variance-sources` notes say the interval would be about 1.4 times narrower without the top 1% (it said half the width); the notes of `lab-2-2` correct the two common CUPED errors (centring each arm on its own mean; an uncentred covariate changes the baseline of a relative lift, not the difference) and say that separate slopes centred on the pooled mean are valid; the `alpha-spending` notes give the Monte Carlo error of the simulated boundaries.
- Labs 2.1 and 2.2: the first checkpoint answers are corrected (a control-only cap does not depend on the treatment but rests on half the data; a per-arm theta is valid with pooled centring). `check-capping`'s reason for the control-only option is corrected the same way.
- Recalls: the `power-recap` notes cite DS-205 by topic, not by day and lab; the `naive-too-narrow` notes recall DS-205's lesson on the wrong unit of analysis.
- Wording: checkpoint and review questions name roles without a gendered pronoun.
- Recall, not re-teaching: Holm and Benjamini-Hochberg, which DS-201 teaches, are recalled on one slide (`fwer-vs-fdr`) that places them on an experiment's scorecard (primary, guardrails, diagnostics, segments). The `check-segments` checkpoint now asks about two diagnostics below 0.05 on a twelve-metric scorecard, and Lab 4.2 applies Benjamini-Hochberg with statsmodels instead of writing it by hand.
- Questions, after a cold solve by a second reader: every option of `cap-tradeoff` carries a figure, so the key no longer stands out.

## 2027.3.0 (2026-12-14)

Source: the alignment of the Data Science learning path (one owner per concept, exam-style practice, a common pace).

- Re-aimed: Day 1, session 4 is now "Sizing tests on heavy-tailed metrics". `power-recap` is a one-slide recall of DS-205's formula; new `cv-decides` (the size for a relative lift from the coefficient of variation) and `small-sample-sd` (a size computed from 2,000 customers is usually too small); the checkpoint `check-power` (halving the effect, DS-205's arithmetic) is replaced by `check-cv`. Lab 1.4 now writes `n_relative(cv, lift)` and measures the spread of sizes from small samples (new reference `d1_4_subsample`); its stretch and first checkpoint question changed.
- Re-aimed: Day 3, session 4 is now "Switchback designs"; cluster randomisation is a recall of DS-205 on `randomise-the-cluster`. LO5 now reads "design a switchback alternative".
- Added: `proxy-or-holdout` (day 4, session 1): a proxy metric against a long-term holdout. `many-metrics` (day 4, session 2): multiplicity across a scorecard of metrics; the session is now "Many metrics and segments".
- Recalls: `srm-what` (day 1) and `peeking-cost` (day 3) now say what DS-205 already did and what this course adds.
- Pace: on-slide explanation added on days 2 and 3 (acronyms spelled out, terms defined, what each number means), drawn from the speaker notes.
- Questions: 20 exam-style practice questions added (`x-*`); the earlier short questions moved to the checkpoint pool; `power-quadruple` removed (DS-205 owns that arithmetic).
- Case names: the case organisation, its chat assistant and its six cities are described instead of named (a food-delivery marketplace, the in-app chat assistant, City C1 to City C6). The helper module is now `labs/marketplace.py` (`chat_assistant()` generates T-401), the environment variables are `DS302_QUICK`, `DS302_STRICT` and `DS302_WRITE_REF`, and the slides `meet-the-marketplace`, `chat-assistant-test` and `chat-assistant-results` replace the old ids. Lab 4.3's stretch is now on City C1.

## 2027.2.0 (2026-11-24)

- Added: a persistent holdout that measures the long-run, combined effect of features launched after short tests, on two new slides `holdout-idea` and `holdout-read` (day 4, session 1), with the script `labs/_tools/holdout_example.py` that computes their numbers.
- Added: the practice question `holdout-report`.
- Tightened: the notes of `novelty`, `ai-features-differ`, `chat-assistant-results` and `harm-overrides` (day 4).
- Reworded: item 3 of `board-checklist` (day 4) now names the holdout.
