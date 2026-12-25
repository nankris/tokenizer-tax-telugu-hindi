# Progress — replication-nov

- 2026-11-10 16:42 IST: Folder created. Code-mixed set frozen (71 items, sha256 7a2f2216a9233cbc200b290b3a1e862583ece155d7d69386fc1697f23618a0fa). README decision rules written before any counts in this folder. FLORES data symlinked from the October tree (read-only).
- Next: run count_tokens.py, then analyze + charts + draft.
- 2026-11-10 16:43–16:48 IST: All 16 tokenizers counted (10 distinct). H1 PROVEN 10/10, H2 PROVEN on Qwen3 (R_te − R_tenglish = 4.91 [4.70, 5.13]), H3 identical across the three local Qwen3 GGUFs.
- 2026-11-10 16:50–16:54 IST: Charts, table PNGs, blog/DRAFT.md, blog/substack_paste.html (6 images).
- 2026-11-10 17:35–17:38 IST: Added German (FLORES-200 deu_Latn, same 1,809-row slice) on all 16 tokenizers. devtest extracted from the same flores200.tar.gz (sha256 in data/flores_deu/). H1–H3 unchanged. Distinct DE÷EN: Gemma-2 1.25 [1.24, 1.26] … Granite 1.61 [1.60, 1.63]; Qwen3 1.55 [1.54, 1.56]; Sarvam 2.18 [2.16, 2.20] (the exception). UTF-8 bytes 1.19 [1.18, 1.19]. Charts, table, DRAFT.md, and substack_paste.html regenerated.
