# Registry next review — manual-only pairs

This published follow-up covers the 2,694 study–drug pairs with no corroborated row in the prior review, comprising 3,232 original candidate rows. All 2,694 remain unresolved; zero have been promoted to a second tier. Pair dispositions are disjoint from the prior set of pairs with a corroborated row.

## Evaluation

One candidate bulk rule would accept a unique registry primary name, also a unique ChEMBL preferred name and a unique base name, when the primary name differs from the canonical base name. There are 264 manual-only pairs with a row whose sole prior reason is `not_canonical_name`. This rule is not adopted: the saved ChEMBL preferred name independently observes the primary name but does not establish that the different base canonical name and alias denote the same identity. Examples include tramadol versus tramadol hydrochloride, Zithromax versus azithromycin, and GS-7340 versus tenofovir alafenamide; these require explicit salt, product, or code evidence. Other-name-only matches can refer to complex interventions and similarly do not establish the intervention identity. Counts are not a claim that the examples are incorrect.

Reasons overlap at pair level: 1,785 pairs include an other-name-only match, 1,672 include a nonunique base name, and 117 include duplicate interventions. Control, combination, quality and ignored-alias safeguards remain applicable. No target, mechanism, treatment/comparator role, efficacy, approval or exact-product inference is made. ChEMBL and the base may share upstream sources; name agreement does not establish independent chemical identity.

## Outputs and tests

`registry-next-review-pairs.csv` gives one unresolved disposition per manual-only pair. `registry-next-review-unresolved-rows.csv` retains all original fields and rows for those pairs. `registry-next-review-summary.json` records input and output hashes and counts; the original report, evidence and source snapshots are unchanged. The reproducible builder refuses to overwrite outputs.

Run `python -B registry-next-review-test.py` and `python -B -m unittest -v test_registry_review` from this directory. Three follow-up tests passed, covering pair disjointness, complete row preservation, and hashes/counts; nine original review tests passed, including source hashes and rule safeguards. These are functional checks, not an independently adjudicated accuracy study.

Further promotion requires separately sourced, versioned evidence connecting both names or identifiers to the same ingredient, intervention-level examination for combinations and controls, collision checks, and independent adjudication. The snapshot only contains candidate rows, so excluded upstream matches remain outside scope.
