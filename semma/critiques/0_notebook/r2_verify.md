# Verification: SEMMA · Whole notebook, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 10:30 UTC · cost $0.59 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Most fixes landed: morning-model comparison across types (R1-1), lag features tested (R1-2), KS-cutoff results and the cutoff caveat now in the summary and 5.4 (R1-3, R1-4), and numeric consistency (R1-6, R1-7). R1-5, R1-8 and R1-9 are only partly resolved. The target is still repeated in several places, nothing was shortened, and the script still warns without withholding or flagging low-confidence warnings.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | 4.6 fits logistic, tree, network on 9 am inputs: "boosting minus logistic +0.027 (0.020 to 0.035); tree +0.054; network +0.000 (−0.003 to +0.003)". Added to 5.1 compare as "morning: logistic/tree/network" rows; text confirms boosting kept on tie. Tie-keeping rationale stated. |
| R1-2 | yes | resolved | 3 code adds sp.add_lags(df); 4.6 tests LAGGED inputs: "gain +0.0016 (−0.0022 to +0.0054); yesterday on record for 96%". Text: "raise the validation AUC by only +0.002 ... not used". Gain reported against current morning model. Caveat: screening 'as in 2.5' of the lag features is not shown, and 3.5 still says the afternoon readings 'are only in the full model' without mentioning lags. |
| R1-3 | yes | resolved | Summary gives KS-cutoff results (81% caught vs 44%, 42% warned) beside the default and says default figures are 'indicative'. 5.4 has a bullet "At the planned KS cutoff (0.19), the rule set before the test period was used... 80.9% ... falsely flags 31.0%" and flags default as indicative. Newer-data confirmation left as existing limitation, acceptable. |
| R1-4 | yes | resolved | Summary: "It catches more rain with a lower false-alarm rate" ... "warning on 27% of days against 23%" ... "That default rule was settled after a first look at the test period". 'Beats on every count' removed. |
| R1-5 | yes | partially_resolved | 1.2 now prints "Target days that may be a two-day total ...: 1.0%" and 5.5 cites 1.0%. But the computed quantity is data['Rainfall'].isna() (today's reading missing), not the critic's 'own previous day missing' wording; arguably the correct logic, yet the label/explanation shifts and the 1.2 text bullets don't discuss it. |
| R1-6 | yes | resolved | 5.4: "changes between years (0.009 and 0.001)" matches 6.1 output [0.009, 0.001]; docstring now "[--cutoff 0.32]". |
| R1-7 | yes | resolved | 6.2: "Twice the largest year-to-year change seen so far (0.009...) is 0.018, and the threshold has a floor of 0.02." |
| R1-8 | yes | partially_resolved | Summary now points to 1.1 for the definition. But the target is still restated in the Goal line, 1.1 (twice), 4.1, 6.1 meta, and the script docstring. Tuning tables not moved to an appendix (declined with reason: morning model reuses helpers, a weak reason since an appendix could be placed after). 4.6 and 5.3 not cut; the notebook grew with new 4.6 material. Core length complaint not addressed. |
| R1-9 | yes | partially_resolved | 5.5 adds "Rows without yesterday ... treat as lower confidence" and 6.2 repeats it. But the script is unchanged: it still issues rain_warning for those rows with no refusal or confidence flag beyond previous_day_in_file, so the risk is documented, not controlled. |

## New problems introduced by the revision

- The 4.1 sentence was edited to "The 3 pm and end-of-day readings fall inside the target window (1.1)" and lost its subject, so it reads a little oddly. Minor.
- The 4.6 tie rule favours boosting although the network matches it on AUC (0.8415 vs 0.8417 validation). The 5.1 KS table shows the morning network flagging more days at its KS cutoff. This is fine, but the 'keeps boosting' justification is thin.
- The Result-in-brief bullet is long and mixes two cutoffs, which makes the headline harder to read, against the R1-8 aim of shorter text.
- The lag test (4.6) is not run through the 2.5-style screening requested, and the 'Would yesterday's readings help?' text says 'raise ... by only +0.002' while the output says +0.0016. Rounding is minor, but the gain's range includes zero, so 'not used' is justified.
- The semma_prep.add_lags and sp.LAG_COLS code is not shown in the notebook, so the lag construction (leakage safety) cannot be verified from the text.
