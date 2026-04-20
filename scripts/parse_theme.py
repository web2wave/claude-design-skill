"""Parse theme-variables.js and emit JSON data used to build the reference docs."""
import re
import json
from collections import defaultdict

SRC = '/Users/igorlyubimov/web2wave/soloquiz/public/lk/sass/assets/js/theme-variables.js'
OUT = '/Users/igorlyubimov/web2wave/soloquiz/skills/web2wave-quiz/scripts/theme_parsed.json'

with open(SRC, 'r') as f:
    lines = f.readlines()

var_re = re.compile(r'"(--[^"]+)"\s*:\s*\{([^}]*)\}')
# Field values may also contain quoted strings with escaped quotes but here they don't.
field_re = re.compile(r'(\w+)\s*:\s*(?:"([^"]*)"|\'([^\']*)\')')

entries = []
for raw in lines:
    stripped = raw.lstrip()
    # skip lines commented out (leading // optional tabs/spaces)
    if stripped.startswith('//'):
        continue
    m = var_re.search(raw)
    if not m:
        continue
    varname = m.group(1)
    body = m.group(2)
    fields = {}
    for fm in field_re.finditer(body):
        key = fm.group(1)
        val = fm.group(2) if fm.group(2) is not None else fm.group(3)
        fields[key] = val
    entries.append((varname, fields))

globals_entries = [e for e in entries if 'block' not in e[1]]
block_entries = [e for e in entries if 'block' in e[1]]
by_block = defaultdict(list)
for v, f in block_entries:
    by_block[f['block']].append((v, f))

print('Total:', len(entries), 'Globals:', len(globals_entries), 'Block:', len(block_entries))
print('Unique blocks:', len(by_block))
for b, vs in sorted(by_block.items(), key=lambda x: -len(x[1])):
    print(f'  {b}: {len(vs)}')

data = {
    'globals': [[v, f] for v, f in globals_entries],
    'by_block': {b: [[v, f] for v, f in vs] for b, vs in by_block.items()},
}
with open(OUT, 'w') as out:
    json.dump(data, out, indent=2)
print('wrote', OUT)
