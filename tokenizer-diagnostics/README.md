# Tokenizer diagnostics

The frozen hypotheses, thresholds and compute budgets are in [PLAN.md](../PLAN.md). These diagnostics reuse existing FLORES data; they do not add a new domain or new independent sentences.

## Reproduce

Run with Python, numpy, tiktoken and matplotlib installed:

```bash
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 TOKENIZERS_PARALLELISM=false
python tokenizer-diagnostics/run.py --pilot
python tokenizer-diagnostics/run.py
python tokenizer-diagnostics/render.py
```

The resource-limited run used only tokenizer files, no model weights. Pilot: 24 language/sentence rows, 1.31 seconds, peak RSS 159 MiB. Full analysis: 2.17 seconds, peak RSS 152 MiB (process high-water mark). No GPU.

## Results

- Controlled swap on 200 aligned triples: cl100k to o200k reduces Telugu tokens by 77.05% [76.62, 77.48], Hindi by 66.76% [66.24, 67.25], and English by 0.87% [0.47, 1.28]. The frozen swap criterion passes.
- Telugu/English UTF-8 byte ratio: 2.667 [2.611, 2.719]. Relative tokens per byte: 3.081 with cl100k and 0.713 with o200k. Multiplying these factors reproduces token ratios 8.217 and 1.902. This is an accounting decomposition, not an isolated test of vocabulary versus merge rules or training data.
- Original counts reproduced exactly. NFC changed 20 of 1,200 encoding counts; raw and normalized counts are saved for every sentence. The main comparison uses unchanged source text.
- On 1,809 sentences, Sarvam's ratio becomes 1.352 [1.338, 1.366] with a common o200k English denominator, versus its native 1.158. Its absolute Telugu count remains lowest: 35.08 versus cl100k's 218.58, an 83.95% [83.79, 84.11] reduction.
- The strict length-robustness rule fails: o200k's two shorter quartiles are 2.026 [1.987, 2.065] and 2.023 [1.988, 2.059]. Both intervals cross 2. Sarvam remains below 2 and Qwen3/cl100k above 2 in all quartiles. Quartiles are ranked by o200k English tokens, with ties assigned by stable source order. This conditions on a denominator and does not identify a causal effect of length.

## Artifacts and uncertainty

`raw-byte-counts.csv` contains all new counts; `summary.json` contains estimates, paired percentile bootstrap CIs and frozen-rule outcomes. `input-hashes.json` identifies exact input files, including all original full-sample count arrays. `pilot.json` records the timing pilot. `length-sensitivity.png` and `results-table.md` are derived displays; the table uses the existing full-sample 10,000-draw intervals, whereas diagnostics use 5,000 draws. Seeds and resampling code are saved in `run.py`. Bootstrap intervals represent sentence resampling, assume sentence-level independence, and are marginal rather than simultaneous intervals. No population-of-tokenizers inference is justified.
