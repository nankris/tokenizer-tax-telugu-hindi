"""Paired diagnostics; frozen design in ../PLAN.md. No model weights."""
import os
for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='2'
os.environ['TOKENIZERS_PARALLELISM']='false'
import argparse,csv,hashlib,json,time,unicodedata,resource
from pathlib import Path
import numpy as np
import tiktoken
P=Path(__file__).resolve().parent; R=P.parent
ap=argparse.ArgumentParser(); ap.add_argument('--pilot',action='store_true'); args=ap.parse_args()
t=time.time(); B=100 if args.pilot else 5000
rng=np.random.default_rng(724)
def ratio(a,b):
 a=np.asarray(a); b=np.asarray(b); draws=[]
 for start in range(0,B,100):
  ix=rng.integers(0,len(a),(min(100,B-start),len(a)))
  draws.extend(a[ix].sum(1)/b[ix].sum(1))
 return [float(a.sum()/b.sum()),*map(float,np.percentile(draws,[2.5,97.5]))]
def reduction(a,b):
 p,lo,hi=ratio(a,b); return [100*(1-p),100*(1-hi),100*(1-lo)]
raw=json.load(open(R/'data/sentences.json'))['flores']; enc={k:tiktoken.get_encoding(k) for k in ['cl100k_base','o200k_base']}
rows=[]
for lg,ss in raw.items():
 for i,s in enumerate(ss[:8] if args.pilot else ss):
  row={'language':lg,'sentence':i,'bytes':len(s.encode()),'codepoints':len(s)}
  for name,e in enc.items():
   row[name]=len(e.encode(s)); row[name+'_nfc']=len(e.encode(unicodedata.normalize('NFC',s)))
  rows.append(row)
if args.pilot:
 json.dump({'seconds':time.time()-t,'rows':len(rows),'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss},open(P/'pilot.json','w'),indent=2); print('Pilot complete'); raise SystemExit
with open(P/'raw-byte-counts.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
old=list(csv.DictReader(open(R/'results/token_counts.csv'))); lookup={(r['tokenizer'],r['lang'],int(r['sent_idx'])):int(r['n_tokens']) for r in old}
mismatch=[]
for r in rows:
 for name in enc:
  if lookup[(name,r['language'][:3],r['sentence'])]!=r[name]: mismatch.append([name,r['language'],r['sentence']])
assert not mismatch,mismatch
rng=np.random.default_rng(725)
arr={lg:{k:np.array([r[k] for r in rows if r['language']==lg]) for k in ['bytes','codepoints',*enc]} for lg in raw}
byte={}
for lg,a in arr.items():
 en=arr['eng_Latn']; d={'byte_ratio':ratio(a['bytes'],en['bytes']),'token_reduction_percent':reduction(a['o200k_base'],a['cl100k_base'])}
 for name in enc:
  d[name]={'token_ratio':ratio(a[name],en[name]),'tokens_per_byte':float(a[name].sum()/a['bytes'].sum()),'relative_tokens_per_byte':float((a[name].sum()/a['bytes'].sum())/(en[name].sum()/en['bytes'].sum()))}
 byte[lg]=d
counts={}
for fn in sorted((R/'results/flores-rerun').glob('counts_*.json')):
 d=json.load(open(fn)); counts[d['meta']['name']]={k:np.array(v) for k,v in d['counts'].items()}
ref=counts['o200k_base']['eng_Latn']; groups=np.array_split(np.argsort(ref,kind='stable'),4); sens={}; rng=np.random.default_rng(724)
for name,c in counts.items():
 a=c['tel_Telu']; e=c['eng_Latn']; sens[name]={'n':len(a),'english_mean':float(e.mean()),'telugu_mean':float(a.mean()),'common_denominator_ratio':ratio(a,ref),'reduction_vs_cl100k_percent':reduction(a,counts['cl100k_base']['tel_Telu']),'quartiles':[{'n':len(ix),'english_reference_range':[int(ref[ix].min()),int(ref[ix].max())],'ratio':ratio(a[ix],e[ix])} for ix in groups]}
robust=all(all(q['ratio'][1]>2 if name in ['Qwen3-1.7B','cl100k_base'] else q['ratio'][2]<2 for q in sens[name]['quartiles']) for name in ['Qwen3-1.7B','cl100k_base','Sarvam-1','o200k_base'])
out={'bootstrap_draws':B,'byte_ablation':byte,'normalization_changed_counts':sum(r[k]!=r[k+'_nfc'] for r in rows for k in enc),'recount_mismatches':mismatch,'sensitivity':sens,'length_rule_passed':robust,'swap_rule_passed':byte['tel_Telu']['token_reduction_percent'][1]>50 and byte['eng_Latn']['token_reduction_percent'][1]>-10 and byte['eng_Latn']['token_reduction_percent'][2]<10,'seconds':time.time()-t,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
json.dump(out,open(P/'summary.json','w'),indent=2)
json.dump({str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [R/'data/sentences.json',R/'results/token_counts.csv',*sorted((R/'results/flores-rerun').glob('counts_*.json'))]},open(P/'input-hashes.json','w'),indent=2)
print(json.dumps({k:out[k] for k in ['length_rule_passed','swap_rule_passed','seconds','peak_rss_kib']}))
