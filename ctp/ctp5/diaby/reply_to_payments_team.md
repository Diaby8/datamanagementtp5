# Reply to the payments team: shipping amounts in cents safely

Your PR (`payments_contract_v2_PROPOSED.yaml`) is blocked: `datacontract breaking` reports **ERROR Removed property amount** (exit 1). fct_orders and 3 Finance dashboards read `amount` in euros.

1. **v1.1.0, by 9 Dec 2026 (non-breaking):** add `amount_cents` (integer, **optional**) *next to* `amount`. Keep sending `amount` in euros, with `amount_cents = amount * 100`, plus a quality rule that checks they match.
2. **Migration, 9 Dec 2026 to 31 Jan 2027:** consumers (data team for fct_orders, Finance) switch to `amount_cents`. `amount` is marked **deprecated** in the contract with its end date.
3. **v2.0.0, on 1 Feb 2027 (breaking, announced):** remove `amount` and make `amount_cents` required. Owner Paul Girard (payments) and Finance data approve the PR (CODEOWNERS).
4. Fix the PR itself: it is labelled `1.1.0` although it is breaking. `amount_cents` is `required`. Its SQL rules still query the removed `amount` column. The limitations still say "EUROS". `card_last4` drops from `restricted` to `confidential`.
5. Until v2.0.0 is merged, any batch in cents under `amount` fails the contract test (`amount > 2000`, AVG outside 20–500) and is rejected.
