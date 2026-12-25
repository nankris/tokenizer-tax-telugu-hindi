"""Individual sentence budget diagnostic; design frozen in ../PLAN.md."""
import os
for key in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS'):
    os.environ[key] = '2'
os.environ['TOKENIZERS_PARALLELISM'] = 'false'
import argparse, csv, hashlib, json, math, platform, resource, time
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--pilot', action='store_true')
args = parser.parse_args()
start = time.perf_counter()
rows, summary, hashes = [], {}, {}
for name in ['o200k_base', 'Sarvam-1', 'Gemma-3-1B', 'Qwen3-1.7B', 'cl100k_base']:
    path = P.parent / 'results/flores-rerun' / f'counts_{name}.json'
    hashes[str(path.relative_to(P.parent))] = hashlib.sha256(path.read_bytes()).hexdigest()
    counts = json.loads(path.read_text())['counts']
    en = np.array(counts['eng_Latn'])
    te = np.array(counts['tel_Telu'])
    assert len(en) == len(te) == 1809 and np.all(en > 0)
    if args.pilot:
        en, te = en[:20], te[:20]
    ratios = te / en
    flags = te > 2 * en
    n, k = len(en), int(flags.sum())
    p, z = k / n, 1.959963984540054
    center = (p + z*z/(2*n))/(1+z*z/n)
    half = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    summary[name] = dict(n=n, exceedances=k, fraction=p,
                         wilson95=[center-half, center+half],
                         median=float(np.median(ratios)),
                         percentile95=float(np.quantile(ratios, .95)),
                         corpus_ratio=float(te.sum()/en.sum()))
    rows.extend(dict(tokenizer=name, sentence_index=i, english=int(e), telugu=int(t),
                     ratio=float(r), exceeds_double=bool(f))
                for i, (e,t,r,f) in enumerate(zip(en,te,ratios,flags)))
out = dict(results=summary, rule_passed=summary['o200k_base']['wilson95'][0] > .10,
           seconds=time.perf_counter()-start,
           peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
           environment=dict(python=platform.python_version(), numpy=np.__version__))
filename = 'pilot.json' if args.pilot else 'summary.json'
with (P/filename).open('x') as f:
    json.dump(out, f, indent=2)
if not args.pilot:
    with (P/'sentence-ratios.csv').open('x') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    with (P/'input-hashes.json').open('x') as f:
        json.dump(hashes, f, indent=2)
print(json.dumps(out, indent=2))
