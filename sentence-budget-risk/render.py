"""Render the saved sentence-budget summary as a publication table."""
import json, sys
import os
from pathlib import Path
sys.path.insert(0, os.environ.get('TABLE_TOOLS_DIR', '.'))
from table2png import render_table
p = Path(__file__).resolve().parent
s = json.loads((p/'summary.json').read_text())['results']
rows = []
for name in ['Sarvam-1', 'Gemma-3-1B', 'o200k_base', 'Qwen3-1.7B', 'cl100k_base']:
    r = s[name]
    lo, hi = r['wilson95']
    rows.append([name, f"{r['corpus_ratio']:.2f}×", f"{r['exceedances']:,} / {r['n']:,}",
                 f"{100*r['fraction']:.2f}% ({100*lo:.2f}–{100*hi:.2f})", f"{r['percentile95']:.2f}×"])
render_table(['Tokenizer', 'Corpus ratio', 'Sentences above 2×', 'Share (95% Wilson CI)', '95th percentile ratio'], rows,
             str(p/'sentence-budget-risk.png'), title='A below-double average can hide many above-double sentences',
             footnote='1,809 aligned Telugu/English pairs. Strictly greater than 2×; percentile is descriptive.', width=1100)
