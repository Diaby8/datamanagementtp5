# Ex 2: Block breaking changes in CI (notes)

## 1. `datacontract breaking payments.yaml payments_contract_v2_PROPOSED.yaml`
- Summary: **1 Error, 10 Info**
- ERROR line: `Removed | schema.payments.properties.amount | Removed property amount`
- Exit code: **1** (`$LASTEXITCODE`), so CI goes red.
- `amount_cents` added = INFO. Adding is fine; removing what consumers read is what breaks.

## 2. `datacontract breaking payments.yaml payments_contract_v1_1_nonbreaking.yaml`
- 0 Error, only Info (new optional field `payment_channel`, version 1.0.0 → 1.1.0).
- Exit code: **0**, so CI is green.

Note: the remaining INFO lines (`*.quality.[0] Removed`, `Updated` fields) come from wording differences between our payments.yaml (descriptions on quality rules, `restricted`) and the teacher's files. They are not breaking.

What the tool does NOT see (needs a human reviewer):
- v2_PROPOSED is labelled **1.1.0** even though it is breaking (it should be 2.0.0).
- Its quality rules on `amount_cents` still query `amount`, which no longer exists.
- `classification` of card_last4 going from `restricted` to `confidential` is only INFO.
- A new allowed value (e.g. `method = klarna`) is not flagged, although consumers' filters would miss it.

Tried and dropped: a quality rule on `card_last4` (0 to 9999). It made the teacher's v1.1 **breaking** (ERROR "Removed quality rule", `loosens`), because v1.1 does not have it. Removing or loosening a quality rule is breaking for consumers, so every rule added to v1.0.0 must also exist in later versions.

## 3. `ci_example/.github/workflows/data-contracts.yml`
Triggered on every PR touching `contracts/**`. Three steps:
1. **Lint**: `datacontract lint contracts/payments.yaml`
2. **Test**: `datacontract test --server history contracts/payments.yaml`
3. **Breaking**: extract the contract from the base branch (`git show origin/<base>:contracts/payments.yaml`) and run `datacontract breaking main_version.yaml pr_version.yaml`. Exit 1 fails the PR.

## 4. `ci_example/CODEOWNERS`
`/contracts/payments.yaml  @shopfast/payments-team @shopfast/finance-data`
A change needs the approval of the **producer (payments-team)** AND of the **main consumer (finance-data)**.
(Requires branch protection with "Require review from Code Owners" to actually block the merge.)

## 6. Reply to the payments team
See `reply_to_payments_team.md`.
