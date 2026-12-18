# Proof development and audit

## State the mathematical target

Record domains, quantifiers, hypotheses, definitions, and the exact conclusion before choosing a proof route. Keep source wording and proposed repairs distinct. Check special and boundary cases in the permitted scope. A failed route is not a disproof.

For difficult investigation, load Attack Hard Problems rather than duplicating its research machinery. Supply mathematical proof routes, counterexample routes, useful special cases, and evidence obligations. Name what transfers from each special case to the original target.

## Build the written argument and Blueprint

Write the reason each lemma is needed. Expose every unresolved step. Reuse the project's Blueprint skill or `blueprint/README.md`. For a new project, plan required setup from the [official Lean Blueprint guide](https://github.com/PatrickMassot/leanblueprint).

Use stable statement labels. Link the relevant Lean declaration names with `\lean{...}` and record declared dependencies with `\uses{...}`. Statement dependencies and proof dependencies can differ. A `\leanok` marker is a completion assertion in the document; change it only when current evidence supports that assertion. Preserve the project's source format and build wrappers.

## Formalize without changing the question

Use the project's pinned Lean and mathlib versions. Translate the exact statement, including implicit hypotheses and typeclass assumptions. If a formulation must change, preserve the original and explain the relationship before treating the replacement as progress. Keep written statements and Blueprint mappings current with authorized source edits.

Record missing lemmas and partial results explicitly. Do not conceal a gap behind `sorry`, `admit`, a new axiom, an assumed version of the desired conclusion, or an inconsistent hypothesis. Partial files can be useful, but they remain incomplete.

## Verify distinct properties

| Check | Establishes | Does not establish |
| --- | --- | --- |
| Blueprint render | Exposition renders under the recorded tools | Proof correctness |
| Declaration-name check | Referenced declarations exist | Agreement with the intended theorem |
| Lean build | The recorded source compiles | Absence of admitted assumptions or semantic mismatch |
| Final-declaration axiom audit | Which axioms the selected declarations depend on | Acceptability of every mathematical premise |
| Correspondence review | Reviewed agreement of domains, hypotheses, quantifiers, and conclusions | A review-free guarantee of human intent |

Inspect actual declaration types and the dependency closure of final results. Use the project's axiom inventory and `#print axioms` where appropriate. Explain standard Lean axioms rather than treating every axiom as a defect. Identify nonstandard axioms, admitted obligations, `sorryAx`, unsafe trust extensions, and important assumptions separately. A text search for `sorry` alone is insufficient.

Run only checks permitted by the task. Record exact commands and outcomes, including checks not run. Inspect generated Blueprint pages or PDFs when presentation changes. Maintain separate formal-check and correspondence states even after both pass.

## Invalidate affected evidence

When C-002 changes, follow its recorded dependents transitively. Mark proof, formal, and correspondence evidence stale wherever the change can affect it. Preserve prior receipts against their original revisions. Leave unrelated claims unchanged. Do not regain a verified status merely by copying a prior badge.

Store reusable mathematical results with definitions, hypotheses, verified source revisions, and limitations. Keep failed routes with the obstruction that stopped them.
