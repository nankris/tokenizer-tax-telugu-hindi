"""Recompute saved diagnostics without modifying historical outputs."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[key]='2'
os.environ['TOKENIZERS_PARALLELISM']='false'
import json, math, hashlib, time
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parents[1]; P=R/'verification'; start=time.perf_counter()
# Run the original complete byte/normalization and paired sensitivity calculation,
# redirecting all writes to a new verification directory.
out=P/'diagnostic-recount'; out.mkdir(exist_ok=True)
src=(R/'tokenizer-diagnostics/run.py').read_text()
src=src.replace('P=Path(__file__).resolve().parent; R=P.parent',f'P=Path({str(out)!r}); R=Path({str(R)!r})')
exec(compile(src,'diagnostic-recount','exec'),{'__file__':str(R/'tokenizer-diagnostics/run.py'),'__name__':'__main__'})
old=json.loads((R/'tokenizer-diagnostics/summary.json').read_text()); new=json.loads((out/'summary.json').read_text())
for k in old:
 if k not in ['seconds','peak_rss_kib']: assert old[k]==new[k],k
s=json.loads((R/'results/flores-rerun/summary.json').read_text()); data={}
for f in (R/'results/flores-rerun').glob('counts_*.json'):
 d=json.loads(f.read_text()); data[d['meta']['name']]={k:np.array(v) for k,v in d['counts'].items()}
# Same shared bootstrap draws as the original script, bounded batches.
rng=np.random.default_rng(1192); draws={r['tokenizer']:[] for r in s['rows']}
for offset in range(0,10000,100):
 ix=rng.integers(0,1809,(100,1809))
 for name in draws:
  d=data[name]; draws[name].extend(d['tel_Telu'][ix].sum(1)/d['eng_Latn'][ix].sum(1))
recalculated={}
for row in s['rows']:
 name=row['tokenizer']; d=data[name]; ratio=[float(d['tel_Telu'].sum()/d['eng_Latn'].sum()),*map(float,np.percentile(draws[name],[2.5,97.5]))]
 assert np.allclose(ratio,row['tel_Telu'],atol=1e-14,rtol=0)
 assert np.isclose(d['hin_Deva'].sum()/d['eng_Latn'].sum(),row['hin_Deva'][0])
 recalculated[name]={'ratio':ratio,'english_mean':float(d['eng_Latn'].mean()),'telugu_mean':float(d['tel_Telu'].mean()),'hindi_ratio':float(d['hin_Deva'].sum()/d['eng_Latn'].sum())}
risk=json.loads((R/'sentence-budget-risk/summary.json').read_text())['results']; recalculated_risk={}
for name,r in risk.items():
 d=data[name]; en=d['eng_Latn']; te=d['tel_Telu']; n=len(en); k=int((te>2*en).sum()); p=k/n; z=1.959963984540054
 center=(p+z*z/(2*n))/(1+z*z/n); half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
 rr=dict(n=n,exceedances=k,fraction=p,wilson95=[center-half,center+half],median=float(np.median(te/en)),percentile95=float(np.quantile(te/en,.95)),corpus_ratio=float(te.sum()/en.sum()))
 assert rr==r; recalculated_risk[name]=rr
unique={}
for name,d in data.items(): unique.setdefault(tuple(d['tel_Telu']),name)
assert len(unique)==10
assert sum(recalculated[name]['ratio'][1]>2 for name in unique.values())==7
for name,other in s['duplicates'].items(): assert np.array_equal(data[name]['tel_Telu'],data[other]['tel_Telu'])
json.dump({'corpus':recalculated,'risk':recalculated_risk,'groups':len(unique),'groups_above_double':7,'seconds':time.perf_counter()-start},open(P/'recomputed.json','w'),indent=2)
print('All numerical summaries reproduce from saved counts, including original bootstrap endpoints.')
