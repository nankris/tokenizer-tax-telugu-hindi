# Counts, pricing language, and dependence assumptions

## Findings

The starting publication candidate called Hindi “cheaper” in every configuration. The saved outputs establish fewer text tokens, not lower cross-provider prices. The final wording is “uses fewer tokens”. No price measurements were added.

Sentence bootstrap and Wilson intervals assume independent rows. The count arrays lack document identifiers, so they cannot establish document-level uncertainty. A frozen circular block sensitivity analysis now checks local dependence at block lengths 5, 10 and 20. The primary o200k conclusion survives every setting. At length 20 its corpus-ratio interval is [1.920778, 1.965398] and its above-double share interval is [0.362631, 0.422333]. The publication explicitly says this is a sensitivity check, not a document bootstrap.

## Numerical audit

All 462 audit entries checked, including 269 numeric occurrences across starting/final prose, both table sources, captions, and the retired length plot. No numeric mismatches found. Original byte/NFC recount, paired sensitivity intervals, corpus intervals and sentence exceedance statistics reproduce. See [audit](../verification/number_audit_2026-10-26.md) and [control](../dependence-sensitivity/README.md).

## Status

Wording corrected; dependence limitation made explicit and tested within available saved outputs. No counting or interval bug found. Historical raw data and results are preserved. The full larger-sample text is absent locally, so this audit verifies its saved count arrays rather than independently recounting that corpus. The original small-sample text was fully recounted.
