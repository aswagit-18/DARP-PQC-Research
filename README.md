# DARP-PQC: Dependency-Aware Post-Quantum Migration Prioritization and Transaction Assurance for Digital Banking

Research prototype and experimental evidence accompanying the Frontiers in Computer Science manuscript. Authors: Aswanth Thiruchuthan, Kevin Baiju Parakal, Vishwa Murukaiyan, and Ezhil Arasi V.

## Overview

DARP-PQC models directed multi-tier service/asset dependencies and ranks counterfactual cryptographic migrations by marginal reduction in the modeled ecosystem risk (ER) per unit cost. A separate local gateway demonstrates policy-bound ML-KEM/ML-DSA transactions and simulated provider acknowledgements. All inventories and transaction records are synthetic; no real banking systems or customer data are involved.

## Main results

| Measure | Recorded result |
|---|---:|
| Primary synthetic inventory | 2,100 assets, 60 services |
| Dependency records / unique edges | 2,862 / 2,856 |
| Eligible vulnerable assets | 1,266 |
| Budget ceiling / used | 7.5 / 7.48 normalized units |
| Selected assets | 16 |
| Initial / final ER | 0.602419 / 0.549776 |
| Original modeled ER reduction | 8.7385% |
| Mean ER reduction on 30 randomized topology variants | 8.7114% |
| Mean initial ranking time on V3 (30 repetitions) | 111.876 ms |
| Runtime measurements | 90 (30 per dataset size) |
| Multi-seed strategy evaluations | 300, plus original-network control |
| Sensitivity strategy evaluations | 1,380 |
| Cross-tier latency repetitions | 100 per variant |

DARP-PQC leads on its defined ER objective in the 30 topology variants; weighted incoming degree removes more vulnerable-path mass on average. Results do not establish real-world loss reductions, universal superiority or production security.

## Repository structure

| Path | Purpose |
|---|---|
| `data/`, `data_v2/`, `data_v3/` | Original 50-, 250- and 2,100-asset CSV fixtures |
| `src/` | Risk calculation, graph propagation and migration algorithms |
| `pqc_layer/` | Local transaction and cross-tier assurance implementation |
| `experiments/`, `tests/` | Experiments and automated tests |
| `fast_v3_exact.py`, `run_fast_v3_today.py` | Cached V3 evaluator and main experiment runner |
| `runtime_repetition_v3.py` | Repeated initial-ranking benchmarks |
| `multiseed_evaluation_v3.py` | Seeded topology variants and baseline comparisons |
| `sensitivity_analysis_v3.py` | Weight, dependency strength and depth sensitivity |
| `V3_2100_Paper_Results_Fast/` | Primary V3 outputs |
| `Phase2_Runtime_Results/` | Raw and summarized repeated runtime measurements |
| `Phase2_Multiseed_Results/` | Raw/summary tables, audits, figures and all 30 dependency fixtures |
| `Phase2_Sensitivity_Results/` | Raw/summary tables, paired comparisons, figures and metadata |
| `results/` | Local security results and historical prototype outputs |
| `PQC_Architecture_Figure/` | Architecture figure assets; source script at repository root |

## Installation

Run from the repository root, preferably in a separate working copy so the archived measurements are not overwritten.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Recorded benchmark environment: Apple MacBook Pro (2020), M1, 8 GB unified memory, 512 GB SSD; macOS 27.0 ARM64, Python 3.13.5 and OpenSSL 3.6.5. See the output metadata for recorded library versions and experiment-specific environments. Some older results were produced in a different environment; see their metadata. Power and system load were not recorded.

## Reproduce the paper's V3 risk experiments

```bash
python run_fast_v3_today.py --step risk
python runtime_repetition_v3.py --runs 30 --warmup 3
python multiseed_evaluation_v3.py --seeds 30 --budget 7.5
python sensitivity_analysis_v3.py --variants 5 --budget 7.5
```

Run multi-seed before sensitivity if generating the variant CSVs afresh. The sensitivity script also supports the supplied archived variants. Commands overwrite their default output directories; keep the archived evidence backed up. Timing is hardware- and workload-dependent. `dataset_generator.py` is the older 250-asset generator, not the historical V3 generator. Do not regenerate or overwrite `data_v3/` to reproduce the reported main results.

## Local PQC and security experiments

OpenSSL 3.5 or later with ML-KEM and ML-DSA support is required. Set `OPENSSL_BIN` to the installed executable. On macOS with Homebrew:

```bash
export OPENSSL_BIN="$(brew --prefix openssl@3)/bin/openssl"
"$OPENSSL_BIN" version
"$OPENSSL_BIN" list -kem-algorithms
"$OPENSSL_BIN" list -signature-algorithms
python -m unittest discover -s tests -v
python -m experiments.banking_gateway_demo
python -m experiments.cross_tier_final_evaluation --iterations 100
python -m experiments.darp_policy_migration_demo
python -m experiments.pqc_benchmark --iterations 100
python -m experiments.cross_tier_scalability
```

These security experiments use local prototype datasets or independent primitive operations, not transaction timings for the expanded V3 graph. Benchmarks include Python/OpenSSL CLI and temporary-file overhead. Historical scripts (`main.py`, `run_complete.sh`, `run_final.sh`, `run_v3_paper.py`) are retained for context; use the commands above for the paper's updated evidence.

## Evidence mapping

- **Original V3:** `V3_2100_Paper_Results_Fast/tables/` contains dataset summary, strategy comparison, budget sweep, QARS adaptation, ablations and selection traces.
- **Repeated runtime:** `Phase2_Runtime_Results/runtime_raw.csv`, `runtime_summary.csv` and `runtime_metadata.json` supersede the older single-run scalability figures and tables.
- **Topology robustness:** `Phase2_Multiseed_Results/multiseed_raw.csv`, `multiseed_summary.csv`, `paired_comparisons.csv`, `topology_audit.csv`, `original_network_control.csv` and `scenario_dependencies/`.
- **Sensitivity:** `Phase2_Sensitivity_Results/sensitivity_raw.csv`, `sensitivity_summary.csv`, `sensitivity_paired.csv`, and `sensitivity_metadata.json`.
- **Gateway:** `results/tables/banking_gateway_demo.json`, `cross_tier_ablation.csv`, `cross_tier_proof_demo.json`, `darp_policy_migration_demo.json`, `cross_tier_scalability.csv`.
- **PQC benchmark:** `results/tables/pqc_benchmark.csv`, `pqc_benchmark_metadata.json`.

The `results/` folder also retains earlier prototype results, which must not be used interchangeably with the paper's updated measurements. Archived experiment outputs are preserved without recalculation or modification. A SHA-256 manifest records the primary data, source scripts and experimental evidence.

## Limitations and reproducibility

The historical generator for the 2,100-asset dataset is unavailable; the original CSV fixture is supplied. The 30 randomized networks share the same synthetic inventory and preserve selected structural constraints; they are not independent real banking populations. Sensitivity experiments use the original graph and five variants. QARS comparators are local adaptations rather than reproduced published scores. Modeled remediation and signed test-provider acknowledgements are not evidence of deployed vendor migration. No network, production key custody, banking API or independent security audit is included. The complete historical unit-test terminal log is not included.

## Citation and licensing

Cite the manuscript title and authors above; add the final DOI after publication. Confirm ownership, release permissions and the intended code/data license with all authors before public distribution. No license has been assigned in this cleanup.
## Licensing

- Original source code: MIT License.
- Original synthetic datasets and experimental outputs: CC BY 4.0.
- Third-party materials: Their respective original licenses.
## Additional Statistical Analyses (v1.1.0)

The revised research manuscript includes additional statistical evaluations to strengthen the experimental analysis.

### Additional experiments

- Fixed-denominator topology ablation.
- Random-baseline evaluation with 3,000 draws across 30 topology variants.
- Paired bootstrap confidence interval using 100,000 resamples.

### Reproduction commands

```bash
python3 additional_analyses_v3.py
python3 paired_bootstrap.py
```

### Supporting files

- `additional_analyses_v3.py`
- `fixed_denominator_ablation.csv`
- `random_baseline_draws.csv`
- `paired_bootstrap.py`
- `bootstrap_summary.json`

The original datasets, risk model, migration methodology and primary experimental results remain unchanged from v1.0.0.
