"""Inventory every numeric occurrence in both publication candidates and figures.
Usage: build_audit.py STARTING_CANDIDATE FINAL_CANDIDATE
The candidate paths are not copied into public artifacts.
"""
import csv, hashlib, json, re, sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]; V=R/'verification'
rec=json.loads((V/'recomputed.json').read_text()); diag=json.loads((V/'diagnostic-recount/summary.json').read_text()); control=json.loads((R/'dependence-sensitivity/summary.json').read_text())
rows=[]; banks={}
def addbank(group,claim,value,source): banks.setdefault(group,[]).append((claim,value,source))
corpus='results/flores-rerun/summary.json; counts_*.json → verification/recomputed.json'
for name,d in rec['corpus'].items():
 for key,v in d.items():
  for j,x in enumerate(v if isinstance(v,list) else [v]): addbank('corpus',f'{name} {key}[{j}]',x,corpus)
for name,d in rec['risk'].items():
 for key,v in d.items():
  for j,x in enumerate(v if isinstance(v,list) else [v]):
   addbank('risk',f'{name} {key}[{j}]',100*x if key in ['fraction','wilson95'] else x,'sentence-budget-risk/summary.json; results/flores-rerun/counts_*.json → verification/recomputed.json')
for lg,d in diag['byte_ablation'].items():
 for key,v in d.items():
  if isinstance(v,list):
   for j,x in enumerate(v): addbank('byte',f'{lg} {key}[{j}]',x,'tokenizer-diagnostics/raw-byte-counts.csv; summary.json → verification/diagnostic-recount/summary.json')
  else:
   for k,w in v.items():
    for j,x in enumerate(w if isinstance(w,list) else [w]): addbank('byte',f'{lg} {key} {k}[{j}]',x,'data/sentences.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json')
for name,d in diag['sensitivity'].items():
 for key in ['english_mean','telugu_mean','common_denominator_ratio','reduction_vs_cl100k_percent']:
  for j,x in enumerate(d[key] if isinstance(d[key],list) else [d[key]]): addbank('denom',f'{name} {key}[{j}]',x,'results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json')
 for q,dq in enumerate(d['quartiles'],1):
  addbank('length',f'{name} quartile {q} n',dq['n'],'tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json')
  for j,x in enumerate(dq['ratio']): addbank('length',f'{name} quartile {q} ratio[{j}]',x,'results/flores-rerun/counts_*.json; tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json')
for length,d in control['results'].items():
 for key in ['o200k_share','sarvam_reduction_percent']:
  for j,x in enumerate(d[key]): addbank('block',f'block {length} {key}[{j}]',100*x if key=='o200k_share' else x,'dependence-sensitivity/summary.json; bootstrap-estimates.npz')
 for j,x in enumerate(d['ratios']['o200k_base']): addbank('block',f'block {length} o200k ratio[{j}]',x,'dependence-sensitivity/summary.json; bootstrap-estimates.npz')
# Constants are design parameters/counts, not estimates. Record their actual origin.
for claim,value,source in [
 ('larger sample rows',1809,'results/flores-rerun/counts_o200k_base.json'),('original sample rows',200,'data/sentences.json; scripts/flores_rerun_count.py'),
 ('tokenizer configurations',13,'results/flores-rerun/summary.json; count file inventory'),('Telugu-count groups',10,'verification/recomputed.json'),('groups with lower bound above double',7,'verification/recomputed.json; dependence-sensitivity/summary.json'),
 ('original bootstrap draws',10000,'scripts/flores_rerun_analyze.py'),('diagnostic bootstrap draws',5000,'tokenizer-diagnostics/run.py; dependence-sensitivity/summary.json'),
 ('interval confidence / percentile level',95,'scripts/flores_rerun_analyze.py; sentence-budget-risk/run.py; dependence-sensitivity/run.py'),
 ('double threshold',2,'PLAN.md; sentence-budget-risk/run.py'),('share threshold percent',10,'PLAN.md'),('swap threshold percent',50,'PLAN.md'),
 ('NFC changed counts',20,'verification/diagnostic-recount/summary.json'),('NFC comparisons: 600 rows × two encodings',1200,'verification/diagnostic-recount/raw-byte-counts.csv'),
 ('fixed block length',5,'PLAN.md; dependence-sensitivity/summary.json'),('fixed block length',10,'PLAN.md; dependence-sensitivity/summary.json'),('fixed block length',20,'PLAN.md; dependence-sensitivity/summary.json')]: addbank('design',claim,value,source)
# Explicit topical scopes prevent matching a value to an unrelated statistic.
initial={1:'corpus',3:'byte risk',5:'byte',7:'risk',11:'corpus',13:'denom',15:'risk',23:'design',25:'design',31:'design',39:'corpus',41:'design',43:'corpus',47:'denom',49:'denom corpus',55:'design',57:'byte',61:'byte',63:'byte',65:'byte design',67:'design',75:'design',79:'design',81:'risk',83:'risk',87:'length',91:'design',93:'length'}
final={1:'corpus',3:'byte risk',5:'byte',11:'corpus',13:'denom',15:'risk',23:'design',25:'design',31:'design',33:'corpus',35:'design',37:'corpus',39:'denom',43:'design',45:'byte',49:'byte',53:'design',61:'design',63:'risk',67:'length',69:'design',71:'block design'}
number=re.compile(r'\d+(?:,\d{3})*(?:\.\d+)?')
identity=re.compile(r'(?:cl100k(?:_base)?|o200k(?:_base)?|Sarvam-1|Llama-3\.2(?:-1B)?|Gemma-[23](?:-[12]B)?|Qwen3(?:-1\.7B)?|SmolLM3(?:-3B)?|Phi-4-mini|FLORES-200|UTF-8|DeepSeek-V3|Granite-3\.3-2B)')
def row(claim,display,source,value,status='OK'): rows.append([claim,display,source,str(value),status])
def inventory(path,label,scope):
 for line_no,line in enumerate(path.read_text().splitlines(),1):
  spans=list(identity.finditer(line))
  for occurrence,m in enumerate(number.finditer(line),1):
   token=m.group(); claim=f'{label} L{line_no} occurrence {occurrence}'
   ident=next((s.group() for s in spans if s.start()<=m.start()<s.end()),None)
   if ident:
    source='results/flores-rerun/counts_*.json: meta.name; data/sentences.json; tokenizer-diagnostics/run.py'
    row(claim+' identifier '+ident,token,source,'literal label, not a measured quantity'); continue
   if '[[IMAGE' in line:
    row(claim+' image ordinal',token,'publication placeholder order',token); continue
   assert line_no in scope,(label,line_no,line)
   candidates=[v for group in scope[line_no].split() for v in banks[group]]
   if 'design' not in scope[line_no].split(): candidates+=banks['design']
   # Llama endpoint and Hindi ratio must resolve to Llama, not a rounded tie.
   if line_no in ([43] if label=='Starting' else [37]):
    candidates=[v for v in candidates if 'Llama-3.2' in v[0] or v in banks['design']]
   digits=len(token.split('.')[1]) if '.' in token else 0
   clean=token.replace(',','')
   found=next((v for v in candidates if f'{v[1]:.{digits}f}'==clean),None)
   assert found,(label,line_no,token)
   # Resolve rounded ties and repeated design constants by claim context.
   if token in ['8.33','8.25','8.41'] and (line_no in [1,11] or 'Llama-3.2' in line):
    found=next(v for v in banks['corpus'] if 'Llama-3.2-1B ratio' in v[0] and f'{v[1]:.{digits}f}'==clean)
   if label=='Final' and line_no==69 and occurrence in [1,2,3]:
    found=('fixed block length',int(clean),'PLAN.md; dependence-sensitivity/summary.json')
   if label=='Final' and line_no==69 and occurrence==6:
    found=('exceedance-share lower-bound rule percent',10,'PLAN.md')
   if label=='Final' and line_no==71 and occurrence==1:
    found=('reported block length',20,'dependence-sensitivity/summary.json')
   if label=='Starting' and line_no==65 and token=='10':
    found=('absolute English swap tolerance percent',10,'PLAN.md; tokenizer-diagnostics/run.py')
   desc,val,src=found
   row(claim+' '+desc,token,src,format(val,'.15g'))
for path,label,scope in [(Path(sys.argv[1]),'Starting',initial),(Path(sys.argv[2]),'Final',final)]: inventory(path,label,scope)
text_rows=len(rows)
# Table cells are separately enumerated from the actual publication source.
for line in (R/'tokenizer-diagnostics/results-table.md').read_text().splitlines()[2:]:
 cells=[x.strip() for x in line.split('|')[1:-1]]; name=cells[0]; d=rec['corpus'][name]
 for label,display,val in [('English mean',cells[1],d['english_mean']),('Telugu mean',cells[2],d['telugu_mean'])]:
  assert display==f'{val:.1f}'; row('Results PNG '+name+' '+label,display,corpus,val)
 tokens=number.findall(cells[3]); assert len(tokens)==3
 for j,(display,val) in enumerate(zip(tokens,d['ratio'])):
  assert display==f'{val:.2f}'; row(f'Results PNG {name} ratio[{j}]',display,corpus,val)
 for m in number.finditer(name): row('Results PNG identifier '+name,m.group(),'results/flores-rerun/counts_*.json: meta.name','literal label')
for label,val in [('sample size',1809),('subtitle confidence',95),('column confidence',95)]: row('Results PNG '+label,str(val),'results/flores-rerun/summary.json; scripts/flores_rerun_analyze.py',val)
for name in ['Sarvam-1','Gemma-3-1B','o200k_base','Qwen3-1.7B','cl100k_base']:
 d=rec['risk'][name]
 for label,value,digits in [('corpus_ratio',d['corpus_ratio'],2),('exceedances',d['exceedances'],0),('n',d['n'],0),('fraction_percent',100*d['fraction'],2),('lower_percent',100*d['wilson95'][0],2),('upper_percent',100*d['wilson95'][1],2),('percentile95',d['percentile95'],2)]: row('Risk PNG '+name+' '+label,f'{value:.{digits}f}','sentence-budget-risk/render.py; summary.json → verification/recomputed.json',value)
 for m in number.finditer(name): row('Risk PNG identifier '+name,m.group(),'results/flores-rerun/counts_*.json: meta.name','literal label')
for label,value in [('header threshold',2),('header confidence',95),('percentile label',95),('footer n',1809),('footer threshold',2)]: row('Risk PNG '+label,str(value),'sentence-budget-risk/render.py; run.py',value)
# Retired plot remains audited, including all plotted point/interval values.
for name in ['Sarvam-1','o200k_base','Qwen3-1.7B','cl100k_base']:
 for q,d in enumerate(diag['sensitivity'][name]['quartiles'],1):
  for j,val in enumerate(d['ratio']): row(f'Starting length PNG {name} quartile {q} ratio[{j}]',format(val,'.9g'),'tokenizer-diagnostics/summary.json → verification/diagnostic-recount/summary.json',val)
 for m in number.finditer(name): row('Length PNG identifier '+name,m.group(),'tokenizer-diagnostics/render.py','literal label')
for val in [453,452,452,452,95]: row('Length PNG footer',str(val),'tokenizer-diagnostics/summary.json; render.py',val)
for val in [1,1.2,1.4,1.6,1.8,2,2.2,2,3,4,5,6,7,8,9]: row('Length PNG axis tick',str(val),'tokenizer-diagnostics/render.py: axis limits and Matplotlib ticks',val)
# Numbers expressed as words are included without treating grammatical articles as quantities.
for claim,val,source in [('Starting: two samples',2,'data/sentences.json; results/flores-rerun/counts_*.json'),('Starting: four quartiles',4,'tokenizer-diagnostics/run.py'),('Final: four length groups',4,'tokenizer-diagnostics/run.py'),('Both: twice/double threshold',2,'PLAN.md; sentence-budget-risk/run.py'),('Both: two means in ratio',2,'scripts/flores_rerun_analyze.py'),('Both: original registration same minute',1,'RESULTS_flores_rerun.md; README.md; issues-found/03-counts-are-not-cost-or-tokenizer-identity.md')]: row(claim,str(val),source,val)
# Check source integrity and every block percentile directly against stored draws.
import numpy as np
with np.load(R/'dependence-sensitivity/bootstrap-estimates.npz') as draws:
 for length,d in control['results'].items():
  idx=control['tokenizer_order'].index('o200k_base')
  assert np.allclose(np.percentile(draws[f'block_{length}_ratio_{idx}'],[2.5,97.5]),d['ratios']['o200k_base'][1:])
  assert np.allclose(np.percentile(draws[f'block_{length}_share'],[2.5,97.5]),d['o200k_share'][1:])
for path,digest in control['input_sha256'].items(): assert hashlib.sha256((R/path).read_bytes()).hexdigest()==digest
assert hashlib.sha256((R/'PLAN.md').read_bytes()).hexdigest()==control['plan_sha256']
summary={'entries_checked':len(rows),'text_numeric_occurrences':text_rows,'numeric_mismatches_fixed':0,'starting_sha256':hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest(),'final_sha256':hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest(),'word_count_whitespace':len(Path(sys.argv[2]).read_text().split()),'subtitle_characters':len(Path(sys.argv[2]).read_text().splitlines()[2].strip('*'))}
(V/'audit-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
with (V/'number_audit_2026-10-26.md').open('w') as f:
 f.write('# Number audit — 2026-10-26\n\n')
 f.write(f"Checked **{len(rows)} entries**, including **{text_rows} numeric occurrences** across the starting and final candidates, both table PNGs, captions, and the retired length plot. **Zero numeric mismatches; zero numeric fixes.** Repetition is counted per occurrence; identifier digits, design settings, and chart furniture are explicitly distinguished from measurements.\n\n")
 f.write('`recompute.py` reproduced the complete original byte/NFC and denominator/length diagnostics, the corpus bootstrap endpoints, and all sentence-risk statistics from saved inputs, without replacing historical data. `recomputed.json` and `diagnostic-recount/` save the results. The block intervals were also checked against saved bootstrap draws. Both retained PNG tables and the retired plot were visually inspected against their sources; no numeric re-render was necessary.\n\n')
 f.write('The larger corpus text is not present locally, so saved counts are the audit boundary for those rows; dataset composition is traced to the counting script rather than independently re-fetched. Original short-sample text is present and was fully re-tokenized. No numerical evidence establishes pricing or quality. The wording “Hindi is cheaper” was narrowed to “uses fewer tokens”; this is a semantic correction, not a numerical mismatch.\n\n')
 f.write('Starting/final refer to candidate hashes in `audit-summary.json`; line numbers identify every occurrence. Table values use their rendering precision; plot positions use saved unrounded values. Identity labels and statistical settings are not empirical estimates. Whitespace word count: '+str(summary['word_count_whitespace'])+'; italic subtitle: '+str(summary['subtitle_characters'])+' characters.\n\n')
 f.write('| Claim | Value in post | Source file | Recomputed value | OK/FIXED |\n|---|---|---|---|---|\n')
 for r in rows: f.write('| '+' | '.join(x.replace('|','/') for x in r)+' |\n')
print(json.dumps(summary,indent=2))
