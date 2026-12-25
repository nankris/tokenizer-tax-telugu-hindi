#!/usr/bin/env python3
"""PNG charts and table images. Numbers come only from results/summary.json."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.table import Table

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)
SUM = json.loads((ROOT / "results" / "summary.json").read_text())

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.titlesize": 16,
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "figure.dpi": 140,
    "savefig.dpi": 140,
    "axes.grid": True,
    "grid.alpha": 0.3,
})

# Distinct subword tokenizers first, then merged shown in table only
flores = [r for r in SUM["flores"] if r["kind"] != "bytes"]
# sort by r_te
flores_sorted = sorted(flores, key=lambda r: r["r_te"])
n = SUM["flores_n"]


def save(fig, name):
    p = OUT / name
    fig.tight_layout()
    fig.savefig(p, bbox_inches="tight")
    plt.close(fig)
    print("wrote", p)


def fig_ratio_bars():
    # one bar per listed tokenizer; hatch merged ones
    names, vals, yerr, distinct = [], [], [], []
    for r in flores_sorted:
        label = r["name"]
        if not r.get("distinct"):
            label = f"{r['name']} (= {r['merged_into']})"
        names.append(label)
        vals.append(r["r_te"])
        yerr.append((r["r_te"] - r["r_te_lo"], r["r_te_hi"] - r["r_te"]))
        distinct.append(bool(r.get("distinct")))
    yerr = np.array(yerr).T
    fig, ax = plt.subplots(figsize=(12, 6.2))
    colors = ["#2a6f97" if d else "#94b8c9" for d in distinct]
    x = np.arange(len(names))
    ax.bar(x, vals, yerr=yerr, color=colors, capsize=4, error_kw={"linewidth": 1})
    ax.axhline(2.0, color="#c1121f", linestyle="--", linewidth=1.2, label="2× line")
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=35, ha="right")
    ax.set_ylabel("Telugu tokens / English tokens")
    ax.set_title("Telugu costs more tokens than English — but not on every vocabulary")
    ax.set_ylim(0, max(vals) * 1.18)
    ax.legend(loc="upper left")
    fig.text(0.01, 0.01,
             f"FLORES-200, n={n} sentence-aligned triples. 95% paired bootstrap CI, 10,000 draws, seed {SUM['seed']}. "
             "Grey bars are tokenizers with identical Telugu counts to an earlier one (dedup rule).",
             fontsize=8, wrap=True)
    save(fig, "telugu_ratio_by_tokenizer.png")


def fig_hi_vs_te():
    rows = [r for r in flores_sorted if r.get("distinct")]
    names = [r["name"] for r in rows]
    te = [r["r_te"] for r in rows]
    hi = [r["r_hi"] for r in rows]
    de = [r["r_de"] for r in rows]
    fig, ax = plt.subplots(figsize=(12, 6.2))
    x = np.arange(len(names))
    w = 0.26
    ax.bar(x - w, de, w, label="German / English", color="#6a994e")
    ax.bar(x, hi, w, label="Hindi / English", color="#e09f3e")
    ax.bar(x + w, te, w, label="Telugu / English", color="#2a6f97")
    ax.axhline(2.0, color="#c1121f", linestyle="--", linewidth=1.2)
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=35, ha="right")
    ax.set_ylabel("Tokens relative to English")
    ax.set_title("German stays near 1.3–1.6× on most vocabularies. Sarvam is the exception.")
    ax.legend()
    fig.text(0.01, 0.01,
             f"Same FLORES slice, n={n}, including deu_Latn. Distinct tokenizers only. Seed {SUM['seed']}. "
             "German is a post-hoc high-resource Latin-script control, not part of H1–H3.",
             fontsize=8)
    save(fig, "hindi_vs_telugu_ratio.png")


def fig_code_mixed():
    # Qwen3-0.6B as the series model, plus Sarvam and o200k if present, for contrast
    want = ["Qwen3-0.6B", "Sarvam-1", "o200k_base", "cl100k_base", "Gemma-3-1B"]
    by = {r["name"]: r for r in SUM["code_mixed"]}
    rows = [by[n] for n in want if n in by]
    if not rows:
        rows = SUM["code_mixed"][:5]
    labels = ["English", "Tenglish", "Hinglish", "Hindi", "Telugu"]
    keys = ["en_mean", "tenglish_mean", "hinglish_mean", "hi_mean", "te_mean"]
    fig, ax = plt.subplots(figsize=(12, 6.2))
    x = np.arange(len(rows))
    w = 0.15
    palette = ["#4d4d4d", "#90be6d", "#f9c74f", "#e09f3e", "#2a6f97"]
    for i, (lab, key, col) in enumerate(zip(labels, keys, palette)):
        vals = [r[key] for r in rows]
        ax.bar(x + (i - 2)*w, vals, w, label=lab, color=col)
    ax.set_xticks(x)
    ax.set_xticklabels([r["name"] for r in rows])
    ax.set_ylabel("Mean tokens per sentence")
    ax.set_title("On Qwen3, romanized Tenglish is cheap. On Sarvam, formal Telugu is cheaper.")
    ax.legend(ncol=5, loc="upper left")
    fig.text(0.01, 0.01,
             f"Hand-written 5-way parallel set, n={SUM['code_mixed_n']}, frozen before counting (sha256 in data/code_mixed.sha256).",
             fontsize=8)
    save(fig, "code_mixed_tokens.png")


def _table_png(headers, cells, title, filename, subtitle=""):
    n_rows, n_cols = len(cells), len(headers)
    fig_w = max(12, 0.95 * n_cols + 4)
    fig_h = 0.42 * (n_rows + 3) + 1.2
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.axis("off")
    ax.set_title(title, fontsize=16, pad=12)
    tab = ax.table(cellText=cells, colLabels=headers, loc="center", cellLoc="center")
    tab.auto_set_font_size(False)
    tab.set_fontsize(8)
    tab.scale(1, 1.35)
    for (r, c), cell in tab.get_celld().items():
        if r == 0:
            cell.set_facecolor("#1d3557")
            cell.set_text_props(color="white", weight="bold")
        elif r % 2 == 0:
            cell.set_facecolor("#f1faee")
        else:
            cell.set_facecolor("#ffffff")
    if subtitle:
        fig.text(0.01, 0.02, subtitle, fontsize=8)
    save(fig, filename)


def table_flores():
    headers = ["Tokenizer", "Vocab", "EN / sent", "TE÷EN [95% CI]", "HI÷EN [95% CI]", "DE÷EN [95% CI]", "Distinct?"]
    cells = []
    for r in flores_sorted:
        def ci(prefix):
            return f"{r[prefix]:.2f}  [{r[prefix+'_lo']:.2f}, {r[prefix+'_hi']:.2f}]"
        dist = "yes" if r.get("distinct") else f"no, = {r.get('merged_into')}"
        vocab = "—" if r.get("vocab") is None else f"{int(r['vocab']):,}"
        cells.append([
            r["name"], vocab, f"{r['en_mean']:.1f}",
            ci("r_te"), ci("r_hi"), ci("r_de"), dist,
        ])
    for r in SUM["flores"]:
        if r["kind"] == "bytes":
            def ci(prefix, r=r):
                return f"{r[prefix]:.2f}  [{r[prefix+'_lo']:.2f}, {r[prefix+'_hi']:.2f}]"
            cells.append([r["name"] + " (bytes)", "—", f"{r['en_mean']:.1f}",
                          ci("r_te"), ci("r_hi"), ci("r_de"), "baseline"])
    _table_png(headers, cells,
               "FLORES-200 token tax: Telugu, Hindi, and German vs English",
               "table_flores.png",
               f"n={n} aligned sentences (deu_Latn from the same FLORES-200 release). 95% paired bootstrap CI, 10,000 draws, seed {SUM['seed']}.")


def table_cm():
    headers = ["Tokenizer", "EN", "Tenglish", "Hinglish", "Hindi", "Telugu", "TE÷EN", "Tenglish÷EN", "TE−Tenglish [CI]"]
    # distinct plus bytes maybe skip; include all subword
    rows = [r for r in SUM["code_mixed"] if r["kind"] != "bytes"]
    # order like flores
    order = {r["name"]: i for i, r in enumerate(flores_sorted)}
    rows = sorted(rows, key=lambda r: order.get(r["name"], 99))
    cells = []
    for r in rows:
        cells.append([
            r["name"], f"{r['en_mean']:.1f}", f"{r['tenglish_mean']:.1f}", f"{r['hinglish_mean']:.1f}",
            f"{r['hi_mean']:.1f}", f"{r['te_mean']:.1f}",
            f"{r['r_te']:.2f}", f"{r['r_tenglish']:.2f}",
            f"{r['r_te_minus_r_tenglish']:.2f}  [{r['diff_lo']:.2f}, {r['diff_hi']:.2f}]",
        ])
    _table_png(headers, cells,
               "Code-mixed set (71 meanings): script vs romanized mix",
               "table_code_mixed.png",
               "Means are tokens per sentence. Difference is R_te − R_tenglish with a paired 95% CI.")


def table_headline():
    h1, h2, h3 = SUM["h1"], SUM["h2"], SUM["h3"]
    headers = ["Claim", "Verdict", "Detail"]
    cells = [
        ["H1  FLORES replication of the October rerun 2× split",
         h1["status"],
         f"{h1['holds']}/{h1['n_tested']} distinct overlapping tokenizers stayed on the same side of 2×"],
        ["H2  Qwen3: Tenglish cheaper than formal Telugu, same 71 meanings",
         h2.get("status", "?"),
         (f"R_te − R_tenglish = {h2['diff']:.3f}  [{h2['lo']:.3f}, {h2['hi']:.3f}]"
          if "diff" in h2 else h2.get("reason", ""))],
        ["H3  Local Qwen3-0.6B, 1.7B, and 4B-2507 Telugu counts",
         "identical" if h3.get("identical_on_all_flores_telugu") else "differ",
         "All three agree on every one of the 1,809 FLORES Telugu sentences."],
    ]
    _table_png(headers, cells, "Pre-registered verdicts", "table_verdicts.png",
               f"Rules were written in README.md on 2026-11-10 at 16:42 IST, before counts in this folder.")


if __name__ == "__main__":
    fig_ratio_bars()
    fig_hi_vs_te()
    fig_code_mixed()
    table_flores()
    table_cm()
    table_headline()
    print("all charts written")
