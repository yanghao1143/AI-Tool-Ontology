import json, re
D=json.load(open('claude_code_ontology.json'))
checks=['flood|stdout|standard output','declined|never ran|summary line','Esc|popup|computer use','already been stopped|waiting for minutes','mcp_server_connection|built-in server','file diff|large or slow|slow git']
for pat in checks:
    rx=re.compile(pat,re.I)
    print('\n###',pat)
    n=0
    for i in D['instances']:
        text=' '.join([i['id'],i['label'],i['summary']])
        if rx.search(text):
            print(i['id'],'|',i['class'],'|',i['label']); n+=1
            if n>=10: break
