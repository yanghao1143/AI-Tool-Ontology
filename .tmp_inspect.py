import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
for i in o['instances']:
    if 'skill' in i['id'].lower() and i['class'] in ('Capability','Skill','PluginSkill'):
        print(i['id'],'|',i['class'],'|',i['label'][:75])
