# Changes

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
