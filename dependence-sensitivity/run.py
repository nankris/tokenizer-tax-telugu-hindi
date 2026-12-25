"""Circular block sensitivity, fixed design in PLAN.md; no model loading."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[key]='2'
os.environ['TOKENIZERS_PARALLELISM']='false'
import csv, hashlib, json, platform, resource, time
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent; R=P.parent
start=time.perf_counter(); rng=np.random.default_rng(20261026); B=5000
files=sorted((R/'results/flores-rerun').glob('counts_*.json'))
data={}
for f in files:
 d=json.loads(f.read_text()); data[d['meta']['name']]={k:np.array(v) for k,v in d['counts'].items()}
n=len(data['o200k_base']['eng_Latn']); names=list(data)
with (P/'aligned-counts.csv').open('x') as f:
 w=csv.writer(f); w.writerow(['tokenizer','row','english','telugu','above_double'])
 for name,d in data.items():
  w.writerows((name,i,int(e),int(t),int(t>2*e)) for i,(e,t) in enumerate(zip(d['eng_Latn'],d['tel_Telu'])))
results={}; arrays={}
for length in [5,10,20]:
 draws={name:[] for name in names}; shares=[]; reductions=[]
 for offset in range(0,B,100):
  starts=rng.integers(0,n,(100,(n+length-1)//length))
  ix=((starts[:,:,None]+np.arange(length))%n).reshape(100,-1)[:,:n]
  for name,d in data.items(): draws[name].extend(d['tel_Telu'][ix].sum(1)/d['eng_Latn'][ix].sum(1))
  o=data['o200k_base']; shares.extend((o['tel_Telu']>2*o['eng_Latn'])[ix].mean(1))
  reductions.extend(100*(1-data['Sarvam-1']['tel_Telu'][ix].sum(1)/data['cl100k_base']['tel_Telu'][ix].sum(1)))
 out={'ratios':{name:[float(data[name]['tel_Telu'].sum()/data[name]['eng_Latn'].sum()),*map(float,np.percentile(v,[2.5,97.5]))] for name,v in draws.items()},'o200k_share':[float((o['tel_Telu']>2*o['eng_Latn']).mean()),*map(float,np.percentile(shares,[2.5,97.5]))],'sarvam_reduction_percent':[float(100*(1-data['Sarvam-1']['tel_Telu'].sum()/data['cl100k_base']['tel_Telu'].sum())),*map(float,np.percentile(reductions,[2.5,97.5]))]}
 unique={}
 for name,d in data.items(): unique.setdefault(tuple(d['tel_Telu']),name)
 out['groups_above_double']=sum(out['ratios'][name][1]>2 for name in unique.values())
 out['rule_passed']=out['ratios']['o200k_base'][2]<2 and out['o200k_share'][1]>.1
 results[str(length)]=out
 for i,(name,v) in enumerate(draws.items()): arrays[f'block_{length}_ratio_{i}']=np.array(v)
 arrays[f'block_{length}_share']=np.array(shares); arrays[f'block_{length}_reduction']=np.array(reductions)
np.savez_compressed(P/'bootstrap-estimates.npz',**arrays)
out={'n':n,'bootstrap_draws':B,'seed':20261026,'tokenizer_order':names,'results':results,'rule_passed':all(v['rule_passed'] for v in results.values()),'seconds':time.perf_counter()-start,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'environment':{'python':platform.python_version(),'numpy':np.__version__},'input_sha256':{str(f.relative_to(R)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files},'plan_sha256':hashlib.sha256((R/'PLAN.md').read_bytes()).hexdigest()}
with (P/'summary.json').open('x') as f: json.dump(out,f,indent=2)
print(json.dumps({k:out[k] for k in ['rule_passed','seconds','peak_rss_kib']}))
for k,v in results.items(): print(k,v['ratios']['o200k_base'],v['o200k_share'],v['groups_above_double'])
