# Verification

The original synthetic Lean fixture was compiled using Lean 4.34.0 and LeanBlueprint 0.0.20. Four theorem proofs compiled, the deliberately false universal positivity statement was rejected at zero, and five Blueprint name references resolved. Standard Lean axioms were reviewed separately from the written statement correspondence. The web page, graph, and PDF rendered.

Reproduce the checks with [the integration fixture](../examples/lean-integration/README.md). Its verification script generates local evidence and does not execute GEPA. Generated outputs and raw logs are excluded from Git.

The [scenario fixtures](../tests/scenarios.md) cover statement mismatch, dependency revision, simulation preparation, missing GEPA budget, and missing Attack Hard Problems. An earlier independent instruction review returned the intended dispositions in all five scenarios: a counterexample at zero without silently repairing the target; invalidation of dependent claims only; an unexecuted protocol; a request for a finite limit and an authorized model route; and useful statement analysis without reconstructing the missing research workflow. This is historical scenario evidence; model behavior, formal correctness and native plugin activation require their own checks.

[The GEPA assessment](gepa-assessment.md) and [synthetic report](../examples/gepa-synthetic/report.md) record a prior bounded engine integration example with scripted proposals. The run is closed, with no model calls.
