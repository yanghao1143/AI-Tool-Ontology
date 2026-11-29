import json, collections
p = '/home/user/Doubao/chats/38456989767971842/claude-code-resources/claude_code_ontology.json'
o = json.load(open(p, encoding='utf-8'))
c = collections.Counter(i.get('license_status', '<none>') for i in o['instances'])
for k, v in c.most_common():
    print(v, k)
