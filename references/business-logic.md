# Business logic and SaaS abuse

Use controlled fixtures and a sandbox. Never create real accounts in bulk, charge real cards, or consume third-party quota to demonstrate abuse. Define the product policy first: a free trial without a card is a legitimate design, not intrinsically a vulnerability. If the business requires one trial per eligible customer, verify that invariant rather than treating every new email as a distinct customer. No control perfectly prevents identity cycling.

| Scenario | Expected security property |
|---|---|
| Trial eligibility | Server-side eligibility decision uses the declared policy and durable history; an ineligible test fixture is denied. |
| New account / same eligible identity | In an isolated fixture, a second account linked to the same policy-defined identity cannot get a second trial where prohibited. Avoid unnecessary personal data collection. |
| Deletion and re-registration | Retention of minimum lawful eligibility signals follows policy; deletion does not unintentionally reset entitlements. |
| Concurrent starts | Atomic transaction/unique constraint or equivalent prevents overlapping grants for the same identity. |
| Trial expiry | Server clock and entitlement checks deny premium operations after expiry, including background jobs and alternate clients. |
| Payment / upgrades | Provider-verified server state governs paid entitlement; client claims cannot activate paid features. |
| Webhooks | Validate signature, event type, ownership, replay/idempotency and out-of-order delivery; fail closed on invalid events. |
| Cancellation / refunds | Access follows product policy for cancellation, failed payment, refunds and renewal. |
| Quotas | Enforce per-account/tenant limits and global cost budget for expensive features; check concurrent operations. |
| Pricing | Server calculates prices, currency, quantity, discounts and limits. |
| Tenant isolation | Users cannot read, modify or export another tenant's data or jobs. |

Possible design: email verification, proportionate signup and trial-start limits, privacy-conscious risk signals, durable eligibility ledger, atomic trial creation, server-side entitlement checks, and quotas. Payment method collection or verification is an optional product decision with conversion, privacy and accessibility tradeoffs; use a payment provider instead of storing raw card data. IP or device signals alone are not reliable identity proof; avoid blanket bans on shared networks. Do not expose anti-abuse thresholds or customer identifiers in public reports.

## Route optimization application profile

For an app like Melhor Rota, add checks for route ownership across API/export/share links; authorization for saved addresses and driver data; premium-only optimization endpoints; maximum stops, batch size, optimization timeout, concurrent jobs and per-user/global spend limits; map API key restrictions and quota alerts; third-party geocoding input validation; privacy of coordinates and retention; queue job ownership; malformed or oversized route inputs; trial history and paid access as above. Use synthetic addresses or local stubs, never live customer routes. Record the exact business entitlement policy before asserting a defect.
