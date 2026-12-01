import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
kws=['routine','trigger','scheduled task','api trigger','github trigger','webhook','thread','project batch','standing context','idle compaction','modelpricing','modelpicker','denyinstead','away summary','prompt suggestion','screen reader','fast mode','messaging socket','suggestion','terminal title']
for kw in kws:
    hits=[(i['id'],i['label'][:60]) for i in o['instances'] if kw in (i['id']+' '+i['label']).lower()]
    print('\n##',kw,len(hits))
    for h in hits[:8]: print(' ',h)
