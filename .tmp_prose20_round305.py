import re, html, json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
h = open('/tmp/cc_changelog.html', encoding='utf-8', errors='ignore').read()
plain = html.unescape(re.sub('<[^>]+>', ' ', h))
plain = re.sub(r'\s+', ' ', plain)
i = plain.find('2.1.332')
j = plain.find('2.1.331', i + 10)
seg = plain[i:j]
print('seg len', len(seg))
print(seg[:2500])

# identifiers: CLI flags, env vars, camelCase settings keys
flags = sorted(set(re.findall(r'--[a-z0-9][a-z0-9-]+', seg)))
envs = sorted(set(re.findall(r'\b[A-Z][A-Z0-9_]{4,}\b', seg)))
print('\nFLAGS', len(flags))
for f in flags: print('  f', f)
print('ENVS', len(envs))
for e in envs: print('  e', e)

o = json.load(open(os.path.join(ROOT, 'claude_code_ontology.json'), encoding='utf-8'))
inst = o['instances']
def txt(x):
    p = [x.get('id',''), x.get('label',''), x.get('summary','')]
    p += [str(v) for v in (x.get('attributes') or {}).values()]
    return ' '.join(p).lower()
lookup = [txt(x) for x in inst]
un = [f for f in flags if f.lower() not in '\n'.join(lookup)]
une = [e for e in envs if e.lower() not in '\n'.join(lookup)]
print('\nunmatched flags:', un)
print('unmatched envs:', une)
