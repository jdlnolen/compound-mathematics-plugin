#!/bin/sh
# Run from this fixture directory. Uses existing tools; installs nothing.
set -eu
: "${LEAN:=lean}"
: "${PLASTEX:=plastex}"
mkdir -p .build evidence blueprint/print
"$LEAN" --version > evidence/lean-version.txt
"$LEAN" -o .build/Claims.olean Claims.lean > evidence/lean-build.txt 2>&1
LEAN_PATH="$PWD/.build" "$LEAN" Audit.lean > evidence/declarations-and-axioms.txt 2>&1
if "$LEAN" Rejected.lean > evidence/expected-rejection.txt 2>&1; then
  echo 'ERROR: false universal positivity claim was accepted' >&2
  exit 1
fi
# Failures from unavailable tools must not count as the intended rejection.
grep -q 'Tactic `decide` proved that the proposition' evidence/expected-rejection.txt
grep -q 'is false' evidence/expected-rejection.txt
(cd blueprint/src && "$PLASTEX" -c plastex.cfg web.tex) > evidence/blueprint-web.txt 2>&1
(cd blueprint/src && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../print print.tex) > evidence/blueprint-pdf.txt 2>&1
(cd blueprint/src && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../print print.tex) >> evidence/blueprint-pdf.txt 2>&1
python3 link_sources.py
python3 - <<'PY'
from datetime import datetime, timezone
import hashlib, json
from pathlib import Path
files = ['Claims.lean', 'Rejected.lean', 'Audit.lean', 'lean-toolchain', 'blueprint/src/content.tex', 'blueprint/src/web.tex', 'blueprint/src/print.tex', 'blueprint/src/plastex.cfg', 'verify.sh', 'link_sources.py']
record = {'checked_at': datetime.now(timezone.utc).isoformat(), 'source_sha256': {f: hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in files}, 'lean_build': 'pass', 'declaration_and_axiom_audit': 'pass; see declarations-and-axioms.txt', 'negative_fixture': 'rejected as expected; see expected-rejection.txt', 'blueprint_web': 'pass', 'blueprint_pdf': 'pass', 'semantic_correspondence': 'author-reviewed separately in dossier.md; not inferred from these commands'}
Path('evidence/receipt.json').write_text(json.dumps(record, indent=2) + '\n')
PY
printf 'PASS: Lean build, declarations/axioms, expected rejection, Blueprint web/PDF and source links\n'
