import json,re,html
ont=json.load(open('claude_code_ontology.json'))
inst=ont['instances']; rels=ont['relations']
ids={i['id'] for i in inst}
labels=[(i['label'] or '').lower() for i in inst]
summ=[(i.get('summary') or '').lower() for i in inst]
srcset=set()
for i in inst:
    for s in i.get('sources',[]): srcset.add(s)

md=open('candidates/raw/phase45_round315/changelog.md',encoding='utf-8').read()
# isolate 333 section
m=re.search(r'\*\*2\.1\.333\*\*(.*?)(?=\*\*2\.1\.\d+\*\*)',md,re.S)
sec=m.group(1)
bullets=[l[2:].strip() for l in sec.splitlines() if l.startswith('* ')]
print('333 bullets:',len(bullets))

def ids_in(text):
    return set(re.findall(r'`([^`]+)`',text))

def exists(b):
    low=b.lower()
    # backtick tokens
    toks=ids_in(b)
    for t in toks:
        tl=t.lower()
        if any(tl in lb for lb in labels): return True,'label-token'
        if any(tl in sm for sm in summ): return True,'summary-token'
    return False,None

un=[]
for b in bullets:
    ok,why=exists(b)
    if not ok: un.append(b)
print('unmatched bullets:',len(un))
for b in un:
    print('-',b[:220])

# llms url coverage
ll=open('candidates/raw/phase45_round315/llms.txt',encoding='utf-8').read()
urls=set(re.findall(r'https://code\.claude\.com\S+',ll))
urls={u.rstrip(')').rstrip('.') for u in urls}
missing=[u for u in sorted(urls) if u not in srcset]
print('\nllms urls:',len(urls),'missing:',len(missing))
for u in missing[:40]: print(' M',u)
