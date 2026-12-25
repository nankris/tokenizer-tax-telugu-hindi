# Corpus averages conceal individual-sentence budget risk

## What and evidence
The below-2x corpus ratios for o200k and Gemma-3 do not establish a below-2x bound for individual sentences. Length-group averages alone also do not quantify how often that bound is exceeded.

`sentence-budget-risk/summary.json` reports strict exceedance for o200k on 710 of 1,809 sentences: 39.25% [37.02%, 41.52%], using a Wilson 95% interval. Gemma-3 exceeds double on 448 sentences; Sarvam on 25. Raw counts and flags are saved in `sentence-budget-risk/sentence-ratios.csv`.

## Impact and fix
The article now reports the exceedance frequency alongside corpus ratios and distinguishes a corpus budget from individual-sentence risk. The frozen primary criterion passes. This is a diagnostic on existing formal translations, not evidence about production-request distributions.

Status: resolved in the publication draft; conversational and complete-request behavior remain unmeasured.
