---
name: compound-mathematics
description: Develop mathematical questions into linked claims, written proofs, Lean Blueprint plans, formalization audits, and experiment protocols. Use for conjectures, proof development, formalization, or mathematical research handoffs. Experiments default to preparation only; bounded autoresearch uses Attack Hard Problems and optional GEPA.
---

# Compound Mathematics

Keep the intended theorem, readable argument, formal statement, and verification evidence connected. Preserve unresolved work without manufacturing a proof.

## Select the task

Read the user's scope and the project's relevant instructions, mathematical sources, and existing proof guide. Reuse its dossier and Blueprint. For a new problem, use [the dossier template](templates/problem-dossier.md). Create only the records needed for the task.

| Request | Workflow |
| --- | --- |
| Frame a question or plan a proof | State the target and assumptions, then produce an attack map or Blueprint. Stop before execution. |
| Investigate a difficult problem | Load the available `attack-hard-problems` skill. It owns the adaptive loop, action limits, and finite user-chosen budget. |
| Write or formalize a proof | Follow [proof development and audit](references/proof-workflow.md). |
| Prepare experiments | Follow [experiment preparation](references/experiment-preparation.md). Return the protocol and requested unexecuted scaffold. |
| Explore a scored subproblem | Read [GEPA selection](references/gepa.md), then Attack Hard Problems' current GEPA reference before any engine run. |
| Preserve completed work | Capture reviewed lemmas, counterexamples, failed routes, and techniques with their exact assumptions and evidence. |

If Attack Hard Problems is missing, report it. Continue independently useful statement clarification or proof planning, but do not reconstruct its loop or claim it ran. Missing Lean or Blueprint tools permit planning and written arguments; formal verification remains unperformed. Never install missing dependencies or invoke paid services without applicable authority.

## Keep evidence separate

Give each claim a stable ID and a revision. Track statement review, written-proof review, Lean checks, correspondence review, and experiment readiness separately. A Blueprint marker, declaration-name check, successful compilation, or numerical score does not establish all five.

Preserve the original target when changing a statement or its assumptions. Give the changed statement a new revision or claim ID. Mark affected dependent evidence stale. Record the exact checked source, command, result, assumptions, and remaining gaps. Do not infer human endorsement from automated checks.

## Respect execution scope

Experiments default to preparation only. Do not run simulations, parameter sweeps, benchmarks, or computational counterexample searches through setup, imports, smoke checks, CI, or delegated work. A later explicit execution instruction can authorize a bounded run; record that exception and its limits. It does not change the default for later tasks.

Within authorized formalization, Lean compilation and kernel proof checks may proceed. Treat candidate-search, external solvers, and executable tactics that do more than proof checking according to the user's action boundary. A budget grants no new action or expense.

## Return a usable result

Lead with the strongest supported result or precise unresolved claim. Link the dossier, written proof, Blueprint, formal sources, and check receipts that exist. Distinguish prepared, executed, checked, stale, and unavailable work. Give the next decision-changing step. Do not report a general theorem from finite examples.
