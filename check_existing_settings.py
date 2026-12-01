import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
terms=['autoConnect','auto connect','disable feedback','feedback survey','git instructions','terminal title','away summary','file checkpointing','skip auto install','messaging socket','account uuid','screen reader','cron tz','time zone']
for term in terms:
    print('\n##',term)
    for i in o['instances']:
        s=(i['id']+' '+i['label']+' '+(i.get('summary') or '')+' '+json.dumps(i.get('attributes',{}),ensure_ascii=False)).lower()
        if term in s: print(i['class'],i['id'],'|',i['label'][:80])
