# Publication number verification

`number_audit_2026-10-26.md` inventories starting/final prose occurrences, figure values and settings. `audit-summary.json` records candidate hashes, counts and subtitle length. The original publication file and prior backup were left untouched; a separate starting-candidate snapshot is preserved in the publication workspace.

`recompute.py` re-tokenizes the original aligned text, reruns the full saved byte/normalization and denominator/length analysis into `diagnostic-recount/`, and independently recomputes the larger-sample Telugu bootstrap and sentence exceedance statistics into `recomputed.json`. The numerical fields are asserted against historical summaries, including bootstrap endpoints. Historical results are never output targets. Reproduction uses the original seeds and bootstrap ordering; larger-sample arrays are processed in bounded batches.

Use two-thread environment limits and run through the CPU wrapper:

```sh
python3 verification/recompute.py
```

`build_audit.py` accepts paths to the starting and final publication candidates. Its literal-number inventory includes identifiers and chart settings so they cannot be confused with measurements. The table values and all length-plot points are separately enumerated. Both retained table PNGs and the retired plot were visually inspected against these values. The larger corpus text is not locally available; verification stops at saved counts for that sample.

No public claims about prices, quality or latency follow from this audit. The local-dependence control and all bootstrap draws are in `dependence-sensitivity/`.
