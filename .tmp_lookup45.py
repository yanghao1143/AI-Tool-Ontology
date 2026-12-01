import json, re, sys
D=json.load(open('claude_code_ontology.json'))
terms=sys.argv[1:]
for i in D['instances']:
    text=' '.join([i['id'],i['label'],i['summary']])
    if any(t.lower() in text.lower() for t in terms):
        print('\n',i['id'],i['class'],i['label'])
        print(' ',i['summary'][:220])
        rel=[r for r in D['relations'] if r['source_id']==i['id'] or r['target_id']==i['id']]
        for r in rel[:8]: print(' ',r['relation'],r['source_id'],'->',r['target_id'])
