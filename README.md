# CTP 5: Data Contracts, Policies & Metrics (ShopFast)

Data Management & Ethics, 2 Dec 2026.

## Submission: `ctp/ctp5/diaby/`
| # | File | What it is |
|---|---|---|
| 1 | `payments.yaml` | ODCS v3 contract for payments: lint valid, `history` passes, `batch_2` (cents) fails |
| 2 | `reply_to_payments_team.md` | How to ship amounts in cents safely (1.1.0 → migration → 2.0.0) |
| 3 | `data_quality_policy.md` | One-page data quality policy |
| 4 | `governance_kpis.csv` | 7 KPIs with target, owner, W43/W48 values, RAG status, actions for RED KPIs |
| 5 | `maturity_assessment.csv` | Maturity on 18 Nov vs 2 Dec, with evidence |
| + | `governance_kpis_trend.png`, `compute_kpis.py` | 6-week KPI trend (bonus) and the script that computes the scorecard |
| + | `ex2_notes.md` | Exercise 2 notes (breaking-change checks, CI, CODEOWNERS) |

## Other folders
- `contracts/payments.yaml`: the same contract, where the CI expects it.
- `.github/workflows/data-contracts.yml`: on every PR touching `contracts/`, runs lint → test against data → breaking-change check against `main`.
- `data/`: `payments.csv` (history, euros) and `payments_batch_2.csv` (the cents batch).
- `starter/`: the course starter files, unchanged.

## Run it (from the repo root)
```bash
pip install "datacontract-cli[duckdb]==1.2.10" pandas matplotlib
datacontract lint contracts/payments.yaml
datacontract test --server history contracts/payments.yaml   # passes
datacontract test --server batch_2 contracts/payments.yaml   # fails: amounts in cents
datacontract breaking contracts/payments.yaml starter/payments_contract_v2_PROPOSED.yaml        # exit 1
datacontract breaking contracts/payments.yaml starter/payments_contract_v1_1_nonbreaking.yaml   # exit 0
python ctp/ctp5/diaby/compute_kpis.py
```
