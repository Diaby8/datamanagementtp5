# ShopFast: Data Quality Policy (1 page)

**Version** 0.1 (draft, 2026-12-02) · **Owner** Chief Data Officer (CDO) · **Approved by the Data Council on** _pending_ · **Review** every 12 months

## 1. Purpose
In November the payments feed switched amounts from euros to cents without warning: every revenue figure built on it, in `fct_orders` and the 3 dashboards downstream, would be 100 times too high. This policy makes sure gold data has an owner, written rules, and is tested **before** use, so the next change is blocked at the source instead of found downstream.

## 2. Scope
**In (year 1):** gold data behind Finance and Sales reporting (`fct_orders`, revenue, refunds) and the sources feeding it (orders, payments, shipments).
**Out (year 1):** bronze and silver layers, analyst sandboxes. They join in year 2.

## 3. Principles
1. Every gold dataset has a **named owner**, accountable for its quality.
2. Rules are **written and published** in a data contract that every consumer can read.
3. Data is **tested before use**; data failing a blocking rule never reaches a dashboard.
4. **No silent change, no silent fix:** we fix only what is certain, quarantine what is in doubt, never invent a value.
5. Quality is **measured**, and the trend is shown to the Data Council every month.

## 4. Standards (every gold dataset)
| Dimension | Standard | Threshold |
|---|---|---|
| Completeness | Mandatory fields filled | Keys 100%; other mandatory fields ≥ 99% |
| Uniqueness | Primary keys unique | 100%; conflicting duplicates quarantined |
| Validity | Allowed values, ISO dates and currency, amounts in EUR in the contract range | ≥ 99.5% valid rows; 0 amounts out of range |
| Timeliness | Daily feeds delivered before 06:00 Europe/Paris | ≥ 95% of days on time; never older than 24 h |

## 5. Roles (RACI)
| Activity | Owner | Steward | Custodian | Data Council |
|---|---|---|---|---|
| Set rules and thresholds for a dataset | **A** | R | C | I |
| Write and publish the data contract | A | **R** | C | I |
| Run the tests in CI and quarantine failing rows | I | C | **A/R** | – |
| Fix a quality incident at its source | **A** | C | R | I |
| Grant an exception or change this policy | C | C | I | **A/R** |

A **breaking contract change** follows the contract life cycle: the producer proposes (R), the main consumer approves (A), the data platform runs the checks.

## 6. Incident handling
| Severity | Example | Alert | Response |
|---|---|---|---|
| **SEV 1** | Wrong unit or amount, personal data exposed | Owner, steward, consumers within **1 h** | Load blocked; fixed within **1 business day** |
| **SEV 2** | Conflicting duplicates, > 1% rows quarantined, feed > 24 h late | Steward, custodian within **4 h** | Fixed within **3 business days** |
| **SEV 3** | Label typo fixed automatically | Steward, weekly review | Next sprint |

SEV 1 and SEV 2 get a blameless post-mortem, presented to the Data Council.

## 7. Procedures (in this repo)
Contract `contracts/payments.yaml` · CI gate (lint, test, breaking change) `.github/workflows/data-contracts.yml` · KPIs `ctp/ctp5/diaby/governance_kpis.csv`.

## 8. Exceptions
Only the Data Council grants an exception: in writing, **90 days max**, with an owner and a fix date.
