from pathlib import Path
import numpy as np, pandas as pd, json
p=Path(__file__).resolve().parent
d=pd.read_csv(p/'Phase2_Multiseed_Results'/'multiseed_raw.csv').pivot(index='seed',columns='strategy',values='risk_reduction_percent')
x=(d['Proposed Dynamic DeltaER/Cost']-d['Static initial DeltaER/Cost']).to_numpy()
rng=np.random.default_rng(20261204)
y=rng.choice(x,size=(100000,len(x)),replace=True).mean(axis=1)
result={'n':len(x),'resamples':100000,'seed':20261204,'mean_pp':float(x.mean()),'sample_sd_pp':float(x.std(ddof=1)),'percentile_95_interval_pp':np.quantile(y,[.025,.975]).tolist()}
(p/'bootstrap_summary.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
