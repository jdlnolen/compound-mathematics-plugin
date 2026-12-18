# Select GEPA for a mathematical branch

First load Attack Hard Problems and its current `references/gepa-engine.md`. It owns the shared budget, readiness criteria, engine selection, and result synthesis. This reference adds mathematical obligations.

Use GEPA when an editable candidate has a dependable evaluator and useful diagnostic feedback. Possible candidates include encoded finite constructions, solver settings, or proof-search strategies for a fixed task bank. An open conjecture without a dependable evaluator should stay in the default research loop.

## Protect the mathematical target

Fix the statement, definitions, assumptions, evaluator revision, acceptance criteria, and hard constraints before search. Keep them outside the candidate's edit authority. Parse candidates as data or use an appropriate execution boundary. Do not execute arbitrary candidate code in a privileged evaluator.

For Lean candidates, reject changes to the target statement, evaluator, allowed imports, axioms, or acceptance checks unless that change is separately part of the research question. Check the final declaration and its actual assumptions. A proof-length or speed score is meaningful only after correctness constraints pass.

For dataset tasks, separate search, selection, and untouched verification. For one construction, reserve a different correctness check. An LLM assessment of plausibility or completeness does not establish a theorem.

## Check the runtime instead of guessing

Read the actual installed version and API. Upstream `main` can differ from a published package with the same version. Pin the revision used in a run. Inspect model/proposer routing and permissions. Do not assume a Claude subprocess uses included subscription allowance, or use paid API fallback without authority.

The source assessment and synthetic receipt are in [the GEPA assessment](../../../docs/gepa-assessment.md). They describe a tested snapshot, not a permanent API contract. Do not copy its example's budget into a new run.

## Keep one budget

Count setup, calibration, evaluation, retries, engine changes, and final verification in the applicable units. Track candidate attempts and evaluator calls separately. Account for repeated evaluations. Reserve final verification before allocating search.

At the tested snapshot, `max_evals` caps evaluator-server calls. Automatic `test_set` scoring happens outside that search cap. A host must reserve and count those calls too, or omit automatic testing and perform bounded verification separately. A proposer-token cost cap is not a total spending limit.

Bound the complete process, including proposal generation and children. If a promised deadline or attempt cap cannot be enforced, do not launch that engine. Stop at the first limit and report incomplete verification honestly.

## Return evidence

Retain candidate lineage, feedback, hard-constraint failures, scores, usage, and the frozen result. Report engine execution separately from candidate-generation method, and search scores separately from correctness. A scripted proposer can test engine integration. It cannot demonstrate model-driven discovery or comparative engine quality.
