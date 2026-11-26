# Verification: SEMMA · 5. Assess, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:23 UTC · cost $0.17 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Nearly all issues are resolved in the new text. The deployed model now drives 5.2–5.4, the cutoff disclosure is in 5.1 and 5.5, the bootstrap headline is added, and the prose numbers match the outputs I could check. R3-13 is only partly confirmed, because the 4.6 rerun note is outside this section. Minor new issues: 'used once' conflicts with the disclosed test peek, and a third label family ('full:') was added. Part of the station table was truncated and could not be checked.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | `lift_val = decile_table(y_val, p_morning)`; calibration via `cal_table(y_val, p_morning)` with the full model as a faint line; `station_row` uses `p=p_morning`. Test lift and calibration also use p_test_morning. |
| R3-2 | yes | resolved | 5.1 names the default 0.32 before the test, with a reason. It also says: 'the *choice* of rule was made with test knowledge, so the test figures at the default are slightly optimistic.' 5.5 repeats this. |
| R3-3 | yes | resolved | The 5.4 code uses `tb = test.assign(p=p_test_morning)`. Output: 'validation: 21; same direction on the test period: 5 [CoffsHarbour, Nuriootpa, Walpole, Witchcliffe, Perth]'. 5.5 says 'five stations'. |
| R3-4 | yes | resolved | '21 stations are off by more than 2 points in validation: 19 predicted too low and 2 too high.' The printed lists show 19 and 2. |
| R3-5 | yes | resolved | Persistence is now 45.5%. The decile prose (72%, 3.4, 70%, 12%, 55%/65%) matches the printed table. The calibration prose and '33–36%' also match. The station sentences about Uluru 0.999 and the strongest list sit in truncated output and could not be checked. |
| R3-6 | yes | resolved | A 'range width' column is added. Text: 'widest ranges are Woomera (0.26 wide, only 14 rainy days), Launceston (0.14), Nhil (0.13) and Bendigo (0.13). Few rainy days is one cause, but not the only one: Launceston had 67. Uluru's range reaches 0.999... with 200 resamples its upper end is rough.' n stays at 200, with the limit disclosed. |
| R3-7 | yes | resolved | 'Deployed (morning) model minus persistence: AUC gap +0.193, 95% range +0.182 to +0.204'. The 5.4 text opens with 'Headline: the deployed (morning) model beats persistence by +0.193 AUC (0.182 to 0.204)'. |
| R3-8 | yes | resolved | 'negligibly apart... the range (−0.0003 to +0.006) includes zero, and the KS scores are equal (0.629 against 0.628). Boosting is kept... because it is also ahead of the network's average over four seeds and gives the same result on every run (4.6).' |
| R3-9 | yes | resolved | '(Bureau of Meteorology, Annual Climate Statement 2015; spring rain rates in 1.3)'. |
| R3-10 | yes | resolved | 'issues somewhat more warnings than persistence (26.6% of days against 22.6%). Even so it catches more rain... Higher catch rate *and* lower false-alarm rate means it is better at any cost ratio.' The numbers match the printed table. |
| R3-11 | yes | resolved | 'champion' no longer appears. Code and text use 'deployed (morning) model' and 'full model (reference)', and the code constant is FULL. |
| R3-12 | yes | resolved | The markdown tables are removed. The text says 'the tables are not repeated' and points to 'first table above' and 'second table above'. Each table is shown once via display(). |
| R3-13 | yes | partially_resolved | The in-section references are fixed ('first table above', 'see Scoring and Deployment'). The chosen settings are visible in the 5.1 row labels. The 4.6 note about the rerun is outside this section and cannot be verified. This section carries no note on the changed settings. |

## New problems introduced by the revision

- 5.4 says 'used once' and 'Cutoffs come from validation', but 5.1 admits the default rule was chosen after a first look at the test period. The wording is inconsistent. 5.4 does not repeat the optimism caveat next to the headline numbers.
- 5.1 says 'Two labels throughout', but a third family of labels ('full: boosting...', 'full: network...') is introduced in the table and text.
- 'Close over time' is an unclear heading. The year-to-year AUCs have no ranges, as the text admits, so 'small next to the lead' is only a loose argument.
- The 5.3 per-station output is truncated, so the 'Strongest' list and 'Uluru 0.999' cannot be checked from the text shown.
- The n=200 limit on the station ranges is disclosed but not raised. The Uluru ceiling problem remains.
