import json, os, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
script=Path(__file__).resolve().parent/'r1_e5_exact_source.py'
rows=[]
for seed in range(10):
    env=os.environ.copy(); env['PYTHONHASHSEED']=str(seed)
    subprocess.run([sys.executable,str(script)],env=env,check=True,stdout=subprocess.DEVNULL)
    summary=json.loads((ROOT/'e5_exact_author_source_summary.json').read_text(encoding='utf-8'))
    rows.append({
        'hashseed':seed,
        'optimal_count':sum(x['repo_source_optimal_count'] for x in summary),
        'mean_ratio':sum(x['repo_source_mean_ratio'] for x in summary)/len(summary),
        'worst_ratio':min(x['min_repo_source_ratio'] for x in summary),
        'paper_optimal_count':sum(x['paper_alg4_optimal_count'] for x in summary),
    })
(ROOT/'e5_hashseed_sensitivity.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
print(json.dumps(rows,indent=2))
