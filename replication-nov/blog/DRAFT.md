# Telugu Costs 7× the Tokens of English on Qwen3. German Costs 1.55×. On Sarvam, That Flipped.
### I recounted 1,809 FLORES sentences in English, Telugu, Hindi, and German, plus a 71-item code-mixed set, on 10 distinct open tokenizers. The tax tracks the vocabulary, not non-English as such.

Code and results: https://github.com/nankris/tokenizer-tax-telugu-hindi

A FLORES sentence that Qwen3 splits into about 27 tokens in English takes about 188 in Telugu, with the tokenizer unchanged. That is a 7.04× tax, with a 95% interval of 6.96× to 7.11×. Hindi sits in between, at 4.44×. German, from the same FLORES-200 slice, lands at 1.55× [1.54, 1.56].

I already knew the Telugu pattern existed. In late October I had counted a similar slice and seen two clusters: newer, broader vocabularies staying under 2×, and older or English-heavy ones jumping well past it. This run is a replication of that split, including Qwen3. Two things I had not measured then are new: whether the three local Qwen3 GGUF vocabularies in this series are the same tokenizer, and a frozen 71-item set of informal, Hyderabad-daily sentences written in English, formal Telugu, formal Hindi, romanized Tenglish, and romanized Hinglish.

After that first draft, I added German as a post-hoc, high-resource, Latin-script control (not part of the pre-registered rules) on the same 1,809 sentence-aligned FLORES rows. If “non-English” were the whole story, German should have been expensive too. It was not, except on the one Indic-first vocabulary in the set.

The headline is not that “Telugu is expensive.” It is that the bill depends on who built the vocabulary — and that writing Tenglish is not a free escape hatch on every model.

## What I counted

The replication slice is FLORES-200 (`dev`, plus `devtest` from row 200 onward): 1,809 sentence-aligned rows, so “the same meaning” is guaranteed by construction. Languages in the primary table are English, Telugu, Hindi, and German (`deu_Latn`). Tamil, Kannada, Malayalam, Bengali, and Marathi were counted too and live in `results/`; they are descriptive, not part of the decision rules. German was not part of the pre-registered H1–H3 rules; it is a post-hoc control.

The new set is 71 original five-way parallels, hashed before any token was counted (`data/code_mixed.sha256`). It is informal and local — OTP, metro, tiffin, current bill — not Wikipedia prose.

I loaded tokenizer files only. No model weights, no GPU, no API bills. Special tokens were left off. The ratio for language L is mean tokens in L divided by mean tokens in English, with a paired bootstrap over sentence indices (10,000 draws, seed 20261110). Two tokenizers that produced identical Telugu counts on all 1,809 FLORES sentences were treated as one distinct vocabulary. The first-listed name was kept.

Ten distinct subword tokenizers loaded. Five others matched one of those ten exactly on Telugu: the 1.7B and 4B-Instruct-2507 Qwen3 files matched Qwen3-0.6B; gpt-oss and Phi-4-mini matched `o200k_base` (Phi-4-mini reports a vocab of 200,029 versus 200,019, but the Telugu counts did not differ by a single sentence); SmolLM3-3B matched Llama-3.2. The German counts followed the same merges.

## The tax is a vocabulary property, not a law of the script

![Telugu-to-English token ratios by tokenizer](../charts/telugu_ratio_by_tokenizer.png)

![FLORES token-tax table](../charts/table_flores.png)

On this slice, the distinct tokenizers fall into two clusters that the 2× line separates cleanly for Telugu:

- Under 2×: Sarvam-1 at 1.16× [1.15, 1.17], Gemma 3 at 1.78× [1.77, 1.80], and `o200k_base` at 1.94× [1.93, 1.96].
- Over 2×: Mistral-Nemo at 2.28×, Gemma 2 at 2.88×, DeepSeek-V3 at 3.78×, Granite 3.3 at 4.99×, Qwen3 at 7.04×, and both `cl100k_base` and Llama-3.2 at 8.33×.

Those Telugu intervals all sit clear of 2.0. The pre-registered replication rule asked whether every overlapping distinct tokenizer stayed on the same side of 2× as in the October run. All ten did. Verdict: **PROVEN**.

Vocab size alone does not explain the split. Sarvam-1 has 68,096 tokens and the lowest Telugu count, 35.1 per sentence. Granite 3.3 has 49,159 tokens and needs 157.9. Gemma 2 and Gemma 3 both have large vocabularies; only Gemma 3 lands under 2×. The likelier explanation is how much of the vocabulary was spent on Indic scripts.

A raw UTF-8 byte baseline sits at 2.69× [2.67, 2.71] for Telugu. Several “modern” tokenizers are worse than bytes-per-character would suggest, because they shatter Telugu into many short pieces. Four tokenizers beat the byte ratio; Sarvam by the most.

The three Qwen3 GGUFs in this series — 0.6B, 1.7B, and 4B-Instruct-2507 — agreed on every Telugu sentence. If you are paying the 7× tax in a Qwen3 agent, changing the size of the Qwen3 checkpoint does not change the tokenizer.

## German is a mild tax on most vocabularies. Sarvam is the exception.

![German, Hindi, and Telugu ratios](../charts/hindi_vs_telugu_ratio.png)

German is the useful control here: high-resource, Latin script, professional FLORES translations of the same 1,809 sentences. On nine of the ten distinct tokenizers, the German/English ratio sits in a narrow band, from Gemma 2 at 1.25× [1.24, 1.26] to Granite 3.3 at 1.61× [1.60, 1.63]. Qwen3, which charged 7.04× for Telugu, charged 1.55× [1.54, 1.56] for German. `cl100k_base` went from 8.33× on Telugu to 1.58× [1.57, 1.59] on German. Llama-3.2 did the same: 8.33× down to 1.57× [1.56, 1.59].

The UTF-8 byte ratio for German is only 1.19× [1.18, 1.19] (151.2 bytes per sentence versus 127.5 for English). So most of that 1.25–1.61 band is a mild tokenizer overlay on text that is already slightly longer than English. It is not in the same league as a 7× Telugu bill.

Sarvam-1 is the exception, and it is the interesting one. Formal Telugu on Sarvam is 1.16×; Hindi is 1.15×; German is 2.18× [2.16, 2.20]. An Indic-first 68k vocabulary can make a high-resource Latin language the expensive one. That is the same vocabulary-allocation story as the Qwen3 Telugu tax, pointed in the other direction.

Hindi is still not “Indic, therefore expensive.” On every distinct tokenizer, the Hindi/English ratio is at or below the Telugu/English ratio (on Sarvam the two are effectively tied), and on most of them Hindi is also above German. The gap is small on Gemma 3 (Hindi 1.31×, German 1.32× — the intervals almost sit on top of each other) and large on Llama-3.2 (Hindi 2.53×, Telugu 8.33×, German 1.57×). `cl100k_base` and Llama-3.2 are almost interchangeable on Telugu; they are not on Hindi. Llama appears to have reserved more room for Devanagari than for Telugu script. “Indic” is not one tax bracket, and “non-English” is not one either.

## Code-mixing shrinks the Qwen3 bill. On Sarvam, it raises it.

The FLORES text is formal and translated from English. I wanted a second, informal measurement that I had not already seen. On the 71-item set, Qwen3 uses 95.2 tokens for formal Telugu and 19.9 tokens for romanized Tenglish of the same meaning, against 15.3 tokens of English. The ratios are 6.22× and 1.30×. Those ratios differ by 4.91 [4.70, 5.13], entirely above zero. The pre-registered claim for Qwen3 — Tenglish is cheaper than formal Telugu on this set — is **PROVEN**.

![Code-mixed token counts](../charts/code_mixed_tokens.png)

![Code-mixed table](../charts/table_code_mixed.png)

That is the practical escape hatch many of us already use: write the WhatsApp sentence in Latin letters and the English-heavy tokenizer stops fragmenting it. `cl100k_base` shows the same move, from 7.18× down to 1.30×.

Sarvam does the opposite. Formal Telugu is 1.20× English; Tenglish is 1.43×. Those ratios differ by −0.23 [−0.31, −0.15]. Hinglish is worse still relative to Devanagari Hindi (1.62× vs 1.09×). An Indic-first vocabulary is already comfortable with Telugu script. Romanizing the same sentence can cost *more* tokens, not fewer.

I did not pre-register a Sarvam reversal. I am reporting it because the same 71 sentences produced it, and because the usual advice — “just write Tenglish” — is tokenizer-dependent in a way the FLORES table already hinted at. The German control says the same thing in a different direction: Sarvam’s compactness does not generalize to a high-resource Latin language.

![Pre-registered verdicts](../charts/table_verdicts.png)

## How I ran this

Counts ran on this box's CPU, in Python, with `tiktoken` for `o200k_base` and `cl100k_base` and Hugging Face tokenizer files for everything else. The first `tiktoken` job hung on a download from Azure Blob Storage; I fetched the two encoding files with curl, cached them under `data/tiktoken-cache/`, and reran without hitting the network for those vocabularies. German `dev` was already in the local FLORES tree; `devtest` had not been extracted in the earlier Indic-only unpack, so I took `deu_Latn.devtest` from the same `flores200.tar.gz` (the official FLORES-200 release at `https://dl.fbaipublicfiles.com/nllb/flores200_dataset.tar.gz`). The on-disk `deu_Latn.dev` matched the tarball byte-for-byte. Reproduce with `scripts/count_tokens.py`, `scripts/count_german.py`, and `scripts/analyze.py`. The FLORES data is CC-BY-SA-4.0. The code-mixed set is in `data/code_mixed.json`.

## What this does not say

FLORES is Wikipedia-style text translated from English. It is not spoken Telugu, and it is not code-mixed. The 71-item set is mine, informal, and small; the intervals there are wider than on FLORES, and I would not treat those 71 sentences as a general corpus of Tenglish.

German was added after the first version of this draft. It uses the same slice and the same tokenizers, but it was not part of the pre-registered hypotheses. I am using it as a control, not as a new decision rule.

Token counts are a proxy for context use and a stand-in for billed tokens. They are not a quality score. A model can tokenize Telugu compactly and still be a poor Telugu model, or the reverse. A low German ratio does not mean a model is good at German.

I had read the October results before starting this folder, so the 2× replication rule is not a blind pre-registration. The code-mixed set and the Qwen3 GGUF identity check were new, and their rules were written before those counts.

Phi-4-mini and `o200k_base` were merged under the Telugu-identity rule even though their reported vocab sizes differ by ten. The rule followed the counts, not the label. Their German counts matched as well.

## How to read this if you ship in these languages

If your stack is Qwen3, Llama 3, or GPT-4-era `cl100k_base`, a Telugu user fills an 8k context window several times faster than an English user with the same meaning — and several times faster than a German user too. You will truncate sooner, pay more, and hit latency earlier. Switching from Qwen3-0.6B to Qwen3-4B will not fix that. Changing the tokenizer can.

If you are choosing a model for Telugu or Hindi first, look at the vocabulary, not just the parameter count. Sarvam-1’s 68k vocab beat several 200k-class tokenizers on Telugu and Hindi because the slots were spent in the right place. The same vocabulary is the *worst* German tokenizer in this set, at 2.18×. Compactness is not a universal property of a small, language-specialized vocab; it is a property of which scripts got the slots.

And if you were planning to “just use Tenglish” to dodge the tax, measure it on the tokenizer you actually run. On Qwen3 that advice holds. On Sarvam it can go the other way.

*Editor notes (remove before publishing): quality bar Towards AI; drafts only, never publish from this folder. Charts in replication-nov/charts/. Replication of the October FLORES run plus a new code-mixed set, plus a post-hoc German (deu_Latn) FLORES control. All figures from results/summary.json, seed 20261110, n_boot=10000. Do not treat German as pre-registered.*
