import json
o = json.load(open('/home/user/Doubao/chats/38456989767971842/claude-code-resources/claude_code_ontology.json', encoding='utf-8'))
for i in o['instances']:
    if i['class'] == 'HookEvent' or 'hook' in i['id'].lower():
        print(i['id'], '|', i['class'], '|', i.get('label', '')[:55])
