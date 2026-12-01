import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
for i in o['instances']:
    s=(i['id']+' '+i['label']).lower()
    if any(k in s for k in ['bedrock','foundry','vertex','fable','haiku','opus','sonnet','federation','organization id','credential']):
        print(i['class'][:18], i['id'], '|', i['label'][:70])
