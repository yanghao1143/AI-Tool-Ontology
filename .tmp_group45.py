import json, collections
D=json.load(open('claude_code_ontology.json'))
g=collections.defaultdict(list)
for i in D['instances']:
    g[i['class']].append((i['id'],i['label']))
for c, vals in sorted(g.items()):
    print('\n'+c, len(vals))
    for id,label in vals[:12]: print(' ',id, '|', label)
