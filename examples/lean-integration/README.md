# Lean / LeanBlueprint integration fixture

This fixture checks the Compound Mathematics workflow on elementary natural-number
claims. It includes a complete Lean proof, a preserved false target, its repaired
statement, a deliberate compilation failure, and a Blueprint with checked source links.
It uses Lean's standard library only. It does not run GEPA or numerical experiments.

Read [the claim dossier](dossier.md), [Lean source](Claims.lean), and
[Blueprint source](blueprint/src/content.tex). The written proofs are in the Blueprint.
Running the verification script generates checked source hashes and the UTC check time in `evidence/receipt.json`.

From this directory, with the pinned Lean 4.34.0 toolchain and existing
`leanblueprint==0.0.20`, plasTeX, and TeX tools available:

```sh
./verify.sh
```

If using tools outside your PATH, set `LEAN` and `PLASTEX` to the appropriate local executables. Tool versions and receipts are generated in `evidence/`.

The script compiles `Claims.lean`, prints declaration types and final-result axioms,
requires `Rejected.lean` to fail specifically because its zero case is false,
builds the website and PDF, and checks every Blueprint declaration name and source
anchor. [Official LeanBlueprint](https://github.com/PatrickMassot/leanblueprint)
supports direct plasTeX plugin use; this fixture uses that route because it has no
Lake project or dependency downloads. It does not run the Lake-specific
`leanblueprint checkdecls` wrapper.

Generated files remain local and ignored by Git:

- Website: `blueprint/web/index.html`
- Dependency graph: `blueprint/web/dep_graph_document.html`
- PDF: `blueprint/print/print.pdf`
- Lean objects and PDF preview: `.build/`

To inspect the site, run `python3 -m http.server 8765 --directory blueprint/web`
from this directory and open `http://127.0.0.1:8765` in the in-app browser.
Lean buttons link to a static copy of the checked source, with declaration anchors;
they do not claim to be doc-gen API documentation.

Proof compilation and Blueprint rendering do not establish plugin discovery,
activation, repository privacy, publication, or client installation. Those checks
belong to the release record.
