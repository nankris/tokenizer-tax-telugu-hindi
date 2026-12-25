# Follow-up plan — 2026-10-24

Existing counts and summaries have already been inspected. These are diagnostic follow-ups, not an independent replication. Earlier results remain unchanged.

## CPU: denominator and sentence-length sensitivity
Hypothesis: the large Telugu penalty survives holding the English denominator fixed and dividing the existing 1,809 aligned sentences into English-length quartiles.
Use all 13 saved count arrays. Primary comparisons: Sarvam-1, o200k_base, Qwen3-1.7B and cl100k_base. Fix the common denominator to o200k English counts. Quartiles use o200k English count ranks, stable ordering for ties. Bootstrap paired rows 5,000 times with seed 724, in bounded batches. Report ratios and percentile 95% CIs, absolute Telugu means, and percentage Telugu-token reduction relative to cl100k.
Decision: length robustness holds only if Qwen3 and cl100k have lower CI >2 and Sarvam and o200k upper CI <2 in every quartile. Failure replaces an unqualified threshold claim with a length-dependent one. Common-denominator ranking is descriptive; if Sarvam loses its low-count advantage, remove the favorable headline comparison.
Sample size: all available rows; roughly 452 per quartile. Existing full-sample CI widths suggest ample precision for 7–8x effects but possibly insufficient precision near o200k's 2x boundary. No claim of power for domain generalization or model quality. Budget: 3 CPU minutes, <500 MB.

## CPU: byte baseline and controlled tokenizer swap
Hypothesis: on the original 200 aligned English/Telugu/Hindi sentences, changing cl100k to o200k reduces Telugu tokens by more than 50%, while changing English tokens by less than 10% in either direction.
Load only the two tiktoken encodings. Recount unmodified text; verify against original saved counts. Save every sentence's UTF-8 bytes, Unicode code points and token counts. Repeat with NFC normalization as a preprocessing ablation. Decompose token ratio exactly into byte-length ratio times relative tokens/byte. Bootstrap paired sentences 5,000 times, seed 725. Decision: lower 95% CI for Telugu reduction >50% and entire English reduction CI within [-10%,10%]. Report normalization changes without a significance test. A failure removes the claim that tokenizer choice selectively helps Telugu on this sample.
Sample size: 200 existing aligned sentences, not new domain evidence. A large anticipated reduction is measurable here; precision comes from paired CIs rather than a retrospective power assertion. Pilot on 8 sentences before the full run. Budget: 3 CPU minutes, <500 MB expected; use the resource wrapper for tokenizer loading. No GPU or model inference is needed.

## Follow-up — 2026-10-25: individual-sentence budget risk (CPU)

Continue the existing diagnostics without replacing their outputs. Hypothesis: o200k's below-2x corpus ratio does not imply that fewer than 10% of aligned individual sentences exceed 2x. Primary endpoint: fraction with Telugu count strictly greater than twice English count; equality is not an exceedance. Frozen decision: if the lower bound of a two-sided 95% Wilson interval exceeds 10% for o200k, explicitly reject a practical per-sentence below-double interpretation. Otherwise report insufficient evidence for that threshold. This is a diagnostic threshold, not a universal product requirement.

Use all 1,809 saved aligned rows for o200k, Sarvam-1, Gemma-3, Qwen3 and cl100k. Report count, fraction, Wilson interval, median and empirical 95th percentile of sentence ratios (numpy linear quantile), plus corpus ratio. No tokenizer-population inference; intervals assume independent sentences. At this n the worst-case 95% proportion half-width is about 2.3 percentage points, sufficient to separate a substantial exceedance rate from 10%, but not to resolve a borderline rate. The existing length analysis motivated this hypothesis; this is not new independent data or a blind replication.

Pilot on the first 20 rows for timing only, then the full fixed sample. CPU budget: one minute, under 200 MB; no model loads, GPU or API. Save row-level ratios and flags, input hashes, environment, timing and summary in sentence-budget-risk/. If the rule passes, add measured frequency to the headline takeaway; do not change the original corpus-count headline into a quality or cost claim.

## 2026-10-26 second pass

### Contiguous-block uncertainty control
The published sentence bootstrap and Wilson intervals assume independent sentences. Saved arrays preserve corpus order but lack document identifiers. Test sensitivity to local dependence using circular moving-block resampling of aligned rows, separately for fixed block lengths 5, 10 and 20. This is a dependence stress test, not a document bootstrap or new data. Use all 1,809 rows and all 13 configurations; 5,000 draws per block length, seed 20261026. Preserve alignment across languages and tokenizers and trim concatenated blocks to the original sample size. Save row-level counts/flags and all bootstrap estimates.

Primary decision, fixed before computing: the o200k headline remains supported under this stress test only if, at every block length, its corpus-ratio upper percentile 95% bound is below 2 and its strict >2 sentence-share lower bound is above 10%. Failure requires explicitly qualifying the below-double conclusion. Secondary: report the range endpoints and number of Telugu-count groups whose lower ratio bound exceeds 2; do not infer prevalence outside the selected panel. Also report Sarvam's absolute Telugu-token reduction versus cl100k. No selection of block length after seeing results. Budget: five CPU minutes, <500 MB in bounded batches; two threads, no weights or network.
