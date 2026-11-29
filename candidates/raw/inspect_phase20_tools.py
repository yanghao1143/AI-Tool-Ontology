import json, pathlib, re
root = pathlib.Path('/home/user/Doubao/chats/38456989767971842/claude-code-resources')
o = json.load(open(root/'claude_code_ontology.json', encoding='utf-8'))
tools = [i for i in o['instances'] if i.get('class') in ('Tool','AgentAction')]
print('tools/actions', len(tools))
for i in tools:
    print(i['id'], '|', i['label'][:90])
