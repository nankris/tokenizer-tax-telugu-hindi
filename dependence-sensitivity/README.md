# Sensitivity to neighboring sentences

Design frozen in PLAN.md before scoring. Run with two threads:

```sh
python3 dependence-sensitivity/run.py
```

The script deliberately refuses to replace existing raw CSV and summary files. Preserve prior outputs before a reproduction in a separate directory.

All 1,809 aligned rows across 13 saved tokenizer configurations; circular moving blocks of 5, 10 and 20 rows, 5,000 paired draws each, seed 20261026. The same sampled rows are used across tokenizers. Each concatenated draw is trimmed to the original sample size. Percentile intervals are individual 95% intervals.

The primary rule passed for every block length: o200k corpus-ratio upper bound <2, and above-double sentence-share lower bound >10%. At block length 20, ratio = 1.942755 [1.920778, 1.965398]; share = 0.392482 [0.362631, 0.422333]. Seven of ten Telugu-count groups have ratio lower bounds >2 for every block length. Runtime 2.162 seconds; peak process RSS 48.5 MiB (including Python imports; excluding wrapper).

`aligned-counts.csv` contains the exact row-level inputs and exceedance flags. `bootstrap-estimates.npz` stores every draw, with tokenizer indices defined by `tokenizer_order` in `summary.json`. Summary includes hashes of source count files and the frozen plan, environment and resource measurements.

This is the most direct feasible control for the article's independence assumption using available outputs. It does not replace document grouping: document IDs and the full corpus text are absent locally. Circular blocks also cross the corpus split boundary and join the last row to the first. The chosen block sizes are sensitivity scenarios, not estimates of document length. Related content outside these neighborhoods, domain shift, and translation uncertainty remain unmeasured. No model weights, network or GPU were used.
