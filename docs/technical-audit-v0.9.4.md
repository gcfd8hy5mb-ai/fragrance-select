# Technical audit — v0.9.4
Baseline commit e32c1494017558a43c0e8e9eb26eae0e172a7db2. GitHub Actions run 48439512356, build and deploy succeeded; logs confirm 19/19 Python tests (11 catalog, 8 order). JavaScript syntax checks passed. Zero approved public records. Source inspection is not browser execution or a penetration test.

## Findings and remediation
| ID | Priority | Finding | Acceptance criterion |
|---|---|---|---|
| FS-01 | Launch blocker | Dedicated backend and owner/customer authorization not provisioned; Firestore rules staged only | Emulator and deployed authorization tests, tenant isolation, revocation |
| FS-02 | Launch blocker | Order model trusts a boolean verified-payment flag; no processor signature verification, event deduplication, transactional stock reservation or reconciliation | Verified server-side webhooks and idempotent payment/fulfillment transitions |
| FS-03 | High | Missing or empty public-catalog script falls back to sample products | Explicit preview/live modes; missing live data fails closed, intentionally empty live catalog remains empty |
| FS-04 | High | Publication validation accepts arbitrarily old verification dates; approval is a file flag, not an audited owner decision | Freshness policy and owner-authenticated publication audit |
| FS-05 | High | Main image archive is extracted broadly; product bundle validates magic bytes but not decoded dimensions or duplicate entries | Allowlisted safe extraction, size limits, decoded image validation |
| FS-06 | High | Staged Firestore rules use hasAll rather than hasOnly; no uniqueness or revision checks | Strict schema, duplicate SKU and concurrency tests before deployment |
| FS-07 | Medium | Cart/wishlist writes both storage keys; concurrent tabs can lose updates; catalog changes prune unknown IDs | Independent writes, concurrency and migration tests |
| FS-08 | Medium | Unknown routes fall back to catalog; featured navigation bypasses common reset | Explicit route handling and navigation regression tests |
| FS-09 | Medium | Small mobile controls and layered CSS; actual layout and accessibility unverified | Browser viewport and keyboard tests, physical iPhone Safari acceptance |
| FS-10 | Medium | Account and admin order demos are independent and inconsistent | Shared authoritative order source, access isolation |
| FS-11 | Medium | Build syntax tests are not browser behavior tests; no live nonempty catalog deployment tested | Automated browser suite and nonempty synthetic catalog build fixture |
| FS-12 | Launch blocker | Supplier, shipping/tax, payment, policy, image rights, and actual stock not finalized | Verified business integrations and end-to-end sandbox checkout before activation |

## Release disposition
Preview deployment passed. Commercial launch NOT approved. No real customer data or payments should be accepted. Keep approved visual design, noindex and checkout disabled. No secrets or full supplier feeds in public repository. No fixes or production configuration changes in this audit batch. Browser, performance, archive contents and deployed backend tests not executed.
