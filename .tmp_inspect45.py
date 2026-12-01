import json, re, html
D=json.load(open('claude_code_ontology.json'))
for i in D['instances']:
    if 'changelog' in i['id'].lower() or i['id'].startswith('release'):
        print(i['id'], i['class'], i['label'])
