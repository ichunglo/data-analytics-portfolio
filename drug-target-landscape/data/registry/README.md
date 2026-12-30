# ClinicalTrials.gov evidence snapshot

The December 29, 2026 snapshot contains 24,328 interventional drug or biologic studies with a study start date in 2025–2026 through the cutoff. After phase selection, a unique exact-name match to an existing drug record, and exclusion of placebo-named interventions, the local candidate layer contains 6,535 studies, 1,582 drug records and 11,437 distinct study–drug pairs. The downloadable summary is in `candidate-summary-2025-2026.json`.

These are **candidate name matches**, not confirmed drug identities, target-specific trial evidence, first clinical entry, or a complete list of drugs investigated in the period. Estimated study starts are retained; the study phase need not describe each intervention's development phase. Drugs absent from the existing target database are outside this matching step. Ambiguous aliases are retained for local review. The candidates do not drive the public target rankings until reviewed.

The full registry snapshot and candidate SQLite remain local. Source: [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api). The local Scientific_Blog project includes `scripts/collect_2025_2026_registry_snapshot.py` and a page-hash manifest for retrieval and matching.

## Name review

`registry-name-review-2025-2026.csv.gz` has 15,771 review rows, including NCT and ChEMBL identifiers and source links. Of 11,437 study–drug candidate pairs, 8,743 have a corroborated ingredient name across the registry, baseline and ChEMBL 37 snapshot; 2,694 pairs need further review. Name agreement is not verification of product identity, trial role, target or outcome. The pairs do not change target counts. ChEMBL and the baseline may share upstream sources. Source: [ChEMBL](https://www.ebi.ac.uk/chembl/) and [ClinicalTrials.gov](https://clinicaltrials.gov/data-api/about-api). The associated summary contains input hashes, and the full audit remains local.

`registry-next-review-pairs.csv` and its summary preserve the 2,694 manual-only pairs. A follow-up review found no defensible bulk identity rule for those pairs, so they remain unresolved.
