import re, html, json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
h = open('/tmp/cc_changelog.html', encoding='utf-8', errors='ignore').read()
plain = html.unescape(re.sub('<[^>]+>', ' ', h))
plain = re.sub(r'\s+', ' ', plain)
# latest prose region: after sidebar list; start at first 'Improved /design-login'
start = plain.find('Improved /design-login')
seg = plain[start:]

o = json.load(open(os.path.join(ROOT, 'claude_code_ontology.json'), encoding='utf-8'))
inst = o['instances']
def txt(x):
    p = [x.get('id', ''), x.get('label', ''), x.get('summary', '')]
    p += [str(v) for v in (x.get('attributes') or {}).values()]
    return ' '.join(p).lower()
lookup = '\n'.join(txt(x) for x in inst)

slashes = sorted(set(re.findall(r'/[a-z][a-z0-9-]+', seg)))
flags = sorted(set(re.findall(r'--[a-z0-9][a-z0-9-]+', seg)))
envs = sorted(set(re.findall(r'\b[A-Z][A-Z0-9_]{5,}\b', seg)))

un_slash = [s for s in slashes if s.lower() not in lookup]
un_flag = [f for f in flags if f.lower() not in lookup]
un_env = [e for e in envs if e.lower() not in lookup]
print('slash total', len(slashes), 'unmatched', un_slash)
print('flag total', len(flags), 'unmatched', un_flag)
print('env total', len(envs), 'unmatched', un_env)
