import json,sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
s=json.load(open(P/'summary.json')); old=json.load(open(P.parent/'results/flores-rerun/summary.json'))
with open(P/'results-table.md','w') as f:
 f.write('| Tokenizer | English tokens | Telugu tokens | Telugu / English (95% CI) |\n|---|---:|---:|---|\n')
 for r in sorted(old['rows'],key=lambda r:r['tel_Telu'][0]):
  if r['tokenizer'] in old['duplicates']:continue
  a=s['sensitivity'][r['tokenizer']]; p,l,h=r['tel_Telu']
  f.write(f"| {r['tokenizer']} | {a['english_mean']:.1f} | {a['telugu_mean']:.1f} | {p:.2f} ({l:.2f}–{h:.2f}) |\n")
fig,axes=plt.subplots(1,2,figsize=(10,4.3))
for ax,names in zip(axes,[['Sarvam-1','o200k_base'],['Qwen3-1.7B','cl100k_base']]):
 for name in names:
  qs=s['sensitivity'][name]['quartiles']; v=[q['ratio'][0] for q in qs]
  ax.errorbar(range(1,5),v,yerr=[[v[i]-q['ratio'][1] for i,q in enumerate(qs)],[q['ratio'][2]-v[i] for i,q in enumerate(qs)]],marker='o',capsize=4,label=name)
 ax.axhline(2,color='gray',ls='--'); ax.set_xticks([1,2,3,4],['Shortest','Second','Third','Longest']);ax.set_ylabel('Telugu tokens / English tokens');ax.legend();ax.grid(alpha=.15)
axes[0].set_ylim(1,2.2);axes[1].set_ylim(1.5,9.5)
fig.suptitle('The overall average is not a per-prompt guarantee')
fig.text(.5,.01,'English-length quartiles; n = 453, 452, 452, 452. Paired bootstrap 95% intervals.',ha='center',fontsize=9)
fig.tight_layout(rect=[0,.04,1,.94]);fig.savefig(P/'length-sensitivity.png',dpi=170)
