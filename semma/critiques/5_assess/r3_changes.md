# Changes after round 3 critique: SEMMA · 5. Assess

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | The decile table, lift charts, calibration and station table now use the deployed model (p_morning on validation, p_test_morning on test). The full model appears only as a comparison line or column. | 5.2, 5.3, 5.4 code + text |
| R3-2 | major | Fixed | The default cutoff (0.32, persistence's volume) is named in 5.1, before the test, with its reason. 5.1 and 5.5 also disclose that the rule was switched after a first look at the test period, so its test figures are slightly optimistic. | 5.1 code + text; 5.5 |
| R3-3 | major | Fixed | The bias check is repeated with the deployed model: 21 stations off in validation, 5 in the same direction on test (Coffs Harbour, Nuriootpa, Walpole, Witchcliffe, Perth). | 5.3, 5.4 code + text |
| R3-4 | minor | Fixed | Now worded '19 too low and 2 too high (21 in all)', from the deployed model's output. | 5.3 text |
| R3-5 | minor | Fixed | All prose numbers in 5.2–5.4 were rechecked against the new outputs (e.g. persistence catches 45.5% on validation). | 5.2–5.4 text |
| R3-6 | minor | Fixed | A range-width column is added; the text names the widest (Woomera 0.26, Launceston, Nhil, Bendigo), says few rainy days is one cause but not the only one, and notes Uluru hits the ceiling with 200 resamples. n stays 200 for run time. | 5.3 code + text |
| R3-7 | major | Fixed | Added the block bootstrap of deployed model minus persistence on test (+0.193, 0.182 to 0.204); it is the headline of 5.4. | 5.4 code + text |
| R3-8 | minor | Fixed | Now 'negligibly apart': the range (−0.0003 to +0.006) includes zero; the tie-break is stated in 5.1 itself (ahead of the network's four-seed average, same result on every run). The code printout says the same. | 5.1 text + code |
| R3-9 | minor | Fixed | The El Niño statement in 5.5 now cites the Bureau of Meteorology's Annual Climate Statement 2015 and the spring rain rates in 1.3. | 5.5 text |
| R3-10 | minor | Fixed | Now: 'issues somewhat more warnings than persistence (26.6% against 22.6%)… higher catch rate and lower false-alarm rate, so better at any cost ratio'. | 5.4 text |
| R3-11 | major | Fixed | Two fixed labels throughout, 'deployed (morning) model' and 'full model (reference)'; 'champion' is dropped from code and text. | 4–6 code + text |
| R3-12 | major | Fixed | The markdown copies of the test tables are removed; the text points to the printed tables and quotes only the key numbers. | 5.4 text |
| R3-13 | minor | Fixed | References now point to 'the first/second table above'; forward references (text and code comment) name the 'Scoring and Deployment' step instead of 6.2; 4.6 notes the settings changed and the notebook was rerun. | 5.4 text + code; 4.6 text |
