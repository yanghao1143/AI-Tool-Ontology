import json
d=json.load(open('claude_code_ontology.json'))
checks=['clock.sleep','fs.read','readpath','session.redact','$.state','store.get','ui.place','ui.toast']
for i in d['instances']:
    blob=(i['id']+' '+i['label']+' '+i.get('summary',''))
    for c in checks:
        if c in blob:
            print(i['id'],'|',i['class'],'|',i['label'][:80])
            break
