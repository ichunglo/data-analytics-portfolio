# FDA approval evidence, 2015–2026

This folder holds the separately curated FDA product evidence used for the annual chart. The December 29, 2026 snapshot contains **69 verified 2026 product events**: 61 products on FDA's CDER novel-drug list and eight individually FDA-documented CBER cell or gene therapy products. It also contains 19 reviewed CBER products from 2023–2025. The CBER year-wide reviews are incomplete, so these are documented minima, not certified annual totals. FDA-reported CDER annual counts for 2015–2026 are in `annual-summary.json`; they are independent of the completeness of our product-level transcription.

- `curated-events-v2.csv` retains FDA source URLs, dates, product and ingredient names, indications where available, inclusion decisions and review status. Pending records are **not verified counts**.
- `curated-coverage.csv` records year/center review status. Partial and unreviewed coverage are not zero.
- `curated-crosswalk.csv` has ten unique exact-canonical-name identity matches to the existing target dataset and seven alias candidates. These name matches do not establish the target responsible for an approved use. The underlying historical SQLite is not included.
- `annual-summary.json` contains FDA-published CDER totals and records incomplete CBER coverage.

The selected annual scope counts original CDER novel-drug products plus selected CBER cell and gene therapies, not all FDA approvals. FDA's CDER lists include some diagnostic imaging agents. Generics, biosimilars and later indications are outside this chart. Source links: [FDA CDER 2026 list](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2026), [FDA 2025 list](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025), [FDA 2024 annual report](https://www.fda.gov/media/184967/download), and [FDA CBER product list](https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products/approved-cellular-and-gene-therapy-products). Individual event URLs are in the CSV.

`src/fda_2026_build.py` constructs a separate SQLite layer and annual completeness manifest. Verified crosswalk entries require the same underlying v6 database for ID validation. The original target database and complete third-party source snapshots are not bundled in this repository.

## Subsequent FDA review

`curated-events-v5.csv` is the current release: 342 product events are verified at the stated FDA source level and 26 remain pending. It adds 238 CDER product transcriptions cross-checked against FDA annual lists and 15 historical CBER events supported by FDA decisions. FDA annual-list summaries are not full original prescribing labels or current marketing status. Historical CBER annual coverage remains incomplete. `fda-2026-identity-review.csv` separates confirmed exact-name matches from alias, biologic-suffix and combination-component candidates; no additional product-to-target mechanisms have been inferred.
