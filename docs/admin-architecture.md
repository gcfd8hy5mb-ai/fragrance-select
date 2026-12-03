# Owner administration architecture

Status: planned, not provisioned. Use a dedicated backend project only after owner approval of hosting and cost. Do not reuse PRISM or CostRig.

## Access boundary
- Owner account provisioned manually; no public admin registration.
- Server-enforced authorization for every private read/write, deny by default. Authentication alone is insufficient.
- Owner membership managed only through trusted administrative operations, not editable user metadata.
- Wholesale costs, supplier references, private feeds and credentials never enter public Git, browser bundles or public API responses.
- Public catalog is an explicit field-allowlisted projection of owner-approved products; no automatic whole-feed publication.
- Publication and unpublication require owner authorization; audit changes with actor and timestamp.
- Checkout stays disabled until separate launch approval.

## Acceptance gates
Test anonymous access denial, ordinary authenticated user denial, owner read/write, revocation, duplicate SKUs, unapproved product exclusion, cost exclusion and inventory changes. Test iPhone login and logout. No claims of production security until these pass.
