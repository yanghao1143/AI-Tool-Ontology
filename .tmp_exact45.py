import json, re, sys
D=json.load(open('claude_code_ontology.json'))
for term in sys.argv[1:]:
    rx=re.compile(term,re.I); hits=[]
    for i in D['instances']:
        text=' '.join([i['id'],i['label'],i['summary']])
        if rx.search(text): hits.append((i['id'],i['class'],i['label']))
    print('\n##',term,'hits',len(hits))
    for h in hits[:15]: print(' | '.join(h))
