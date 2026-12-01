import json,re,html
o=json.load(open('claude_code_ontology.json'))
inst=o['instances']
def norm(s): return re.findall(r"[a-z0-9_.-]+",(s or '').lower())
corpus=[]
for i in inst:
    txt=' '.join([i['id'],i.get('label',''),i.get('summary',''),' '.join(i.get('sources',[])),json.dumps(i.get('attributes',{}),ensure_ascii=False)])
    corpus.append((i['id'],set(norm(txt))))
bullets=json.load(open('candidates/raw/phase10_round322_333_bullets.json'))
stop={'the','a','an','to','of','and','in','for','on','with','that','this','your','you','now','now.','is','are','now','now,','now','now','now','now','now','now'}
flag=[]
for b in bullets:
    t=b['text']; w=set(norm(t))-stop
    best=0; bestid=None
    for cid,cw in corpus:
        if not w: break
        ov=len(w&cw)/len(w)
        if ov>best: best,bestid=ov,cid
    if best<0.34:
        flag.append((round(best,2),bestid,t[:180]))
flag.sort()
print('flagged',len(flag),'of',len(bullets))
for f in flag[:60]:
    print(f[0],f[1],'|',f[2])
