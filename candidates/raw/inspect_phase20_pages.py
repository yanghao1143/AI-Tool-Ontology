import json, re, pathlib, urllib.parse
root = pathlib.Path('/home/user/Doubao/chats/38456989767971842/claude-code-resources')
o = json.load(open(root/'claude_code_ontology.json', encoding='utf-8'))
paths = set()
for i in o['instances']:
    for u in ([i.get('source_url')] if i.get('source_url') else []) + (i.get('sources') or []):
        if u:
            p = urllib.parse.urlparse(u).path
            paths.add(p.rstrip('/'))
sitemap = (root/'candidates/raw/round136_sitemap.xml').read_text(encoding='utf-8')
sm = set(x.rstrip('/') for x in re.findall(r'/docs/en/[^\s<]+', sitemap))
missing = sorted(p for p in sm if p not in paths)
print('ontology doc paths', len(paths), 'sitemap', len(sm), 'missing', len(missing))
for p in missing: print(p)
