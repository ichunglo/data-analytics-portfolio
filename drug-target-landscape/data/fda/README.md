# FDA approval evidence, 2015–2026

This folder holds the separately curated FDA product evidence used for the annual chart. The December 29, 2026 snapshot contains **69 verified 2026 product events**: 61 products on FDA's CDER novel-drug list and eight individually FDA-documented CBER cell or gene therapy products. It also contains 19 reviewed CBER products from 2023–2025. The CBER year-wide reviews are incomplete, so these are documented minima, not certified annual totals. FDA-reported CDER annual counts for 2015–2026 are in `annual-summary.json`; they are independent of the completeness of our product-level transcription.

- `curated-events-v2.csv` retains FDA source URLs, dates, product and ingredient names, indications where available, inclusion decisions and review status. Pending records are **not verified counts**.
- `curated-coverage.csv` records year/center review status. Partial and unreviewed coverage are not zero.
- `curated-crosswalk-v2.csv` has 17 reviewed FDA ingredient identities: ten exact canonical names and seven source-supported development-code aliases. These name matches do not establish the target responsible for an approved use. The underlying historical SQLite is not included.
- `annual-summary.json` contains FDA-published CDER totals and records incomplete CBER coverage.

The selected annual scope counts original CDER novel-drug products plus selected CBER cell and gene therapies, not all FDA approvals. FDA's CDER lists include some diagnostic imaging agents. Generics, biosimilars and later indications are outside this chart. Source links: [FDA CDER 2026 list](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2026), [FDA 2025 list](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025), [FDA 2024 annual report](https://www.fda.gov/media/184967/download), and [FDA CBER product list](https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products/approved-cellular-and-gene-therapy-products). Individual event URLs are in the CSV.

`src/fda_2026_build.py` constructs a separate SQLite layer and annual completeness manifest. Verified crosswalk entries require the same underlying v6 database for ID validation. The original target database and complete third-party source snapshots are not bundled in this repository.

## Subsequent FDA review

`curated-events-v6.csv` is the current product-event release: 390 events are verified at the stated FDA source level; historical CBER annual coverage remains incomplete. It adds 238 CDER product transcriptions cross-checked against FDA annual lists and 15 historical CBER events supported by FDA decisions. FDA annual-list summaries are not full original prescribing labels or current marketing status. Historical CBER annual coverage remains incomplete. `fda-2026-identity-review.csv` preserves the earlier candidate checkpoint; the seven whole-ingredient aliases were subsequently reviewed in `fda-alias-next-review.csv` and adopted in `curated-crosswalk-v2.csv`. Biologic-suffix and combination-component candidates still need review; no additional product-to-target mechanisms have been inferred.

FDA’s 2019 report appendix supplied all 48 original CDER products; 26 existing pending rows were checked and 22 added. The 2022 CBER BLA inventory includes REBYOTA, a live microbial therapy documented separately and outside the chart’s selected human cell/gene series. The 2022 BLA review does not establish a complete CBER annual total. FDA ingredient identity does not establish an approved indication’s target.
