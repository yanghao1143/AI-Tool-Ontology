import json,re,glob,os
o=json.load(open('claude_code_ontology.json'))
inst=o['instances']
existing=set()
for i in inst:
    blob=json.dumps(i,ensure_ascii=False)
    existing|=set(re.findall(r'\$\.[a-zA-Z0-9_.]+',blob))
    existing|=set(re.findall(r'[A-Z][A-Z0-9_]{5,}',blob))
    existing|=set(re.findall(r'--[a-z][a-z0-9-]+',blob))
notes=[]
md=open('/tmp/cc_changelog.md',encoding='utf-8').read()
body=re.split(r'\*\*2\.1\.333\*\*',md)[1].split('**2.1.332**')[0]
for b in re.findall(r'^\* (.*)$',body,re.M):
    for t in set(re.findall(r'[A-Z][A-Z0-9_]{5,}',b))|set(re.findall(r'--[a-z][a-z0-9-]+',b)):
        if t not in existing:
            notes.append((t,'changelog 2.1.333',b[:150]))
for f in sorted(glob.glob('/tmp/doc_*.md')):
    txt=open(f,encoding='utf-8',errors='ignore').read()
    for t in set(re.findall(r'[A-Z][A-Z0-9_]{5,}',txt))|set(re.findall(r'--[a-z][a-z0-9-]+',txt)):
        if t not in existing:
            notes.append((t,os.path.basename(f),''))
seen=set(); uniq=[]
for n in notes:
    if n[0] and n[0] not in seen:
        seen.add(n[0]); uniq.append(n)
os.makedirs('candidates/raw/phase00_round327',exist_ok=True)
with open('candidates/raw/phase00_round327/retained.md','w',encoding='utf-8') as fh:
    fh.write('# Phase00 round327 retained candidates (not admitted to ABox)\n\n')
    fh.write('Dedupe against disk ontology: changelog latest 2.1.333 (Nov 30 2026); llms.txt 221 URLs all matched normalized sources.\n\n')
    for t,src,ctx in uniq:
        fh.write(f'- `{t}` - {src} - {ctx}\n')
print('retained',len(uniq))
