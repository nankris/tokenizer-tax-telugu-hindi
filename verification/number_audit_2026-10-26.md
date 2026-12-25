# Number audit — 2026-10-26

Checked **462 entries**, including **269 numeric occurrences** across the starting and final candidates, both table PNGs, captions, and the retired length plot. **Zero numeric mismatches; zero numeric fixes.** Repetition is counted per occurrence; identifier digits, design settings, and chart furniture are explicitly distinguished from measurements.

`recompute.py` reproduced the complete original byte/NFC and denominator/length diagnostics, the corpus bootstrap endpoints, and all sentence-risk statistics from saved inputs, without replacing historical data. `recomputed.json` and `diagnostic-recount/` save the results. The block intervals were also checked against saved bootstrap draws. Both retained PNG tables and the retired plot were visually inspected against their sources; no numeric re-render was necessary.

The larger corpus text is not present locally, so saved counts are the audit boundary for those rows; dataset composition is traced to the counting script rather than independently re-fetched. Original short-sample text is present and was fully re-tokenized. No numerical evidence establishes pricing or quality. The wording “Hindi is cheaper” was narrowed to “uses fewer tokens”; this is a semantic correction, not a numerical mismatch.

Starting/final refer to candidate hashes in `audit-summary.json`; line numbers identify every occurrence. Table values use their rendering precision; plot positions use saved unrounded values. Identity labels and statistical settings are not empirical estimates. Whitespace word count: 1042; italic subtitle: 140 characters.

| Claim | Value in post | Source file | Recomputed value | OK/FIXED |
|---|---|---|---|---|
| Starting L1 occurrence 1 Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.15828283565744 | OK |
| Starting L1 occurrence 2 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Starting L3 occurrence 1 tel_Telu token_reduction_percent[0] | 77 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 77.0516750843607 | OK |
| Starting L3 occurrence 2 tel_Telu o200k_base token_ratio[0] | 2 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.90219378427788 | OK |
| Starting L3 occurrence 3 o200k_base fraction[0] | 39 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 39.2482034273079 | OK |
| Starting L3 occurrence 4 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L5 occurrence 1 original sample rows | 200 | data/sentences.json; scripts/flores_rerun_count.py | 200 | OK |
| Starting L5 occurrence 2 identifier cl100k_base | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L5 occurrence 3 identifier o200k_base | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L5 occurrence 4 tel_Telu token_reduction_percent[0] | 77.05 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 77.0516750843607 | OK |
| Starting L5 occurrence 5 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Starting L5 occurrence 6 tel_Telu token_reduction_percent[1] | 76.62 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 76.6194778315649 | OK |
| Starting L5 occurrence 7 tel_Telu token_reduction_percent[2] | 77.48 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 77.4803101191424 | OK |
| Starting L5 occurrence 8 eng_Latn token_reduction_percent[0] | 0.87 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 0.869880391446176 | OK |
| Starting L5 occurrence 9 eng_Latn token_reduction_percent[1] | 0.47 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 0.469214817537988 | OK |
| Starting L5 occurrence 10 eng_Latn token_reduction_percent[2] | 1.28 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 1.28095311168595 | OK |
| Starting L7 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L7 occurrence 2 o200k_base fraction[0] | 39.25 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 39.2482034273079 | OK |
| Starting L11 occurrence 1 larger sample rows | 1,809 | results/flores-rerun/counts_o200k_base.json | 1809 | OK |
| Starting L11 occurrence 2 Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.15828283565744 | OK |
| Starting L11 occurrence 3 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Starting L13 occurrence 1 identifier Sarvam-1 | 1 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L13 occurrence 2 Sarvam-1 telugu_mean[0] | 35.1 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 35.0801547816473 | OK |
| Starting L13 occurrence 3 Llama-3.2-1B telugu_mean[0] | 218.6 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 218.573244886678 | OK |
| Starting L13 occurrence 4 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L15 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L15 occurrence 2 o200k_base corpus_ratio[0] | 1.94 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 1.94275549116939 | OK |
| Starting L15 occurrence 3 o200k_base exceedances[0] | 710 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 710 | OK |
| Starting L15 occurrence 4 o200k_base n[0] | 1,809 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 1809 | OK |
| Starting L15 occurrence 5 o200k_base fraction[0] | 39.25 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 39.2482034273079 | OK |
| Starting L15 occurrence 6 o200k_base wilson95[0] | 37.02 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 37.0230714850325 | OK |
| Starting L15 occurrence 7 o200k_base wilson95[1] | 41.52 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 41.5189020500909 | OK |
| Starting L23 occurrence 1 identifier FLORES-200 | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L23 occurrence 2 larger sample rows | 1,809 | results/flores-rerun/counts_o200k_base.json | 1809 | OK |
| Starting L23 occurrence 3 original sample rows | 200 | data/sentences.json; scripts/flores_rerun_count.py | 200 | OK |
| Starting L25 occurrence 1 tokenizer configurations | 13 | results/flores-rerun/summary.json; count file inventory | 13 | OK |
| Starting L31 occurrence 1 original bootstrap draws | 10,000 | scripts/flores_rerun_analyze.py | 10000 | OK |
| Starting L31 occurrence 2 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Starting L31 occurrence 3 diagnostic bootstrap draws | 5,000 | tokenizer-diagnostics/run.py; dependence-sensitivity/summary.json | 5000 | OK |
| Starting L35 occurrence 1 image ordinal | 1 | publication placeholder order | 1 | OK |
| Starting L39 occurrence 1 identifier Sarvam-1 | 1 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L39 occurrence 2 Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.15828283565744 | OK |
| Starting L39 occurrence 3 Sarvam-1 ratio[1] | 1.15 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.14708229111109 | OK |
| Starting L39 occurrence 4 Sarvam-1 ratio[2] | 1.17 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.16984357256191 | OK |
| Starting L39 occurrence 5 identifier Llama-3.2 | 3.2 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L39 occurrence 6 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Starting L39 occurrence 7 Llama-3.2-1B ratio[1] | 8.25 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.25310875741208 | OK |
| Starting L39 occurrence 8 Llama-3.2-1B ratio[2] | 8.41 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.41137273640225 | OK |
| Starting L39 occurrence 9 identifier Gemma-3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L39 occurrence 10 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L39 occurrence 11 o200k_base ratio[0] | 2 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.94275549116939 | OK |
| Starting L39 occurrence 12 identifier Qwen3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L39 occurrence 13 Qwen3-1.7B ratio[0] | 7.04 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 7.03643489621135 | OK |
| Starting L39 occurrence 14 Qwen3-1.7B ratio[1] | 6.96 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 6.96339497804257 | OK |
| Starting L39 occurrence 15 Qwen3-1.7B ratio[2] | 7.11 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 7.10658861130269 | OK |
| Starting L41 occurrence 1 identifier Phi-4-mini | 4 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L41 occurrence 2 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L41 occurrence 3 identifier SmolLM3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L41 occurrence 4 identifier Llama-3.2 | 3.2 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L41 occurrence 5 Telugu-count groups | 10 | verification/recomputed.json | 10 | OK |
| Starting L41 occurrence 6 groups with lower bound above double | 7 | verification/recomputed.json; dependence-sensitivity/summary.json | 7 | OK |
| Starting L41 occurrence 7 double threshold | 2 | PLAN.md; sentence-budget-risk/run.py | 2 | OK |
| Starting L43 occurrence 1 identifier Llama-3.2 | 3.2 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L43 occurrence 2 Llama-3.2-1B hindi_ratio[0] | 2.53 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.52772450420451 | OK |
| Starting L43 occurrence 3 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Starting L47 occurrence 1 Sarvam-1 english_mean[0] | 30.3 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 30.2863460475401 | OK |
| Starting L47 occurrence 2 Phi-4-mini english_mean[0] | 25.9 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 25.9474847982311 | OK |
| Starting L47 occurrence 3 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L49 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L49 occurrence 2 Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.15828283565744 | OK |
| Starting L49 occurrence 3 Sarvam-1 common_denominator_ratio[0] | 1.35 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.35196744711221 | OK |
| Starting L49 occurrence 4 Sarvam-1 common_denominator_ratio[1] | 1.34 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.3384566869343 | OK |
| Starting L49 occurrence 5 Sarvam-1 common_denominator_ratio[2] | 1.37 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.36573959794868 | OK |
| Starting L49 occurrence 6 Sarvam-1 telugu_mean[0] | 35.1 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 35.0801547816473 | OK |
| Starting L49 occurrence 7 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L49 occurrence 8 Llama-3.2-1B telugu_mean[0] | 218.6 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 218.573244886678 | OK |
| Starting L49 occurrence 9 Sarvam-1 reduction_vs_cl100k_percent[0] | 83.95 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 83.9507952525107 | OK |
| Starting L49 occurrence 10 Sarvam-1 reduction_vs_cl100k_percent[1] | 83.79 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 83.7926750853522 | OK |
| Starting L49 occurrence 11 Sarvam-1 reduction_vs_cl100k_percent[2] | 84.11 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 84.1085868610524 | OK |
| Starting L55 occurrence 1 identifier UTF-8 | 8 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L55 occurrence 2 original sample rows | 200 | data/sentences.json; scripts/flores_rerun_count.py | 200 | OK |
| Starting L55 occurrence 3 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L55 occurrence 4 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L57 occurrence 1 tel_Telu byte_ratio[0] | 2.67 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.66706497386109 | OK |
| Starting L57 occurrence 2 identifier UTF-8 | 8 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L57 occurrence 3 tel_Telu byte_ratio[1] | 2.61 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.61126457197621 | OK |
| Starting L57 occurrence 4 tel_Telu byte_ratio[2] | 2.72 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.71894108565316 | OK |
| Starting L61 occurrence 1 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L61 occurrence 2 tel_Telu cl100k_base relative_tokens_per_byte[0] | 3.08 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 3.08088723115032 | OK |
| Starting L61 occurrence 3 tel_Telu byte_ratio[0] | 2.67 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.66706497386109 | OK |
| Starting L61 occurrence 4 tel_Telu cl100k_base relative_tokens_per_byte[0] | 3.08 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 3.08088723115032 | OK |
| Starting L61 occurrence 5 tel_Telu cl100k_base token_ratio[0] | 8.22 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.21692642261689 | OK |
| Starting L63 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L63 occurrence 2 tel_Telu o200k_base relative_tokens_per_byte[0] | 0.71 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 0.713216139434386 | OK |
| Starting L63 occurrence 3 tel_Telu byte_ratio[0] | 2.67 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.66706497386109 | OK |
| Starting L63 occurrence 4 tel_Telu o200k_base relative_tokens_per_byte[0] | 0.71 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 0.713216139434386 | OK |
| Starting L63 occurrence 5 tel_Telu o200k_base token_ratio[0] | 1.90 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.90219378427788 | OK |
| Starting L65 occurrence 1 tel_Telu token_reduction_percent[0] | 77.05 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 77.0516750843607 | OK |
| Starting L65 occurrence 2 eng_Latn token_reduction_percent[0] | 0.87 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 0.869880391446176 | OK |
| Starting L65 occurrence 3 swap threshold percent | 50 | PLAN.md | 50 | OK |
| Starting L65 occurrence 4 absolute English swap tolerance percent | 10 | PLAN.md; tokenizer-diagnostics/run.py | 10 | OK |
| Starting L67 occurrence 1 NFC changed counts | 20 | verification/diagnostic-recount/summary.json | 20 | OK |
| Starting L67 occurrence 2 NFC comparisons: 600 rows × two encodings | 1,200 | verification/diagnostic-recount/raw-byte-counts.csv | 1200 | OK |
| Starting L75 occurrence 1 larger sample rows | 1,809 | results/flores-rerun/counts_o200k_base.json | 1809 | OK |
| Starting L75 occurrence 2 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L75 occurrence 3 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Starting L75 occurrence 4 Telugu-count groups | 10 | verification/recomputed.json | 10 | OK |
| Starting L77 occurrence 1 image ordinal | 2 | publication placeholder order | 2 | OK |
| Starting L79 occurrence 1 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Starting L79 occurrence 2 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Starting L81 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L81 occurrence 2 o200k_base exceedances[0] | 710 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 710 | OK |
| Starting L81 occurrence 3 o200k_base fraction[0] | 39.25 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 39.2482034273079 | OK |
| Starting L81 occurrence 4 o200k_base wilson95[0] | 37.02 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 37.0230714850325 | OK |
| Starting L81 occurrence 5 o200k_base wilson95[1] | 41.52 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 41.5189020500909 | OK |
| Starting L81 occurrence 6 o200k_base corpus_ratio[0] | 1.94 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 1.94275549116939 | OK |
| Starting L81 occurrence 7 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Starting L81 occurrence 8 o200k_base percentile95[0] | 2.61 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 2.61270903010033 | OK |
| Starting L83 occurrence 1 identifier Gemma-3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L83 occurrence 2 Gemma-3-1B exceedances[0] | 448 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 448 | OK |
| Starting L83 occurrence 3 Gemma-3-1B fraction[0] | 24.77 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 24.7650635710337 | OK |
| Starting L83 occurrence 4 Gemma-3-1B wilson95[0] | 22.83 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 22.8308185152919 | OK |
| Starting L83 occurrence 5 Gemma-3-1B wilson95[1] | 26.81 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 26.8062556172727 | OK |
| Starting L83 occurrence 6 Sarvam-1 exceedances[0] | 25 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 25 | OK |
| Starting L83 occurrence 7 Sarvam-1 fraction[0] | 1.38 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 1.38197899391929 | OK |
| Starting L83 occurrence 8 Sarvam-1 wilson95[0] | 0.94 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 0.937816659433183 | OK |
| Starting L83 occurrence 9 Sarvam-1 wilson95[1] | 2.03 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 2.03218706365684 | OK |
| Starting L87 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L87 occurrence 2 DeepSeek-V3 quartile 1 n | 453 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 453 | OK |
| Starting L87 occurrence 3 DeepSeek-V3 quartile 2 n | 452 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 452 | OK |
| Starting L87 occurrence 4 DeepSeek-V3 quartile 2 n | 452 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 452 | OK |
| Starting L87 occurrence 5 DeepSeek-V3 quartile 2 n | 452 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 452 | OK |
| Starting L87 occurrence 6 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L87 occurrence 7 Gemma-3-1B quartile 1 ratio[0] | 2 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.86831496909433 | OK |
| Starting L87 occurrence 8 identifier Qwen3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L87 occurrence 9 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L89 occurrence 1 image ordinal | 3 | publication placeholder order | 3 | OK |
| Starting L91 occurrence 1 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Starting L93 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L93 occurrence 2 Phi-4-mini quartile 1 ratio[0] | 2.026 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.025786418253 | OK |
| Starting L93 occurrence 3 o200k_base quartile 1 ratio[1] | 1.987 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.98688076892465 | OK |
| Starting L93 occurrence 4 o200k_base quartile 1 ratio[2] | 2.065 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.06517982330156 | OK |
| Starting L93 occurrence 5 Phi-4-mini quartile 2 ratio[0] | 2.023 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.02336817195819 | OK |
| Starting L93 occurrence 6 gpt-oss (o200k_harmony) quartile 1 ratio[1] | 1.988 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.98760949041072 | OK |
| Starting L93 occurrence 7 o200k_base quartile 2 ratio[2] | 2.059 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.05857491439362 | OK |
| Starting L93 occurrence 8 Gemma-3-1B quartile 1 ratio[0] | 2 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.86831496909433 | OK |
| Starting L93 occurrence 9 Gemma-3-1B quartile 2 ratio[2] | 1.882 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.88244283145031 | OK |
| Starting L93 occurrence 10 Phi-4-mini quartile 4 ratio[1] | 1.854 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.85436977504159 | OK |
| Starting L93 occurrence 11 Phi-4-mini quartile 3 ratio[0] | 1.910 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.91016377649326 | OK |
| Starting L93 occurrence 12 identifier Qwen3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Starting L93 occurrence 13 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L1 occurrence 1 Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.15828283565744 | OK |
| Final L1 occurrence 2 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Final L3 occurrence 1 tel_Telu token_reduction_percent[0] | 77 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 77.0516750843607 | OK |
| Final L3 occurrence 2 tel_Telu o200k_base token_ratio[0] | 2 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.90219378427788 | OK |
| Final L3 occurrence 3 o200k_base fraction[0] | 39 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 39.2482034273079 | OK |
| Final L3 occurrence 4 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L5 occurrence 1 original sample rows | 200 | data/sentences.json; scripts/flores_rerun_count.py | 200 | OK |
| Final L5 occurrence 2 identifier cl100k_base | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L5 occurrence 3 identifier o200k_base | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L5 occurrence 4 tel_Telu token_reduction_percent[0] | 77.05 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 77.0516750843607 | OK |
| Final L5 occurrence 5 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Final L5 occurrence 6 tel_Telu token_reduction_percent[1] | 76.62 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 76.6194778315649 | OK |
| Final L5 occurrence 7 tel_Telu token_reduction_percent[2] | 77.48 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 77.4803101191424 | OK |
| Final L5 occurrence 8 eng_Latn token_reduction_percent[0] | 0.87 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 0.869880391446176 | OK |
| Final L5 occurrence 9 eng_Latn token_reduction_percent[1] | 0.47 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 0.469214817537988 | OK |
| Final L5 occurrence 10 eng_Latn token_reduction_percent[2] | 1.28 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 1.28095311168595 | OK |
| Final L11 occurrence 1 larger sample rows | 1,809 | results/flores-rerun/counts_o200k_base.json | 1809 | OK |
| Final L11 occurrence 2 Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.15828283565744 | OK |
| Final L11 occurrence 3 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Final L13 occurrence 1 identifier Sarvam-1 | 1 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L15 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L15 occurrence 2 o200k_base corpus_ratio[0] | 1.94 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 1.94275549116939 | OK |
| Final L15 occurrence 3 o200k_base exceedances[0] | 710 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 710 | OK |
| Final L15 occurrence 4 o200k_base fraction[0] | 39.25 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 39.2482034273079 | OK |
| Final L15 occurrence 5 o200k_base wilson95[0] | 37.02 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 37.0230714850325 | OK |
| Final L15 occurrence 6 o200k_base wilson95[1] | 41.52 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 41.5189020500909 | OK |
| Final L23 occurrence 1 identifier FLORES-200 | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L23 occurrence 2 original sample rows | 200 | data/sentences.json; scripts/flores_rerun_count.py | 200 | OK |
| Final L23 occurrence 3 larger sample rows | 1,809 | results/flores-rerun/counts_o200k_base.json | 1809 | OK |
| Final L23 occurrence 4 tokenizer configurations | 13 | results/flores-rerun/summary.json; count file inventory | 13 | OK |
| Final L25 occurrence 1 original bootstrap draws | 10,000 | scripts/flores_rerun_analyze.py | 10000 | OK |
| Final L25 occurrence 2 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Final L25 occurrence 3 diagnostic bootstrap draws | 5,000 | tokenizer-diagnostics/run.py; dependence-sensitivity/summary.json | 5000 | OK |
| Final L29 occurrence 1 image ordinal | 1 | publication placeholder order | 1 | OK |
| Final L31 occurrence 1 larger sample rows | 1,809 | results/flores-rerun/counts_o200k_base.json | 1809 | OK |
| Final L31 occurrence 2 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Final L33 occurrence 1 identifier Sarvam-1 | 1 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L33 occurrence 2 Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.15828283565744 | OK |
| Final L33 occurrence 3 Sarvam-1 ratio[1] | 1.15 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.14708229111109 | OK |
| Final L33 occurrence 4 Sarvam-1 ratio[2] | 1.17 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.16984357256191 | OK |
| Final L33 occurrence 5 identifier Llama-3.2 | 3.2 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L33 occurrence 6 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Final L33 occurrence 7 Llama-3.2-1B ratio[1] | 8.25 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.25310875741208 | OK |
| Final L33 occurrence 8 Llama-3.2-1B ratio[2] | 8.41 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.41137273640225 | OK |
| Final L33 occurrence 9 identifier Gemma-3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L33 occurrence 10 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L33 occurrence 11 identifier Qwen3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L33 occurrence 12 Qwen3-1.7B ratio[0] | 7.04 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 7.03643489621135 | OK |
| Final L33 occurrence 13 Qwen3-1.7B ratio[1] | 6.96 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 6.96339497804257 | OK |
| Final L33 occurrence 14 Qwen3-1.7B ratio[2] | 7.11 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 7.10658861130269 | OK |
| Final L35 occurrence 1 Telugu-count groups | 10 | verification/recomputed.json | 10 | OK |
| Final L35 occurrence 2 groups with lower bound above double | 7 | verification/recomputed.json; dependence-sensitivity/summary.json | 7 | OK |
| Final L37 occurrence 1 identifier Llama-3.2 | 3.2 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L37 occurrence 2 Llama-3.2-1B hindi_ratio[0] | 2.53 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.52772450420451 | OK |
| Final L37 occurrence 3 Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33313663090898 | OK |
| Final L39 occurrence 1 Sarvam-1 english_mean[0] | 30.3 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 30.2863460475401 | OK |
| Final L39 occurrence 2 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L39 occurrence 3 Phi-4-mini english_mean[0] | 25.9 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 25.9474847982311 | OK |
| Final L39 occurrence 4 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L39 occurrence 5 Sarvam-1 common_denominator_ratio[0] | 1.35 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.35196744711221 | OK |
| Final L39 occurrence 6 Sarvam-1 common_denominator_ratio[1] | 1.34 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.3384566869343 | OK |
| Final L39 occurrence 7 Sarvam-1 common_denominator_ratio[2] | 1.37 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.36573959794868 | OK |
| Final L39 occurrence 8 Sarvam-1 telugu_mean[0] | 35.1 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 35.0801547816473 | OK |
| Final L39 occurrence 9 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L39 occurrence 10 Llama-3.2-1B telugu_mean[0] | 218.6 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 218.573244886678 | OK |
| Final L39 occurrence 11 Sarvam-1 reduction_vs_cl100k_percent[0] | 83.95 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 83.9507952525107 | OK |
| Final L39 occurrence 12 Sarvam-1 reduction_vs_cl100k_percent[1] | 83.79 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 83.7926750853522 | OK |
| Final L39 occurrence 13 Sarvam-1 reduction_vs_cl100k_percent[2] | 84.11 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 84.1085868610524 | OK |
| Final L43 occurrence 1 original sample rows | 200 | data/sentences.json; scripts/flores_rerun_count.py | 200 | OK |
| Final L43 occurrence 2 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L43 occurrence 3 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L45 occurrence 1 tel_Telu byte_ratio[0] | 2.67 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.66706497386109 | OK |
| Final L45 occurrence 2 identifier UTF-8 | 8 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L45 occurrence 3 tel_Telu byte_ratio[1] | 2.61 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.61126457197621 | OK |
| Final L45 occurrence 4 tel_Telu byte_ratio[2] | 2.72 | tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json | 2.71894108565316 | OK |
| Final L49 occurrence 1 identifier cl100k | 100 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L49 occurrence 2 tel_Telu cl100k_base relative_tokens_per_byte[0] | 3.08 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 3.08088723115032 | OK |
| Final L49 occurrence 3 tel_Telu cl100k_base token_ratio[0] | 8.22 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.21692642261689 | OK |
| Final L49 occurrence 4 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L49 occurrence 5 tel_Telu o200k_base relative_tokens_per_byte[0] | 0.71 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 0.713216139434386 | OK |
| Final L49 occurrence 6 tel_Telu o200k_base token_ratio[0] | 1.90 | data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.90219378427788 | OK |
| Final L53 occurrence 1 NFC changed counts | 20 | verification/diagnostic-recount/summary.json | 20 | OK |
| Final L53 occurrence 2 NFC comparisons: 600 rows × two encodings | 1,200 | verification/diagnostic-recount/raw-byte-counts.csv | 1200 | OK |
| Final L59 occurrence 1 image ordinal | 2 | publication placeholder order | 2 | OK |
| Final L61 occurrence 1 larger sample rows | 1,809 | results/flores-rerun/counts_o200k_base.json | 1809 | OK |
| Final L61 occurrence 2 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Final L61 occurrence 3 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Final L63 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L63 occurrence 2 o200k_base fraction[0] | 39.25 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 39.2482034273079 | OK |
| Final L63 occurrence 3 interval confidence / percentile level | 95 | scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py | 95 | OK |
| Final L63 occurrence 4 o200k_base percentile95[0] | 2.61 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 2.61270903010033 | OK |
| Final L63 occurrence 5 identifier Gemma-3 | 3 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L63 occurrence 6 Gemma-3-1B exceedances[0] | 448 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 448 | OK |
| Final L63 occurrence 7 Gemma-3-1B fraction[0] | 24.77 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 24.7650635710337 | OK |
| Final L63 occurrence 8 Gemma-3-1B wilson95[0] | 22.83 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 22.8308185152919 | OK |
| Final L63 occurrence 9 Gemma-3-1B wilson95[1] | 26.81 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 26.8062556172727 | OK |
| Final L63 occurrence 10 Sarvam-1 exceedances[0] | 25 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 25 | OK |
| Final L63 occurrence 11 Sarvam-1 fraction[0] | 1.38 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 1.38197899391929 | OK |
| Final L63 occurrence 12 Sarvam-1 wilson95[0] | 0.94 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 0.937816659433183 | OK |
| Final L63 occurrence 13 Sarvam-1 wilson95[1] | 2.03 | sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json | 2.03218706365684 | OK |
| Final L67 occurrence 1 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L67 occurrence 2 DeepSeek-V3 quartile 1 n | 453 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 453 | OK |
| Final L67 occurrence 3 Phi-4-mini quartile 1 ratio[0] | 2.026 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.025786418253 | OK |
| Final L67 occurrence 4 o200k_base quartile 1 ratio[1] | 1.987 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.98688076892465 | OK |
| Final L67 occurrence 5 o200k_base quartile 1 ratio[2] | 2.065 | results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.06517982330156 | OK |
| Final L69 occurrence 1 fixed block length | 5 | PLAN.md; dependence-sensitivity/summary.json | 5 | OK |
| Final L69 occurrence 2 fixed block length | 10 | PLAN.md; dependence-sensitivity/summary.json | 10 | OK |
| Final L69 occurrence 3 fixed block length | 20 | PLAN.md; dependence-sensitivity/summary.json | 20 | OK |
| Final L69 occurrence 4 diagnostic bootstrap draws | 5,000 | tokenizer-diagnostics/run.py; dependence-sensitivity/summary.json | 5000 | OK |
| Final L69 occurrence 5 identifier o200k | 200 | results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py | literal label, not a measured quantity | OK |
| Final L69 occurrence 6 exceedance-share lower-bound rule percent | 10 | PLAN.md | 10 | OK |
| Final L71 occurrence 1 reported block length | 20 | dependence-sensitivity/summary.json | 20 | OK |
| Final L71 occurrence 2 block 20 o200k ratio[1] | 1.921 | dependence-sensitivity/summary.json; bootstrap-estimates.npz | 1.9207779544283 | OK |
| Final L71 occurrence 3 block 20 o200k ratio[2] | 1.965 | dependence-sensitivity/summary.json; bootstrap-estimates.npz | 1.96539780033437 | OK |
| Final L71 occurrence 4 block 20 o200k_share[1] | 36.26 | dependence-sensitivity/summary.json; bootstrap-estimates.npz | 36.2631288004422 | OK |
| Final L71 occurrence 5 block 20 o200k_share[2] | 42.23 | dependence-sensitivity/summary.json; bootstrap-estimates.npz | 42.2332780541736 | OK |
| Final L71 occurrence 6 groups with lower bound above double | 7 | verification/recomputed.json; dependence-sensitivity/summary.json | 7 | OK |
| Final L71 occurrence 7 Telugu-count groups | 10 | verification/recomputed.json | 10 | OK |
| Results PNG Sarvam-1 English mean | 30.3 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 30.28634604754008 | OK |
| Results PNG Sarvam-1 Telugu mean | 35.1 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 35.080154781647316 | OK |
| Results PNG Sarvam-1 ratio[0] | 1.16 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.1582828356574433 | OK |
| Results PNG Sarvam-1 ratio[1] | 1.15 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.1470822911110876 | OK |
| Results PNG Sarvam-1 ratio[2] | 1.17 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.169843572561908 | OK |
| Results PNG identifier Sarvam-1 | 1 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG Gemma-3-1B English mean | 26.2 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 26.20342730790492 | OK |
| Results PNG Gemma-3-1B Telugu mean | 46.7 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 46.735212824765064 | OK |
| Results PNG Gemma-3-1B ratio[0] | 1.78 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.7835534365638581 | OK |
| Results PNG Gemma-3-1B ratio[1] | 1.77 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.7672147996906116 | OK |
| Results PNG Gemma-3-1B ratio[2] | 1.80 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.7997258797124964 | OK |
| Results PNG identifier Gemma-3-1B | 3 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG identifier Gemma-3-1B | 1 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG o200k_base English mean | 25.9 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 25.947484798231066 | OK |
| Results PNG o200k_base Telugu mean | 50.4 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 50.40961857379768 | OK |
| Results PNG o200k_base ratio[0] | 1.94 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.94275549116939 | OK |
| Results PNG o200k_base ratio[1] | 1.93 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.9261674717359778 | OK |
| Results PNG o200k_base ratio[2] | 1.96 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 1.959448189285948 | OK |
| Results PNG identifier o200k_base | 200 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG Mistral-Nemo (Tekken) English mean | 26.9 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 26.858485351022665 | OK |
| Results PNG Mistral-Nemo (Tekken) Telugu mean | 61.2 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 61.182974018794916 | OK |
| Results PNG Mistral-Nemo (Tekken) ratio[0] | 2.28 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.2779755901784426 | OK |
| Results PNG Mistral-Nemo (Tekken) ratio[1] | 2.26 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.2580231331975287 | OK |
| Results PNG Mistral-Nemo (Tekken) ratio[2] | 2.30 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.2975386522804704 | OK |
| Results PNG Gemma-2-2B English mean | 26.1 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 26.14317302377004 | OK |
| Results PNG Gemma-2-2B Telugu mean | 75.4 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 75.38308457711443 | OK |
| Results PNG Gemma-2-2B ratio[0] | 2.88 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.8834711268052353 | OK |
| Results PNG Gemma-2-2B ratio[1] | 2.86 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.8571634068203853 | OK |
| Results PNG Gemma-2-2B ratio[2] | 2.91 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 2.9091646220534715 | OK |
| Results PNG identifier Gemma-2-2B | 2 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG identifier Gemma-2-2B | 2 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG DeepSeek-V3 English mean | 26.1 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 26.10116086235489 | OK |
| Results PNG DeepSeek-V3 Telugu mean | 98.6 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 98.6440022111664 | OK |
| Results PNG DeepSeek-V3 ratio[0] | 3.78 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 3.7792955926890737 | OK |
| Results PNG DeepSeek-V3 ratio[1] | 3.75 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 3.746243065372389 | OK |
| Results PNG DeepSeek-V3 ratio[2] | 3.81 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 3.8121344569437468 | OK |
| Results PNG identifier DeepSeek-V3 | 3 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG Granite-3.3-2B English mean | 31.6 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 31.621890547263682 | OK |
| Results PNG Granite-3.3-2B Telugu mean | 157.9 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 157.8783858485351 | OK |
| Results PNG Granite-3.3-2B ratio[0] | 4.99 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 4.9926928186840085 | OK |
| Results PNG Granite-3.3-2B ratio[1] | 4.94 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 4.9420246394961795 | OK |
| Results PNG Granite-3.3-2B ratio[2] | 5.04 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 5.043085495231785 | OK |
| Results PNG identifier Granite-3.3-2B | 3.3 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG identifier Granite-3.3-2B | 2 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG Qwen3-1.7B English mean | 26.7 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 26.657269209508016 | OK |
| Results PNG Qwen3-1.7B Telugu mean | 187.6 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 187.5721393034826 | OK |
| Results PNG Qwen3-1.7B ratio[0] | 7.04 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 7.036434896211351 | OK |
| Results PNG Qwen3-1.7B ratio[1] | 6.96 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 6.963394978042566 | OK |
| Results PNG Qwen3-1.7B ratio[2] | 7.11 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 7.106588611302689 | OK |
| Results PNG identifier Qwen3-1.7B | 3 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG identifier Qwen3-1.7B | 1.7 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG cl100k_base English mean | 26.2 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 26.238253178551687 | OK |
| Results PNG cl100k_base Telugu mean | 218.6 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 218.5787728026534 | OK |
| Results PNG cl100k_base ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.33053829137259 | OK |
| Results PNG cl100k_base ratio[1] | 8.25 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.250332574169699 | OK |
| Results PNG cl100k_base ratio[2] | 8.41 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.4085685885694 | OK |
| Results PNG identifier cl100k_base | 100 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG Llama-3.2-1B English mean | 26.2 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 26.229408512990602 | OK |
| Results PNG Llama-3.2-1B Telugu mean | 218.6 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 218.5732448866777 | OK |
| Results PNG Llama-3.2-1B ratio[0] | 8.33 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.333136630908976 | OK |
| Results PNG Llama-3.2-1B ratio[1] | 8.25 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.253108757412084 | OK |
| Results PNG Llama-3.2-1B ratio[2] | 8.41 | results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json | 8.411372736402248 | OK |
| Results PNG identifier Llama-3.2-1B | 3.2 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG identifier Llama-3.2-1B | 1 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Results PNG sample size | 1809 | results/flores-rerun/summary.json; scripts/flores_rerun_analyze.py | 1809 | OK |
| Results PNG subtitle confidence | 95 | results/flores-rerun/summary.json; scripts/flores_rerun_analyze.py | 95 | OK |
| Results PNG column confidence | 95 | results/flores-rerun/summary.json; scripts/flores_rerun_analyze.py | 95 | OK |
| Risk PNG Sarvam-1 corpus_ratio | 1.16 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1.1582828356574433 | OK |
| Risk PNG Sarvam-1 exceedances | 25 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 25 | OK |
| Risk PNG Sarvam-1 n | 1809 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1809 | OK |
| Risk PNG Sarvam-1 fraction_percent | 1.38 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1.3819789939192924 | OK |
| Risk PNG Sarvam-1 lower_percent | 0.94 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 0.9378166594331834 | OK |
| Risk PNG Sarvam-1 upper_percent | 2.03 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 2.0321870636568407 | OK |
| Risk PNG Sarvam-1 percentile95 | 1.63 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1.628947368421052 | OK |
| Risk PNG identifier Sarvam-1 | 1 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Risk PNG Gemma-3-1B corpus_ratio | 1.78 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1.7835534365638581 | OK |
| Risk PNG Gemma-3-1B exceedances | 448 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 448 | OK |
| Risk PNG Gemma-3-1B n | 1809 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1809 | OK |
| Risk PNG Gemma-3-1B fraction_percent | 24.77 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 24.76506357103372 | OK |
| Risk PNG Gemma-3-1B lower_percent | 22.83 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 22.830818515291913 | OK |
| Risk PNG Gemma-3-1B upper_percent | 26.81 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 26.80625561727271 | OK |
| Risk PNG Gemma-3-1B percentile95 | 2.47 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 2.4698529411764705 | OK |
| Risk PNG identifier Gemma-3-1B | 3 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Risk PNG identifier Gemma-3-1B | 1 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Risk PNG o200k_base corpus_ratio | 1.94 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1.94275549116939 | OK |
| Risk PNG o200k_base exceedances | 710 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 710 | OK |
| Risk PNG o200k_base n | 1809 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1809 | OK |
| Risk PNG o200k_base fraction_percent | 39.25 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 39.24820342730791 | OK |
| Risk PNG o200k_base lower_percent | 37.02 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 37.0230714850325 | OK |
| Risk PNG o200k_base upper_percent | 41.52 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 41.518902050090865 | OK |
| Risk PNG o200k_base percentile95 | 2.61 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 2.612709030100334 | OK |
| Risk PNG identifier o200k_base | 200 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Risk PNG Qwen3-1.7B corpus_ratio | 7.04 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 7.036434896211351 | OK |
| Risk PNG Qwen3-1.7B exceedances | 1808 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1808 | OK |
| Risk PNG Qwen3-1.7B n | 1809 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1809 | OK |
| Risk PNG Qwen3-1.7B fraction_percent | 99.94 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 99.94472084024324 | OK |
| Risk PNG Qwen3-1.7B lower_percent | 99.69 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 99.68753211705825 | OK |
| Risk PNG Qwen3-1.7B upper_percent | 99.99 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 99.99024120436088 | OK |
| Risk PNG Qwen3-1.7B percentile95 | 9.71 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 9.710052910052909 | OK |
| Risk PNG identifier Qwen3-1.7B | 3 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Risk PNG identifier Qwen3-1.7B | 1.7 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Risk PNG cl100k_base corpus_ratio | 8.33 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 8.33053829137259 | OK |
| Risk PNG cl100k_base exceedances | 1808 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1808 | OK |
| Risk PNG cl100k_base n | 1809 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 1809 | OK |
| Risk PNG cl100k_base fraction_percent | 99.94 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 99.94472084024324 | OK |
| Risk PNG cl100k_base lower_percent | 99.69 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 99.68753211705825 | OK |
| Risk PNG cl100k_base upper_percent | 99.99 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 99.99024120436088 | OK |
| Risk PNG cl100k_base percentile95 | 11.38 | sentence-budget-risk/render.py; summary.json → verification/recomputed.json | 11.375959079283884 | OK |
| Risk PNG identifier cl100k_base | 100 | results/flores-rerun/counts_*.json: meta.name | literal label | OK |
| Risk PNG header threshold | 2 | sentence-budget-risk/render.py; run.py | 2 | OK |
| Risk PNG header confidence | 95 | sentence-budget-risk/render.py; run.py | 95 | OK |
| Risk PNG percentile label | 95 | sentence-budget-risk/render.py; run.py | 95 | OK |
| Risk PNG footer n | 1809 | sentence-budget-risk/render.py; run.py | 1809 | OK |
| Risk PNG footer threshold | 2 | sentence-budget-risk/render.py; run.py | 2 | OK |
| Starting length PNG Sarvam-1 quartile 1 ratio[0] | 1.1995338 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1995337995337996 | OK |
| Starting length PNG Sarvam-1 quartile 1 ratio[1] | 1.17336549 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.173365492011242 | OK |
| Starting length PNG Sarvam-1 quartile 1 ratio[2] | 1.22656084 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.2265608357019695 | OK |
| Starting length PNG Sarvam-1 quartile 2 ratio[0] | 1.21059333 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.2105933282403871 | OK |
| Starting length PNG Sarvam-1 quartile 2 ratio[1] | 1.18581851 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1858185069473333 | OK |
| Starting length PNG Sarvam-1 quartile 2 ratio[2] | 1.23613819 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.2361381925058186 | OK |
| Starting length PNG Sarvam-1 quartile 3 ratio[0] | 1.13479452 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1347945205479453 | OK |
| Starting length PNG Sarvam-1 quartile 3 ratio[1] | 1.11340534 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1134053446014736 | OK |
| Starting length PNG Sarvam-1 quartile 3 ratio[2] | 1.15719756 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1571975595849013 | OK |
| Starting length PNG Sarvam-1 quartile 4 ratio[0] | 1.12664548 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1266454834316841 | OK |
| Starting length PNG Sarvam-1 quartile 4 ratio[1] | 1.10818032 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1081803235639363 | OK |
| Starting length PNG Sarvam-1 quartile 4 ratio[2] | 1.14543656 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.1454365621378344 | OK |
| Length PNG identifier Sarvam-1 | 1 | tokenizer-diagnostics/render.py | literal label | OK |
| Starting length PNG o200k_base quartile 1 ratio[0] | 2.02578642 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.025786418253004 | OK |
| Starting length PNG o200k_base quartile 1 ratio[1] | 1.98688077 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.9868807689246542 | OK |
| Starting length PNG o200k_base quartile 1 ratio[2] | 2.06517982 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.065179823301559 | OK |
| Starting length PNG o200k_base quartile 2 ratio[0] | 2.02336817 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.0233681719581935 | OK |
| Starting length PNG o200k_base quartile 2 ratio[1] | 1.98778397 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.9877839726202424 | OK |
| Starting length PNG o200k_base quartile 2 ratio[2] | 2.05857491 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 2.0585749143936245 | OK |
| Starting length PNG o200k_base quartile 3 ratio[0] | 1.91016378 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.9101637764932562 | OK |
| Starting length PNG o200k_base quartile 3 ratio[1] | 1.87891546 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.8789154610941776 | OK |
| Starting length PNG o200k_base quartile 3 ratio[2] | 1.94264224 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.9426422367875484 | OK |
| Starting length PNG o200k_base quartile 4 ratio[0] | 1.88213062 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.882130624778552 | OK |
| Starting length PNG o200k_base quartile 4 ratio[1] | 1.85420436 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.8542043645891098 | OK |
| Starting length PNG o200k_base quartile 4 ratio[2] | 1.9102286 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 1.9102286030664137 | OK |
| Length PNG identifier o200k_base | 200 | tokenizer-diagnostics/render.py | literal label | OK |
| Starting length PNG Qwen3-1.7B quartile 1 ratio[0] | 7.44281176 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.442811755361398 | OK |
| Starting length PNG Qwen3-1.7B quartile 1 ratio[1] | 7.28428749 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.284287491229077 | OK |
| Starting length PNG Qwen3-1.7B quartile 1 ratio[2] | 7.60505052 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.605050516172884 | OK |
| Starting length PNG Qwen3-1.7B quartile 2 ratio[0] | 7.41527952 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.415279515058212 | OK |
| Starting length PNG Qwen3-1.7B quartile 2 ratio[1] | 7.27408479 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.2740847909036255 | OK |
| Starting length PNG Qwen3-1.7B quartile 2 ratio[2] | 7.55758028 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.557580282834585 | OK |
| Starting length PNG Qwen3-1.7B quartile 3 ratio[0] | 6.86111111 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 6.861111111111111 | OK |
| Starting length PNG Qwen3-1.7B quartile 3 ratio[1] | 6.73023326 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 6.7302332616362595 | OK |
| Starting length PNG Qwen3-1.7B quartile 3 ratio[2] | 6.99473629 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 6.994736293657162 | OK |
| Starting length PNG Qwen3-1.7B quartile 4 ratio[0] | 6.76380298 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 6.763802978235968 | OK |
| Starting length PNG Qwen3-1.7B quartile 4 ratio[1] | 6.63403982 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 6.634039819843215 | OK |
| Starting length PNG Qwen3-1.7B quartile 4 ratio[2] | 6.89313443 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 6.893134434216289 | OK |
| Length PNG identifier Qwen3-1.7B | 3 | tokenizer-diagnostics/render.py | literal label | OK |
| Length PNG identifier Qwen3-1.7B | 1.7 | tokenizer-diagnostics/render.py | literal label | OK |
| Starting length PNG cl100k_base quartile 1 ratio[0] | 8.77360257 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.773602567531425 | OK |
| Starting length PNG cl100k_base quartile 1 ratio[1] | 8.59999933 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.599999329938354 | OK |
| Starting length PNG cl100k_base quartile 1 ratio[2] | 8.94795732 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.947957316529338 | OK |
| Starting length PNG cl100k_base quartile 2 ratio[0] | 8.75857366 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.758573655494933 | OK |
| Starting length PNG cl100k_base quartile 2 ratio[1] | 8.59985617 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.599856170081406 | OK |
| Starting length PNG cl100k_base quartile 2 ratio[2] | 8.91648451 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.916484505800547 | OK |
| Starting length PNG cl100k_base quartile 3 ratio[0] | 8.1178662 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.1178662016487 | OK |
| Starting length PNG cl100k_base quartile 3 ratio[1] | 7.96563203 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.965632026049541 | OK |
| Starting length PNG cl100k_base quartile 3 ratio[2] | 8.26919546 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.269195461799804 | OK |
| Starting length PNG cl100k_base quartile 4 ratio[0] | 8.03688549 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.036885485473782 | OK |
| Starting length PNG cl100k_base quartile 4 ratio[1] | 7.895782 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 7.8957820033605834 | OK |
| Starting length PNG cl100k_base quartile 4 ratio[2] | 8.17712212 | tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json | 8.1771221211544 | OK |
| Length PNG identifier cl100k_base | 100 | tokenizer-diagnostics/render.py | literal label | OK |
| Length PNG footer | 453 | tokenizer-diagnostics/summary.json; render.py | 453 | OK |
| Length PNG footer | 452 | tokenizer-diagnostics/summary.json; render.py | 452 | OK |
| Length PNG footer | 452 | tokenizer-diagnostics/summary.json; render.py | 452 | OK |
| Length PNG footer | 452 | tokenizer-diagnostics/summary.json; render.py | 452 | OK |
| Length PNG footer | 95 | tokenizer-diagnostics/summary.json; render.py | 95 | OK |
| Length PNG axis tick | 1 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 1 | OK |
| Length PNG axis tick | 1.2 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 1.2 | OK |
| Length PNG axis tick | 1.4 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 1.4 | OK |
| Length PNG axis tick | 1.6 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 1.6 | OK |
| Length PNG axis tick | 1.8 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 1.8 | OK |
| Length PNG axis tick | 2 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 2 | OK |
| Length PNG axis tick | 2.2 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 2.2 | OK |
| Length PNG axis tick | 2 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 2 | OK |
| Length PNG axis tick | 3 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 3 | OK |
| Length PNG axis tick | 4 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 4 | OK |
| Length PNG axis tick | 5 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 5 | OK |
| Length PNG axis tick | 6 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 6 | OK |
| Length PNG axis tick | 7 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 7 | OK |
| Length PNG axis tick | 8 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 8 | OK |
| Length PNG axis tick | 9 | tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks | 9 | OK |
| Starting: two samples | 2 | data/sentences.json; results/flores-rerun/counts_*.json | 2 | OK |
| Starting: four quartiles | 4 | tokenizer-diagnostics/run.py | 4 | OK |
| Final: four length groups | 4 | tokenizer-diagnostics/run.py | 4 | OK |
| Both: twice/double threshold | 2 | PLAN.md; sentence-budget-risk/run.py | 2 | OK |
| Both: two means in ratio | 2 | scripts/flores_rerun_analyze.py | 2 | OK |
| Both: original registration same minute | 1 | RESULTS_flores_rerun.md; README.md; issues-found/03-counts-are-not-cost-or-tokenizer-identity.md | 1 | OK |
