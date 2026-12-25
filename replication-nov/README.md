# Indic tokenizer tax: Telugu and Hindi vs English

**Question.** For the same meaning, how many more tokens do Telugu and Hindi cost than English, across open-model tokenizers — including the local Qwen3 GGUFs used in this experiment series — and does romanized code-mixing shrink that tax?

**Honesty about prior work.** A closely related run (the earlier October FLORES run, 21 Oct 2026) already counted FLORES-200 on a similar tokenizer set. I have seen those results. This folder is a **replication + extension**, not a first look. The FLORES protocol below is therefore a replication rule, not a naive pre-registration. The **code-mixed set is new**: it was written and SHA-256 hashed on 10 Nov 2026 at 16:42 IST, before any token counts in this folder.

## Data

1. **FLORES-200 replication slice** (CC-BY-SA-4.0): `dev` (997 sentences) plus `devtest` rows 200 onward, sentence-aligned. Primary languages: English (`eng_Latn`), Telugu (`tel_Telu`), Hindi (`hin_Deva`). Descriptive extras: Tamil, Kannada, Malayalam, Bengali, Marathi. Same slice as the October rerun, so the counts are comparable.
2. **New code-mixed set** (`data/code_mixed.json`, 71 items, sha256 in `data/code_mixed.sha256`): original 5-way parallels written for this run (English, formal Telugu script, formal Hindi, romanized Tenglish, romanized Hinglish). Informal Hyderabad-daily register. Not from FLORES.

## Tokenizers

Count with `add_special_tokens=False` (tiktoken: raw `encode`). Byte baseline = UTF-8 byte length (an upper bound, not a subword tokenizer).

- Local GGUF vocab cross-check: Qwen3-0.6B, Qwen3-1.7B, Qwen3-4B-Instruct-2507 (via matching HF tokenizer files, plus a sample check against `llama-tokenize`).
- tiktoken: `o200k_base`, `cl100k_base`.
- HF tokenizer files only (no model weights): Gemma 3, Gemma 2, Llama 3.2, Mistral-Nemo Tekken, DeepSeek-V3, gpt-oss, Phi-4-mini, Sarvam-1, SmolLM3, Granite-3.3, when they load without an API key. Failures are recorded, not invented.

**Dedup rule.** Two tokenizers whose Telugu counts are identical on every FLORES sentence count as one distinct tokenizer for H1. The first-listed name is kept.

## Statistic

For language L vs English: `R_L = mean(tokens_L) / mean(tokens_EN)`. 95% paired bootstrap CI, 10,000 resamples of sentence indices, seed **20261110**. Also report tokens/byte. Hardware: box CPU only, $0, no model weights loaded for counting.

## Decision rules (written 2026-11-10 16:42 IST, before counts in this folder)

**H1 (FLORES replication of the October rerun split).** For each overlapping *distinct* tokenizer, the Telugu/English 95% CI stays on the same side of 2.0 as in the October rerun (o200k / Gemma-3 / Sarvam below; cl100k, Qwen3, Gemma-2, Llama-3.2, Mistral-Nemo, DeepSeek-V3, Granite above). PROVEN if every overlapping distinct tokenizer holds. DISPROVEN if two or more flip sides. Otherwise INCONCLUSIVE.

**H2 (new, code-mixed; unseen).** On the 71-item set, for the Qwen3 tokenizer used in this series, romanized Tenglish is cheaper than formal Telugu script for the same meaning: the 95% CI for `R_te - R_tenglish` lies entirely above 0. PROVEN if so; DISPROVEN if the CI lies entirely below 0; otherwise INCONCLUSIVE. Hindi vs Hinglish is reported the same way but is not part of the decision rule.

**H3 (local GGUFs).** The three local Qwen3 GGUF vocabs are the same tokenizer for Telugu if they agree on every FLORES Telugu sentence. If any pair differs on ≥1 sentence, they are distinct. This is a measurement, not a pass/fail claim.

Headline for the post will be the **range and clusters**, not a single median, plus whatever H2 does on code-mixed text.

## Reproduce

```bash
# tokenizer counts (tig-env has transformers + tiktoken)
python3 scripts/count_tokens.py
python3 scripts/analyze.py
python3 scripts/charts.py
```

## Layout

`data/`, `scripts/`, `results/`, `charts/` (PNG charts and PNG tables), `issues-found/`, `blog/DRAFT.md`.

## Post-hoc control (added 2026-11-10 17:35 IST, after H1–H3 counts)

German (`deu_Latn`) was counted on the same 1,809-sentence FLORES slice, on all 16 tokenizers, as a high-resource Latin-script control. It is not part of the pre-registered decision rules. `devtest` came from the same `flores200.tar.gz` already used for this corpus (`data/flores_deu/`).
