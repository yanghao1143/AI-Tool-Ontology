import json, re, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(os.path.join(ROOT, 'claude_code_ontology.json'), encoding='utf-8'))
inst = o['instances']

# Build lookup text: id, label, all attribute strings, summary
def inst_text(i):
    parts = [i.get('id',''), i.get('label',''), i.get('summary','')]
    for v in (i.get('attributes') or {}).values():
        parts.append(str(v))
    return ' '.join(parts).lower()

lookup = [inst_text(i) for i in inst]
ids = {i['id'] for i in inst}

h = open('/tmp/cc_changelog.html', encoding='utf-8', errors='ignore').read()
a = h.find('2.1.332')
b = h.find('2.1.331', a)
block = h[a:b]
tokens = sorted(set(re.findall(r'`([^`]+)`', block)))

unmatched = []
for t in tokens:
    tl = t.lower()
    if any(tl in txt for txt in lookup):
        continue
    unmatched.append(t)

print('332 unique backtick tokens:', len(tokens))
print('unmatched:', len(unmatched))
for u in unmatched:
    print(' -', u)

# Also scan English llms doc slugs already checked separately; report class coverage
classes = sorted({i['class'] for i in inst})
print('classes used:', len(classes))
