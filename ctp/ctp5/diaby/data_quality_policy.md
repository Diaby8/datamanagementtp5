# ShopFast: Data Quality Policy (1 page)

**Version** 0.1 (draft, 2026-12-02) · **Owner** Chief Data Officer (CDO) · **Approved by the Data Council on** _pending_ · **Review** every 12 months

## 1. Purpose
In November a payment feed silently switched from euros to cents: revenue was inflated ×100 and three Finance and Sales dashboards were wrong before anyone noticed. This policy makes sure that data used for decisions has an owner, written rules, and is tested **before** it is used, so the next unit change is blocked at the door instead of found by a user.

## 2. Scope
**In scope (year 1):** gold data, i.e. the models behind Finance and Sales reporting (`fct_orders`, revenue, refunds) and the sources that feed them (orders, payments, shipments).
**Out of scope (year 1):** bronze and silver layers, ad-hoc analyst sandboxes, exports to third parties (handled by the privacy policy). They join the scope in year 2.

## 3. Principles (what, not how)
1. **Every gold dataset has a named owner**, who is accountable for its quality.
2. **Rules are written down and published** in a data contract that every consumer can read.
3. **Data is tested before it is used.** Data that fails a blocking rule never reaches a dashboard.
4. **No silent change, no silent fix.** Producers announce changes; we fix only what is certain and quarantine what is in doubt. We never invent a value.
5. **Quality is measured and reported**, and the trend is shown to the Data Council every month.

## 4. Standards (measurable rules that apply to every gold dataset)
| Dimension | Standard | Threshold |
|---|---|---|
| Completeness | Mandatory fields (keys, dates, amounts, statuses) are filled | Keys **100%**; other mandatory fields **≥ 99%** |
| Uniqueness | Primary keys are unique; a key with conflicting values is quarantined | **100%** unique, **0** conflicting duplicates in gold |
| Validity | Values follow the contract: allowed values, ISO 8601 dates, ISO 4217 currency, amounts in **EUR with 2 decimals** in the expected range | **≥ 99.5%** valid rows; **0** rows outside the money range |
| Timeliness | Daily feeds arrive before 06:00 Europe/Paris | **≥ 95%** of days on time; data never older than **24 h** |

## 5. Roles (RACI)
| Activity | Owner | Steward | Custodian | Data Council |
|---|---|---|---|---|
| Define the quality rules and thresholds for a dataset | **A** | R | C | I |
| Write and publish the data contract | A | **R** | C | I |
| Run the tests in the pipeline and CI, quarantine failing rows | I | C | **A/R** | – |
| Approve a breaking change to a contract (MAJOR) | **A/R** | R | C | I |
| Grant an exception or change this policy | C | C | I | **A/R** |

## 6. Incident handling
| Severity | Example | Who is alerted | Response |
|---|---|---|---|
| **SEV 1, critical** | Wrong unit or amount, personal data exposed, gold dashboard wrong | Owner + Steward + consumers | Load blocked; alert within **1 h**; fix or rollback within **1 business day** |
| **SEV 2, high** | Conflicting duplicates, > 1% of rows quarantined, feed late > 24 h | Steward + Custodian | Alert within **4 h**; fix within **3 business days** |
| **SEV 3, low** | Label typo fixed automatically, description missing | Steward | Weekly review |

Every SEV 1 and SEV 2 incident gets a short blameless post-mortem, logged in `governance/decisions.md`.

## 7. Procedures (how: links)
Data contracts and CI checks (lint, test against data, breaking change) in `contracts/` and `.github/workflows/data-contracts.yml` · versioning and deprecation rules in `governance/contract_policy.md` · cleaning and quarantine rules in `docs/cleaning_rules.md` · CI runbook in `docs/runbook_ci.md`.

## 8. Exceptions and review
Only the **Data Council** grants an exception, in writing, for **at most 90 days**, with an owner and a fix date. Exceptions are logged and reviewed at the next Council. This policy is reviewed every 12 months, or after any SEV 1 incident.
