#!/usr/bin/env python3
"""Additional analyses added in the revised manuscript. Place in the repository root
(next to fast_v3_exact.py and multiseed_evaluation_v3.py) and run: python additional_analyses_v3.py
1) Fixed-denominator tier ablation (Table 3): removes stripped tiers' contributions but keeps full-graph
   path-strength denominators of Eq. (3).  2) Random baseline with N independent orderings per topology (Table 5)."""
import sys, numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT))
from fast_v3_exact import ExactRiskModel
from multiseed_evaluation_v3 import canonical, load, additional_rank
N_DRAWS = 100
a, s, raw = load(); e = canonical(raw); full = ExactRiskModel(a, s, e)
rows = []
for name, tiers in [('Full three-tier graph', ['Internal','Third-Party','Sub-Tier']), ('No sub-tier', ['Internal','Third-Party']), ('Internal only', ['Internal'])]:
    ra = a[a.tier.isin(tiers)].copy(); ids = set(ra.asset_id.astype(str)) | set(s.service_id.astype(str))
    rd = e[e.source_id.astype(str).isin(ids) & e.target_id.astype(str).isin(ids)]
    reduced = ExactRiskModel(ra, s, rd).risk()
    keep = a.tier.isin(tiers).to_numpy()
    d = full.direct[:, keep].sum(axis=1); h = full.inherited[:, keep & full.vulnerable].sum(axis=1)
    rows.append(dict(variant=name, assets=len(ra), ER_reduced_graph=reduced, ER_fixed_denominator=float(np.dot(full.sw, 1-(1-d)*(1-h)))))
pd.DataFrame(rows).to_csv(ROOT/'fixed_denominator_ablation.csv', index=False); print(pd.DataFrame(rows))
out = []
for seed in range(202601, 202631):
    v = pd.read_csv(ROOT/f'Phase2_Multiseed_Results/scenario_dependencies/dependencies_seed_{seed}.csv'); m = ExactRiskModel(a, s, v)
    pm = m.sw @ m.weights_per_service; im = float(pm[m.vulnerable].sum())
    for k in range(N_DRAWS):
        info, _ = additional_rank(m, 'Random', 7.5, np.random.default_rng(seed*1000 + k + 7_000_000))
        out.append(dict(seed=seed, draw=k, er_red=info['risk_reduction_percent'], mass_red=100*(im-float(pm[m.live].sum()))/im, max_res=float(m.state()['service_total_risk'].max())))
d = pd.DataFrame(out); d.to_csv(ROOT/'random_baseline_draws.csv', index=False)
print('Random: ER red mean %.4f pooled SD %.4f | mass red %.4f | max residual %.6f' % (d.er_red.mean(), d.er_red.std(ddof=1), d.mass_red.mean(), d.max_res.mean()))
