# Cryptographic Exposure Workbench — market and system specification v2

## Ideal customer profile
Fintech software vendors with crypto migration backlog; PKI or platform leads; MSP/MSSPs with contracted migration work. Exclude buyers asking for unsupported certification or a generic scanner.

## Commercial offer and unit economics
One application inventory and migration dependency report; fixed price hypothesis US$1,490, follow-on remediation sprint US$4,900; actual scope and cost determine quote. Verify payer, budget, exact acceptance and cost before agreeing a contract. No assumed demand or collected revenue. Model contribution as collected service fee minus direct delivery, partner fees, compute and founder labor. Sell existing capability independently of productization.

## Benchmark and reuse matrix (2026-12-05)
- [PQCA CBOMkit architecture](https://pqca.org/blog/2026/pqca-cbomkit-architecture/): Detection rules and asset model; reuse rather than invent scanner. Public documented reference, not measured parity.
- [NIST migration](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/): Inventory, cryptographic risk and migration. Public documented reference, not measured parity.
- [PKIC CBOM tooling](https://pkic.github.io/cbom/tooling/): Compare CBOM interoperability. Public documented reference, not measured parity.
- [IBM](https://www.ibm.com/products/quantum-safe): Enterprise discovery and migration. Public documented reference, not measured parity.
- [Keyfactor](https://www.keyfactor.com/products/cryptographic-discovery-inventory/): Inventory and monitoring. Public documented reference, not measured parity.

## System design
Authorized inventory → normalized usage identity → labeled detection quality → dependency/coverage exceptions → migration backlog → verified retest. Native Clinic handles customer delivery; no live key access.

## Acceptance metrics
Precision, recall, false negatives by algorithm and purpose, inventory coverage vs scoped population, schema compatibility, remediation retest and labor per asset.

## Current deliverable
Run `python workbench.py fixtures/workbench.json` and `python -m unittest discover -s tests -v`. The workbench accepts explicit evidence; synthetic tests do not establish upstream or production performance.

## Next production qualification
Pin CBOMkit detector and run against a labeled multi-language corpus; compare to existing inventory triage. Then validate CycloneDX export; test a real buyer-owned migration. Pin upstream revisions, verify licenses, run positive/negative tests, retain reproducible receipts. Use existing signal and execution infrastructure; no new paid service. Source-linked buyer response, accepted scope, actual delivery and cleared cash are distinct. Do not hold legitimate sales for benchmark completion.
