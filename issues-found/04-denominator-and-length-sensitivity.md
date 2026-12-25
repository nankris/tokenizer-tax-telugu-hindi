# Aggregate ratios conceal denominator and length effects

## Evidence
`tokenizer-diagnostics/summary.json` shows Sarvam's native Telugu/English ratio of about 1.16 becomes 1.35 when every tokenizer uses the same o200k English denominator. Sarvam still has the lowest absolute Telugu count, so this is not an explanation of its entire advantage.

The frozen length-robustness criterion failed: o200k's shorter quartiles have ratios 2.026 and 2.023 with CIs crossing 2, despite a full-sample ratio below 2. All counts and grouping rules are saved in the diagnostics directory.

## Impact and fix
The publication draft reports both absolute counts and the common-denominator result, and limits "under 2x" to the full-sample average. Length groups reuse the same data and do not expand domain coverage. Sorting on the denominator is descriptive, not causal evidence.

Status: resolved by explicit sensitivity results and narrower wording.
