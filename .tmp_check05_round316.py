import json

d = json.load(open('claude_code_ontology.json'))
t = json.load(open('tbox_definition.json'))

relsig = {r.get('id') or r.get('name') for r in t['relation_types']}
usedrel = {r['relation'] for r in d['relations']}
print('relations not in sig:', sorted(usedrel - relsig))

ids = [i['id'] for i in d['instances']]
print('total ids', len(ids), 'unique', len(set(ids)))

seen = {}
dup = 0
for r in d['relations']:
    k = (r['source_id'], r['relation'], r['target_id'])
    if k in seen:
        dup += 1
    seen[k] = 1
print('duplicate triples:', dup)

# dangling endpoints
inst = {i['id'] for i in d['instances']}
dangling = []
for r in d['relations']:
    if not r['source_id'].startswith('class:') and r['source_id'] not in inst:
        dangling.append(('src', r['source_id']))
    if not r['target_id'].startswith('class:') and r['target_id'] not in inst:
        dangling.append(('tgt', r['target_id']))
print('dangling endpoints:', len(dangling))
for x in dangling[:10]:
    print(' ', x)
