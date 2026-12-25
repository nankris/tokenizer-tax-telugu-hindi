# Individual-sentence token budgets

This continues the [earlier diagnostics](../tokenizer-diagnostics/README.md) using saved aligned FLORES counts. The [dated plan](../PLAN.md) freezes the primary endpoint and decision before scoring: count sentences with Telugu tokens strictly greater than twice their English count, and test whether the o200k Wilson 95% lower bound exceeds 10%. This diagnostic reuses 1,809 sentences; it adds no domain or independent replication.

## Results

The rule passes. o200k exceeds double on 710/1,809 sentences: 39.25% [37.02%, 41.52%], despite a corpus ratio of 1.943. Gemma-3: 448/1,809, 24.77% [22.83%, 26.81%]. Sarvam: 25/1,809, 1.38% [0.94%, 2.03%]. Qwen3 and cl100k each exceed double on 1,808/1,809 sentences. Sentence-ratio 95th percentiles are descriptive, not upper confidence bounds or production guarantees.

Wilson intervals assume independent sentence observations and do not cover translation errors, document clustering or domain shift. Each tokenizer uses its own English denominator; absolute-count and shared-denominator results are in the earlier diagnostics.

## Reproduce and artifacts

Run `python sentence-budget-risk/run.py --pilot`, then `python sentence-budget-risk/run.py` with numpy installed. Scripts set the thread limits to two. Output files are opened exclusively to protect prior results; reproduce in a fresh copy with the generated outputs omitted. `render.py` uses the shared table2png renderer and reads the saved summary.

- `sentence-ratios.csv`: all 9,045 tokenizer/sentence rows, original counts, ratios and strict exceedance flags.
- `summary.json`: endpoint, Wilson intervals, corpus ratios, quantiles, rule outcome, environment and compute.
- `input-hashes.json`: SHA-256 of each source count file.
- `pilot.json`: first 20 sentences per configuration, used for timing only.
- `sentence-budget-risk.png`: table generated from the summary, visually checked.

Pilot analysis: 0.021 seconds, 126.2 MiB peak RSS. Full analysis: 0.015 seconds, 124.5 MiB peak RSS (Python process high-water mark; excludes rendering and startup). CPU only, no model weights or GPU. Rendering used the shared resource limiter. Existing results were not overwritten.
