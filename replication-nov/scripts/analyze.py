#!/usr/bin/env python3
"""Bootstrap CIs and pre-registered verdicts. Real counts only."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
COUNTS = ROOT / "results" / "counts"
OUT = ROOT / "results"
SEED = 20261110
N_BOOT = 10_000

# the October rerun sides of 2.0 for overlapping names (replication reference)
ABOVE_2 = {
    "cl100k_base", "Qwen3-0.6B", "Qwen3-1.7B", "Qwen3-4B-Instruct-2507",
    "Gemma-2-2B", "Llama-3.2-1B", "Mistral-Nemo", "DeepSeek-V3", "Granite-3.3-2B",
    "SmolLM3-3B",  # merged into Llama-3.2 in the October rerun; still expect above if distinct
}
BELOW_2 = {
    "o200k_base", "Gemma-3-1B", "Sarvam-1", "gpt-oss", "Phi-4-mini",
}
# gpt-oss and Phi-4 were merged into o200k in the October rerun

PRIMARY_FLORES = ("eng_Latn", "tel_Telu", "hin_Deva")


TOKENIZER_ORDER = [
    "o200k_base", "cl100k_base", "Qwen3-0.6B", "Qwen3-1.7B", "Qwen3-4B-Instruct-2507",
    "Gemma-3-1B", "Gemma-2-2B", "Llama-3.2-1B", "Mistral-Nemo", "DeepSeek-V3",
    "gpt-oss", "Phi-4-mini", "Sarvam-1", "SmolLM3-3B", "Granite-3.3-2B", "utf8-bytes",
]

def load_ok():
    recs = []
    for p in COUNTS.glob("*.json"):
        recs.append(json.loads(p.read_text()))
    rank = {n: i for i, n in enumerate(TOKENIZER_ORDER)}
    recs.sort(key=lambda r: rank.get(r["meta"]["name"], 1000))
    return recs


def boot_ratio(a: np.ndarray, b: np.ndarray, rng: np.random.Generator):
    """R = mean(a)/mean(b), paired bootstrap over indices."""
    n = len(a)
    idx = rng.integers(0, n, size=(N_BOOT, n))
    ra = a[idx].mean(axis=1)
    rb = b[idx].mean(axis=1)
    # guard zero
    ratios = ra / np.clip(rb, 1e-12, None)
    point = a.mean() / b.mean()
    lo, hi = np.quantile(ratios, [0.025, 0.975])
    return float(point), float(lo), float(hi)


def boot_diff_of_ratios(a: np.ndarray, b: np.ndarray, c: np.ndarray, d: np.ndarray, rng):
    """CI for mean(a)/mean(b) - mean(c)/mean(d), paired on the same indices."""
    n = len(a)
    idx = rng.integers(0, n, size=(N_BOOT, n))
    r1 = a[idx].mean(axis=1) / np.clip(b[idx].mean(axis=1), 1e-12, None)
    r2 = c[idx].mean(axis=1) / np.clip(d[idx].mean(axis=1), 1e-12, None)
    diffs = r1 - r2
    point = a.mean() / b.mean() - c.mean() / d.mean()
    lo, hi = np.quantile(diffs, [0.025, 0.975])
    return float(point), float(lo), float(hi)


def main():
    recs = load_ok()
    status = json.loads((OUT / "load_status.json").read_text()) if (OUT / "load_status.json").exists() else {}

    # FLORES
    flores_rows = []
    tel_vectors = {}  # name -> np array of tel counts (for dedup)
    for rec in recs:
        name = rec["meta"]["name"]
        fl = rec["flores"]
        en = np.asarray(fl["eng_Latn"], dtype=float)
        tel = np.asarray(fl["tel_Telu"], dtype=float)
        hin = np.asarray(fl["hin_Deva"], dtype=float)
        tel_vectors[name] = tel.astype(int)
        n = len(en)
        rng = np.random.default_rng(SEED)
        r_te, te_lo, te_hi = boot_ratio(tel, en, rng)
        r_hi, hi_lo, hi_hi = boot_ratio(hin, en, rng)
        deu = np.asarray(fl["deu_Latn"], dtype=float) if "deu_Latn" in fl else None
        if deu is not None:
            r_de, de_lo, de_hi = boot_ratio(deu, en, rng)
        else:
            r_de = de_lo = de_hi = None
        # tokens/byte if we have utf-8? computed from the sentences only in charts if needed.
        row = {
            "name": name,
            "kind": rec["meta"]["kind"],
            "spec": rec["meta"]["spec"],
            "vocab": rec["meta"].get("vocab"),
            "n": n,
            "en_mean": float(en.mean()),
            "te_mean": float(tel.mean()),
            "hi_mean": float(hin.mean()),
            "de_mean": (float(deu.mean()) if deu is not None else None),
            "r_te": r_te, "r_te_lo": te_lo, "r_te_hi": te_hi,
            "r_hi": r_hi, "r_hi_lo": hi_lo, "r_hi_hi": hi_hi,
            "r_de": r_de, "r_de_lo": de_lo, "r_de_hi": de_hi,
        }
        # extras
        extras = {}
        for lg, key in [("tam","tam_Taml"),("kan","kan_Knda"),("mal","mal_Mlym"),("ben","ben_Beng"),("mar","mar_Deva")]:
            if key in fl:
                arr = np.asarray(fl[key], dtype=float)
                r, lo, hi = boot_ratio(arr, en, rng)
                extras[lg] = {"mean": float(arr.mean()), "r": r, "lo": lo, "hi": hi}
        row["extras"] = extras
        flores_rows.append(row)

    # dedup on identical Telugu vectors (exclude utf8-bytes from the vote set)
    distinct = []
    merged_into = {}
    kept_vecs = []  # list of (name, vec) for distinct subword tokenizers
    for row in flores_rows:
        name = row["name"]
        if row["kind"] == "bytes":
            row["distinct"] = False
            row["merged_into"] = None
            continue
        vec = tel_vectors[name]
        found = None
        for kn, kv in kept_vecs:
            if np.array_equal(vec, kv):
                found = kn
                break
        if found:
            row["distinct"] = False
            row["merged_into"] = found
            merged_into[name] = found
        else:
            row["distinct"] = True
            row["merged_into"] = None
            kept_vecs.append((name, vec))
            distinct.append(name)

    # H1
    h1_items = []
    flips = 0
    holds = 0
    for row in flores_rows:
        name = row["name"]
        if not row.get("distinct"):
            continue
        if name in ABOVE_2:
            expected = "above"
        elif name in BELOW_2:
            expected = "below"
        else:
            continue
        lo, hi = row["r_te_lo"], row["r_te_hi"]
        if lo > 2.0:
            side = "above"
        elif hi < 2.0:
            side = "below"
        else:
            side = "straddles"
        ok = side == expected
        if ok:
            holds += 1
        else:
            flips += 1
        h1_items.append({"name": name, "expected": expected, "side": side, "r": row["r_te"], "lo": lo, "hi": hi, "hold": ok})
    if flips >= 2:
        h1 = "DISPROVEN"
    elif holds == len(h1_items) and h1_items:
        h1 = "PROVEN"
    else:
        h1 = "INCONCLUSIVE"

    # H3: three Qwen GGUF/HF vocabs
    qnames = ["Qwen3-0.6B", "Qwen3-1.7B", "Qwen3-4B-Instruct-2507"]
    present = [n for n in qnames if n in tel_vectors]
    identical = True
    diffs = {}
    if len(present) >= 2:
        base = tel_vectors[present[0]]
        for n in present[1:]:
            d = int(np.sum(tel_vectors[n] != base))
            diffs[f"{present[0]} vs {n}"] = d
            if d:
                identical = False
    h3 = {
        "present": present,
        "identical_on_all_flores_telugu": identical,
        "sentence_diffs": diffs,
    }

    # code-mixed / H2
    cm_rows = []
    h2 = {"status": "NOT_RUN", "reason": "Qwen3 counts missing"}
    for rec in recs:
        name = rec["meta"]["name"]
        cm = rec["code_mixed"]
        en = np.asarray(cm["en"], dtype=float)
        te = np.asarray(cm["te"], dtype=float)
        hi = np.asarray(cm["hi"], dtype=float)
        ten = np.asarray(cm["tenglish"], dtype=float)
        hin = np.asarray(cm["hinglish"], dtype=float)
        rng = np.random.default_rng(SEED + 1)
        r_te, te_lo, te_hi = boot_ratio(te, en, rng)
        r_ten, ten_lo, ten_hi = boot_ratio(ten, en, rng)
        r_hi, hi_lo, hi_hi = boot_ratio(hi, en, rng)
        r_hin, hin_lo, hin_hi = boot_ratio(hin, en, rng)
        d_te, dlo, dhi = boot_diff_of_ratios(te, en, ten, en, rng)
        d_hi, hdlo, hdhi = boot_diff_of_ratios(hi, en, hin, en, rng)
        row = {
            "name": name, "kind": rec["meta"]["kind"], "n": len(en),
            "en_mean": float(en.mean()), "te_mean": float(te.mean()),
            "hi_mean": float(hi.mean()), "tenglish_mean": float(ten.mean()),
            "hinglish_mean": float(hin.mean()),
            "r_te": r_te, "r_te_lo": te_lo, "r_te_hi": te_hi,
            "r_tenglish": r_ten, "r_tenglish_lo": ten_lo, "r_tenglish_hi": ten_hi,
            "r_hi": r_hi, "r_hi_lo": hi_lo, "r_hi_hi": hi_hi,
            "r_hinglish": r_hin, "r_hinglish_lo": hin_lo, "r_hinglish_hi": hin_hi,
            "r_te_minus_r_tenglish": d_te, "diff_lo": dlo, "diff_hi": dhi,
            "r_hi_minus_r_hinglish": d_hi, "hi_diff_lo": hdlo, "hi_diff_hi": hdhi,
        }
        cm_rows.append(row)
        if name == "Qwen3-0.6B":
            # H2: CI for R_te - R_tenglish entirely above 0
            if dlo > 0:
                h2_status = "PROVEN"
            elif dhi < 0:
                h2_status = "DISPROVEN"
            else:
                h2_status = "INCONCLUSIVE"
            h2 = {"status": h2_status, "diff": d_te, "lo": dlo, "hi": dhi, "tokenizer": name,
                  "r_te": r_te, "r_tenglish": r_ten}

    summary = {
        "seed": SEED,
        "n_boot": N_BOOT,
        "flores_n": flores_rows[0]["n"] if flores_rows else None,
        "code_mixed_n": cm_rows[0]["n"] if cm_rows else None,
        "load_status": status,
        "h1": {"status": h1, "items": h1_items, "holds": holds, "flips": flips, "n_tested": len(h1_items)},
        "h2": h2,
        "h3": h3,
        "distinct_tokenizers": distinct,
        "merged_into": merged_into,
        "flores": flores_rows,
        "code_mixed": cm_rows,
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # CSV
    import csv
    with open(OUT / "flores_ratios.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name","distinct","merged_into","vocab","en_mean","te_mean","r_te","r_te_lo","r_te_hi",
                    "hi_mean","r_hi","r_hi_lo","r_hi_hi","de_mean","r_de","r_de_lo","r_de_hi"])
        for r in flores_rows:
            def fmt(x):
                return "" if x is None else f"{x:.4f}"
            w.writerow([r["name"], r.get("distinct"), r.get("merged_into"), r.get("vocab"),
                        fmt(r["en_mean"]), fmt(r["te_mean"]), fmt(r["r_te"]),
                        fmt(r["r_te_lo"]), fmt(r["r_te_hi"]), fmt(r["hi_mean"]),
                        fmt(r["r_hi"]), fmt(r["r_hi_lo"]), fmt(r["r_hi_hi"]),
                        fmt(r.get("de_mean")), fmt(r.get("r_de")), fmt(r.get("r_de_lo")), fmt(r.get("r_de_hi"))])
    with open(OUT / "code_mixed_ratios.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name","en_mean","te_mean","tenglish_mean","r_te","r_tenglish","r_te_minus_r_tenglish","diff_lo","diff_hi",
                    "hi_mean","hinglish_mean","r_hi","r_hinglish"])
        for r in cm_rows:
            w.writerow([r["name"], f'{r["en_mean"]:.4f}', f'{r["te_mean"]:.4f}', f'{r["tenglish_mean"]:.4f}',
                        f'{r["r_te"]:.4f}', f'{r["r_tenglish"]:.4f}', f'{r["r_te_minus_r_tenglish"]:.4f}',
                        f'{r["diff_lo"]:.4f}', f'{r["diff_hi"]:.4f}',
                        f'{r["hi_mean"]:.4f}', f'{r["hinglish_mean"]:.4f}', f'{r["r_hi"]:.4f}', f'{r["r_hinglish"]:.4f}'])

    print("H1", h1, f"holds={holds} flips={flips} tested={len(h1_items)}")
    print("H2", h2)
    print("H3", h3)
    print("distinct", distinct)
    print("merged", merged_into)
    print("wrote", OUT / "summary.json")


if __name__ == "__main__":
    main()
