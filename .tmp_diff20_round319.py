import json, re, html, glob, os
d=json.load(open('claude_code_ontology.json'))
existing_tokens=set()
for i in d['instances']:
    blob=(i['id']+' '+i['label']+' '+i.get('summary','')+' '+ ' '.join(i.get('attributes',{}).keys()) if isinstance(i.get('attributes'),dict) else i['id'])
    for m in re.findall(r'\$\.[A-Za-z.]+', blob):
        existing_tokens.add(m)
# load pages
tokens={}
for f in glob.glob('candidates/raw/phase20_round319/mods-*.html'):
    h=open(f,encoding='utf-8',errors='ignore').read()
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^:><]*>',' ',h)))
    for m in re.findall(r'\$\.[A-Za-z][A-Za-z0-9.(){}]*', t):
        tokens.setdefault(re.sub(r'[(){}]','',m), set()).add(os.path.basename(f))
missing=[(k,v) for k,v in sorted(tokens.items()) if k not in existing_tokens]
print('page methods:',len(tokens),'missing vs ontology:',len(missing))
for k,v in missing:
    print(' MISSING',k, sorted(v))
EOF
