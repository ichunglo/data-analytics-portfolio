# Drug–Target Landscape: Data Analysis

Which molecular targets had the most drugs studied in 2015–2026, and which of those recorded drugs have FDA approvals? This project combines the available evidence into a single dataset and interactive dashboard.

[Explore the dashboard](https://ichunglo.github.io/data-analytics-portfolio/drug-target-landscape/dashboard/) · [Read the blog article](https://ichunglo.github.io/posts/2026-10-02-drug-target-landscape/) · [Dataset and audit files](data/unified-landscape/)

## Data and analysis

The dashboard shows **1,684 distinct drugs with identifiable targets**: 1,620 have a qualifying study record and 827 have a mapped FDA approval from any year through 2026. These groups overlap. Of the FDA-approved drugs, 397 have an approval record dated 2015–2026. Target rankings count distinct drugs per target, and the annual graph counts FDA-recorded drugs in this dataset, not all FDA approvals. Drugs with unknown targets and non-target therapies remain in the underlying data but are not shown in the dashboard.

The combined dataset draws on Open Targets 26.12, ClinicalTrials.gov, FDA records, Therapeutic Target Database (TTD), UniProt, and [The evolving landscape of drug targets](https://doi.org/10.1038/s41573-026-01530-3). Records are reconciled conservatively using identifiers, drug names, targets and study evidence. Direct regulatory evidence takes precedence for the specific claims it supports. Ambiguous matches remain traceable in the audit files rather than being silently merged.

```mermaid
flowchart LR
  A[Open Targets and TTD] --> D[Identity and target reconciliation]
  B[ClinicalTrials.gov study records] --> D
  C[FDA records and paper supplements] --> D
  U[UniProt target names] --> D
  D --> E[Unified 2015–2026 dataset]
  D --> L[Source crosswalk and decision logs]
  E --> F[Interactive target rankings]
  E --> G[FDA approval timeline]
```

## Explore and reproduce

The [unified dataset](data/unified-landscape/unified.json) and [merge audit](data/unified-landscape/merge-audit.csv) are included. The [FDA coverage checkpoint](data/unified-landscape/fda-visible-coverage-20261231.csv), [latest FDA screen](data/unified-landscape/fda-next-report.md), [biologics review](data/unified-landscape/fda-biologics-next-report.md), [all-years FDA matching report](data/unified-landscape/fda-all-years-report.md), [FDA salt consolidation decisions](data/unified-landscape/fda-salt-identity-merges.csv), [CBER review](data/unified-landscape/fda-cber-review-20261231.md), [FDA date review](data/unified-landscape/fda-date-review-20261230.md), [historical bulk-screen report](data/unified-landscape/historical-bulk-report.md), [top-target follow-up](data/unified-landscape/top-target-review-report.md), [FDA product additions](data/unified-landscape/fda-verified-additions.csv), [top-target audit](data/unified-landscape/top-target-audit.md), [historical alias screen](data/unified-landscape/historical-alias-screen.csv), and [historical crosswalk](data/unified-landscape/historical-drug-crosswalk.csv), [candidate screen](data/unified-landscape/historical-enrichment-screen.csv), and [manifest](data/unified-landscape/manifest.json) document the source inputs and decisions. The manifest references the source paths in the blog project; rebuilding requires those source snapshots and the scripts in the [blog repository](https://github.com/ichunglo/ichunglo.github.io).

To run the dashboard locally from the repository root:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/drug-target-landscape/dashboard/`. An HTTP server is needed for the browser to load the JSON dataset.

## Interpretation

This is a conservative, incomplete snapshot, not a census of all drugs or trials. Qualifying study evidence is based on eligible experimental arms; some background treatments may remain. FDA matching is incomplete and the first mapped approval record may not be the first approval of an ingredient. Historical FDA counts include approvals later withdrawn; known withdrawals are labeled in the drug details. Historical FDA counts include approvals later withdrawn; known withdrawals are labeled in the drug details. Multi-target groups are shown separately from individual genes and do not imply a physical complex. Missing approval evidence does not establish failure or absence of approval. Counts are not clinical success rates, and drug-level approval does not establish approval for every target or indication. Earlier outputs are retained in the repository for traceability and do not feed this dashboard.
