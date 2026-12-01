import json, sys
d=json.load(open('claude_code_ontology.json'))
for i in d['instances']:
    lid=i['id'].lower()
    if 'plugin' in lid and i['class'] in ('Capability','Surface','Tool'):
        print(i['id'],'|',i['class'],'|',i['label'][:75])
print('--- held message nodes ---')
for i in d['instances']:
    if 'held' in i['id'].lower() or 'deliver' in i['id'].lower():
        print(i['id'],'|',i['class'],'|',i['label'][:80])
        print('   ', i.get('summary','')[:240])
