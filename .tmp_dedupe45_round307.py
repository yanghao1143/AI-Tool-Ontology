import re, html, json
from collections import Counter

t = open('/tmp/cc_changelog.html', encoding='utf-8', errors='ignore').read()
order = []
for v in re.finditer(r'2\.1\.\d+', t):
    x = v.group(0)
    if x not in order:
        order.append(x)
print('first-occurrence order top:', order[:6])
dates = re.findall(r'(November|October|September)\s+\d{1,2},\s*2026', t)
print('dates:', dates[:8])

ont = json.load(open('claude_code_ontology.json'))
inst = ont['instances']
labels = {}
for i in inst:
    labels[(i.get('label') or i.get('name', '')).lower()] = i['id']
existing = set(labels.keys())

flags = set(re.findall(r'`(--[a-z0-9-]+|[A-Z][A-Z0-9_]{5,})`', t))
missing = []
for f in sorted(flags):
    fk = f.lower().strip('`')
    if fk not in existing and not any(fk in e for e in existing):
        missing.append(f)
print('unmatched identifiers:', len(missing))
for x in missing[:50]:
    print(' ?', x)

# source URL coverage
sources = set()
for i in inst:
    s = i.get('source_url') or i.get('source') or ''
    if isinstance(s, list):
        sources.update(x for x in s if x)
    elif s:
        sources.add(s)
print('instances', len(inst), 'sources', len(sources))
