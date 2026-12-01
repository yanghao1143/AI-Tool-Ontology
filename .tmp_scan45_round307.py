import re, html, json, glob

ont = json.load(open('claude_code_ontology.json'))
inst = ont['instances']
blob = {}
for i in inst:
    blob[i['id']] = (' '.join([i.get('label', ''), i.get('name', ''), i.get('summary', ''),
                               i.get('description', ''), i['id']])).lower()

files = sorted(glob.glob('/tmp/cc_*.html'))
missing_tokens = {}
for f in files:
    t = open(f, encoding='utf-8', errors='ignore').read()
    plain = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    plain = re.sub(r'\s+', ' ', plain)
    toks = set(re.findall(r'--[a-z0-9][a-z0-9-]+|[A-Z][A-Z0-9_]{6,}', plain))
    miss = []
    for tok in sorted(toks):
        if not any(tok.lower() in b for b in blob.values()):
            miss.append(tok)
    if miss:
        print('==', f.split('/')[-1], 'unmatched:', len(miss))
        for m in miss[:25]:
            print('    ', m)
        missing_tokens[f] = miss
