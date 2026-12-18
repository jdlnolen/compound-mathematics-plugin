"""Check Blueprint declaration names and create a small static source viewer."""
import html
from pathlib import Path
import re
import os
import subprocess

source = Path('Claims.lean').read_text()
linked = sorted(set(re.findall(r'\\lean\{([^}]+)\}', Path('blueprint/src/content.tex').read_text())))
audit = Path('.build/BlueprintDeclarations.lean')
audit.write_text('import Claims\n' + ''.join(f'#check {name}\n' for name in linked))
env = dict(os.environ, LEAN_PATH=str(Path('.build').resolve()))
result = subprocess.run([os.environ.get('LEAN', 'lean'), str(audit)], env=env, text=True, capture_output=True)
Path('evidence/blueprint-declarations.txt').write_text(result.stdout + result.stderr)
result.check_returncode()
parts = ['<!doctype html><html lang="en"><meta charset="utf-8"><title>Checked Lean source</title><style>body{max-width:70rem;margin:2rem auto;font:16px/1.5 system-ui}pre{white-space:pre-wrap;background:#f0f3f6;padding:1rem}span{scroll-margin-top:2rem}</style><h1>Checked Lean source</h1><p>Static source snapshot, not doc-gen API output. <a href="../../index.html">Blueprint</a></p><pre>']
anchors = set()
for line in source.splitlines():
    match = re.match(r'(?:def|theorem) (\w+)', line)
    if match:
        name = 'CompoundMathematics.' + match[1]
        anchors.add(name)
        parts.append(f'<span id="doc/{name}"></span>')
    parts.append(html.escape(line))
missing = set(linked) - anchors
if missing:
    raise ValueError(f'Missing source anchors: {missing}')
parts.append('</pre></html>')
output = Path('blueprint/web/lean/find/index.html')
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text('\n'.join(parts))
print(f'Checked {len(linked)} Blueprint declaration names and source anchors.')
