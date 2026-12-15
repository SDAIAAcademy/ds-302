# Changes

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
