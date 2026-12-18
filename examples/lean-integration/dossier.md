# Claim dossier and correspondence review

Scope: an original, self-contained integration example over `Nat`, which includes
zero. The definition is `S(0)=0` and `S(n+1)=S(n)+(2*n+1)`. There is no mathlib,
external dataset, statistical inference, or empirical generalization.

| Claim revision | Written statement and Lean declaration | Dependencies | Current state |
| --- | --- | --- | --- |
| D-001 r1 | Recurrence above; `CompoundMathematics.sumOdd` | Natural-number recursion | Defined; name checked |
| C-001 r1 | Every natural `n` satisfies `S(n)=n*n`; `sumOdd_eq_square` | D-001 | Written proof reviewed; Lean checked; correspondence reviewed |
| C-002 r1 | Every natural `n` satisfies `0<n*n` | None | Refuted at zero; preserved original target |
| C-002 r2 | For every natural `n`, `0<n` implies `0<n*n`; `square_pos_of_pos` | Natural multiplication positivity | Repaired statement; written proof reviewed; Lean checked; correspondence reviewed |
| C-003 r1 | Negation of C-002 r1; `not_all_squares_pos` | Zero and irreflexivity of `<` | Written proof reviewed; Lean checked; correspondence reviewed |
| C-004 r1 | For every natural `n`, `0<n` implies `0<S(n)`; `sumOdd_pos_of_pos` | Statement: D-001. Proof: C-001 and C-002 r2 | Written proof reviewed; Lean checked; correspondence reviewed |

All abbreviated declarations in the table are in namespace `CompoundMathematics`.
Blueprint labels `def:sumodd`, `thm:square`, `thm:positive`, `thm:refutation`, and
`thm:sumpositive` map to these claims. The rendered dependency graph records the
statement and proof dependencies separately through `\uses` inside each environment.

The author compared every displayed statement with the compiled types in
`evidence/blueprint-declarations.txt`. `n` has type `Nat`, quantification is universal,
and multiplication has type `Nat -> Nat -> Nat`. C-001 includes `n=0` and has no
positivity hypothesis. C-002 r2 and C-004 require the explicit hypothesis `hn : 0<n`.
C-003 negates universal strict positivity; it does not assert that all squares are
zero or nonpositive. The recurrence matches the first `n` odd numbers, with the
empty sum at zero. The written induction step and Lean successor case use the
same recurrence and algebraic identity. This is an author correspondence review,
not an independent mathematical review or evidence of user endorsement.

The original target remains C-002 r1. Its failure does not become a success when
C-002 r2 adds a hypothesis. `Rejected.lean` tries to prove the original universal
claim without a placeholder, and Lean rejects the zero case: "Tactic `decide`
proved that the proposition 0 < 0 * 0 is false." The script captures the exact diagnostic and nonzero
result in `evidence/expected-rejection.txt` and the verification script.
C-003 supplies the separate valid formal refutation.

`Audit.lean` prints the actual theorem types, proof terms, and final declarations'
axiom inventories. C-001 and C-004 depend on standard Lean axioms `propext`
(propositional extensionality) and `Quot.sound` (quotient soundness). C-002 r2 and
C-003 do not depend on any axioms. These inventories contain no `sorryAx` or custom
axiom. The fixture introduces no axiom, placeholder proof, unsafe declaration,
or assumed version of the desired conclusion. The `omega` tactic in C-001 produces
a proof term checked by Lean; it is not an empirical search for this identity.

The verification script generates the source hashes, check time, and command outputs in
`evidence/`. `verify.sh` records the commands needed to reproduce the kernel check,
name check, intended rejection, and builds. The official LeanBlueprint 0.0.20 plugin
rendered the web page and dependency graph; pdflatex rendered a one-page PDF.
The author visually inspected the PDF: every claim and proof is legible, with no
clipping or overlap. Generated HTML was inspected for claim labels, declaration
links, and the dependency graph. Interactive browser behavior has not been checked
in this fixture receipt. plasTeX emits a nonfatal `definitionname` warning; the
rendered HTML and PDF retain the Definition 1 heading.

If a statement or proof changes, treat its recorded hash and dependent checks as
stale until rerun. In particular, changes to C-001 or C-002 r2 affect C-004.
Blueprint completion markers assert the current recorded formalization state;
the renderer does not prove those assertions. No plugin installation or native
activation conclusion follows from these results.
