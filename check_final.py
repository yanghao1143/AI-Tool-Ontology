import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
terms=['survey','git status','git snapshot','git instructions','terminal title','recap','away','ignored variable','host-owned','messaging token','hosting environment','cron expression','time zone prefix','one-off','schedule trigger']
for term in terms:
    print('\n##',term)
    for i in o['instances']:
        s=(i['id']+' '+i['label']+' '+(i.get('summary') or '')+' '+json.dumps(i.get('attributes',{}),ensure_ascii=False)).lower()
        if term in s: print(i['class'],i['id'],'|',i['label'][:95])
