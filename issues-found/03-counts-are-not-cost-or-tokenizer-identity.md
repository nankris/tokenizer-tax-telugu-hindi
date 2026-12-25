# Counts do not establish cost, identity, or registration provenance

## What and evidence
The draft equates larger token counts with proportional money, compute and generation time. Only token counts were measured. Its "copies" language relies on equal Telugu count arrays in `results/flores-rerun/summary.json`; equal lengths do not establish equal token IDs, vocabularies or segmentation. The counts exclude chat formatting and special-token overhead.

The earlier README records registration and execution in the same minute. Determinism does not verify that a rule was fixed before results were seen. The saved local timestamps are not an independently archived registration.

## Impact and fix
The new article describes plain-text counts, count-equivalent groups on this sample, and conditional implications for context budgets and same-rate token billing. It does not infer throughput, answer quality, tokenizer identity, or independently verified preregistration. Earlier result files remain untouched. Historical incorrect wording in `writeup.md` is retained as an original artifact and superseded by these corrections and the diagnostics.

Status: corrected in the publication draft; no model-quality or latency experiment claimed.
