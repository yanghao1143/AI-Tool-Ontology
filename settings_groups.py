import json,collections
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
rel=collections.defaultdict(list)
for r in o['relations']: rel[r['source_id']].append(r)
for i in o['instances']:
    if i['id'].startswith('setting_') and len(rel[i['id']])>=2:
        print(i['id'],'|',i['label'][:70],'| rel',len(rel[i['id']]))
        for r in rel[i['id']][:4]: print('   ',r['relation'],'->',r['target_id'])
