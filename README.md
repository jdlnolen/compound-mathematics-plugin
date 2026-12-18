# Compound Mathematics

Turn a mathematical question into linked claims, written arguments, Lean Blueprint plans, and verification records. Prepare computational experiments with an explicit execution handoff.

Version 0.1.2 is an instruction-based plugin. It includes one skill, proof and experiment guidance, dossier templates, and a GEPA assessment. It does not include a Lean toolchain, an automatic optimizer service, or research hooks.

## Follow the workflow

```mermaid
flowchart LR
  Question --> Claims[Exact claims and assumptions]
  Claims --> Attack[Attack Hard Problems]
  Attack --> Blueprint[Written proof and Blueprint]
  Blueprint --> Lean[Lean proof checks]
  Lean --> Audit[Correspondence and assumption audit]
  Attack --> Protocol[Experiment protocol]
  Protocol --> Stop[Stop before execution]
  Audit --> Knowledge[Reviewed reusable findings]
  Knowledge --> Attack
```

Keep the written proof, formal checks, correspondence review, and experiment status separate. A passing check supports its recorded claim revision and scope.

## Start with the skill

The front door is [compound-mathematics](skills/compound-mathematics/SKILL.md). Read it directly in an agent, or load this package with a supported client plugin mechanism. Local loading does not establish installation or native activation in another client.

Install from the GitHub release repository:

```sh
codex plugin marketplace add jdlnolen/compound-mathematics-plugin --ref main
codex plugin add compound-mathematics@jdlnolen-compound-mathematics

claude plugin marketplace add jdlnolen/compound-mathematics-plugin
claude plugin install compound-mathematics@jdlnolen-compound-mathematics
```

Use `$compound-mathematics:compound-mathematics` in Codex or `/compound-mathematics:compound-mathematics` in Claude Code. The skill is also named `compound-mathematics`. Availability in an already open chat depends on the client refresh lifecycle. See [verification](docs/verification.md) for the reproducible checks and their scope.

For a temporary Claude Code session, `claude --plugin-dir /path/to/compound-mathematics` loads the source without persistent installation.

## Try these requests

- “Use Compound Mathematics to turn this conjecture into an attack map. Plan only.”
- “Write the proof and map its lemmas into our existing Lean Blueprint. Keep the original theorem intact.”
- “Audit whether this compiled Lean statement matches the written claim, including implicit assumptions.”
- “Prepare an experiment to investigate sharpness. Do not execute it.”
- “Assess whether this fixed, scored construction is suitable for GEPA. Do not run a search yet.”

For a difficult investigation, install or otherwise provide the [Attack Hard Problems](https://github.com/jdlnolen/attack-hard-problems) skill. It owns the bounded research loop. This plugin does not copy or bundle that dependency. For Lean work, use the project's pinned tools and Blueprint guide. Missing tools remain explicit gaps.

## Use the templates

Copy [the problem dossier](skills/compound-mathematics/templates/problem-dossier.md) for a new investigation. Give each claim a revision and stable ID. Attach check receipts to that revision. Follow [the worked example](examples/claim-review.md) for a statement mismatch and dependency change.

Copy [the experiment protocol](skills/compound-mathematics/templates/experiment-protocol.md) for computational work. Its default is preparation only. Explicit authorization and a finite budget are required for a later execution task.

The [Lean integration fixture](examples/lean-integration/README.md) includes checked proofs, an expected rejection, an axiom audit, and reproducible Lean Blueprint source. It uses the pinned Lean toolchain without a mathlib dependency.

## GEPA evidence

The [assessment](docs/gepa-assessment.md) explains suitable branches and runtime boundaries. The [synthetic report](examples/gepa-synthetic/report.md) records an actual GEPA engine run with a scripted proposer. It completed within the recorded example limit of 10 attempts and 10 minutes. It tests engine integration, not model-driven mathematical discovery.
