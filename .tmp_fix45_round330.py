import json
from pathlib import Path
p=Path('claude_code_ontology.json')
o=json.loads(p.read_text(encoding='utf-8'))
labels={i['id']:i['label'] for i in o['instances']}
fixed=0
for r in o['relations']:
    if r['relation']=='instance_of' and r['target_id']=='HookEvent' and r['source_id'] in labels:
        inst=r['source_id']
        r['source_id']='class:HookEvent'
        r['source_label']='class:HookEvent'
        r['target_id']=inst
        r['target_label']=labels[inst]
        r['relation_label']='属于类'
        fixed+=1
p.write_text(json.dumps(o,ensure_ascii=False,indent=2),encoding='utf-8')
print('fixed edges',fixed)
