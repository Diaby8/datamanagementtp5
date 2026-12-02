# Reply to the payments team: shipping amounts in cents safely

1. Your v2 PR is blocked (`datacontract breaking`: removed `amount`, exit 1); it is also mislabelled 1.1.0, and its rules still query `amount`.
2. **v1.1.0 by 9 Dec 2026:** add `amount_cents` (integer, optional) next to `amount`, kept in euros, with a rule `amount_cents = amount * 100`.
3. **9 Dec 2026 to 31 Jan 2027:** `amount` is marked deprecated; the data team (`fct_orders`) and Finance switch to `amount_cents`.
4. **v2.0.0 on 1 Feb 2027:** remove `amount`, make `amount_cents` required; payments-team and finance-data approve (CODEOWNERS).
5. Until then, any batch sending cents in `amount` fails the contract (`amount > 2000`, average outside 20–500) and is rejected.
