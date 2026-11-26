# Verification: SEMMA · 3. Modify, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:44 UTC · cost $0.09 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Most issues are resolved: R1-1, R1-3, R1-5, R1-6, R1-7, R1-8 and R1-10. Four are partial: R1-2 (no check of calm against WindSpeed=0), R1-4 (no within-station comparison), R1-9 (the okta scale is missing and the counts are not printed) and R1-11 (AUC is undefined). The revision also adds an unannounced Evaporation accumulation step and an inconsistent log-transform rule.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | "Flags: one per source variable missing on at least 1% of training days. That is 13 flags"; 97 columns = 35 + 13 + 49 updated. Wind flags are handled by calm/missing flags in 3.3. |
| R1-2 | yes | partially_resolved | Calm and unrecorded directions are coded sin=cos=0 plus calm and missing flags, and the calm share is printed (6.2%, rain 18.0%). But the text never checks how often a missing direction coincides with WindSpeed=0, which the critic asked for. The calm/missing distinction is asserted, not shown. |
| R1-3 | yes | resolved | "Derived differences are recomputed... after filling" and the check `PressureChange == Pressure3pm - Pressure9am after filling: True`. The check covers only pressure, though. |
| R1-4 | yes | partially_resolved | Leakage is rephrased correctly: "A flag that does carry information would also be legitimate... Leakage would mean using information from after the prediction is made." But the within-station or in-model comparison was not added. The overall-rate argument remains (22.4% vs 22.7%). The earlier 22.8 vs 22.1 measured-vs-filled check was removed. |
| R1-5 | yes | resolved | The table has days and 95% ranges (2,276 days, 42.6% ± 2.0). The explanation is labelled "a hypothesis we have not checked against weather charts". The sharp-fall pattern is noted as unexplained. The "atmospheric tide" is named but not cited, which is minor. |
| R1-6 | yes | resolved | Skew is shown for all numeric inputs with a \|skew\|>2 rule. The text says the remaining skew comes from the 63% zeros, "a split that RainToday already captures". |
| R1-7 | yes | resolved | The roles table covers target, time ID, Location, replaced raw columns, derived inputs, and "Nothing rejected outright". The "Other measured inputs" row is grouped, not listed one by one, but this is acceptable. |
| R1-8 | yes | resolved | "Afternoon humidity (0.79) remains the strongest input, and humidity change is weaker than either humidity reading alone. It is kept only because it adds information combined with them, which the logistic model confirms (4.2)." The 4.2 evidence is cross-referenced, not shown here. |
| R1-9 | yes | partially_resolved | The counts are corrected ("30 stations that record sunshine and the 37 that record cloud") and the ranking is pointed to 2.5. But the counts are not printed in this section's output, and the text says "0.77–0.80 where recorded, 2.5", which is cryptic. The okta scale appears only as "The code 9 is set to missing", with no mention of 0–8 oktas. |
| R1-10 | yes | resolved | "What should add to persistence. Persistence uses only RainToday. The inputs expected to add the most are those describing the afternoon... 4.6 measures this." |
| R1-11 | yes | partially_resolved | Skew and standardising are defined in 3.4. The fill shares are now a table. "AUC on its own" is not defined in 3.5, and the author's table points to 2.5 for it. Skew is glossed late, in 3.4, but the "skew before" column appears in the code just above. |

## New problems introduced by the revision

- An unannounced new step, `mark_accumulations`, sets 2,902 Evaporation readings to missing. It is not in the changes table, is not justified (the rule is only 'follow a missing day'), and it changes the Evaporation skew (3.13 to 1.07).
- Inconsistent transform rule: the text says |skew|>2 qualifies only Rainfall, then log-transforms Evaporation (skew 1.07) 'for consistency'. The `transform?` column shows 'no' for Evaporation. The text also says skew above about 2 means extreme values dominate, yet the log-transformed Rainfall is left at 2.04.
- The numeric input count changed from 29 to 35 (wind 6 to 12), and AUC values shifted slightly (for example Humidity3pm 0.796 to 0.794). This is not explained. The 3.1 text 'among the strongest (sunshine and cloud: 0.77–0.80 where recorded, 2.5)' is cryptic and unverified here.
- Cloud code 9 is set to missing, but the change is not shown with a count. The 4.6 comparison is referenced but not shown. The `native_inputs()` function was removed from the 3.6 code while the text still describes the native version.
- The wind-direction flag names and the 12 wind columns are not listed explicitly, so the roles table is only partly the Metadata equivalent.
