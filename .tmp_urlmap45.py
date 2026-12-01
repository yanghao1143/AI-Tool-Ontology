import json,re,urllib.parse,pathlib,collections
D=json.load(open('claude_code_ontology.json'))
urlmap=collections.defaultdict(list)
for i in D['instances']:
 for v in i.get('sources') or []:
  if isinstance(v,str): urlmap[v.split('#')[0].replace('.md','')].append(i['id'])
pages=[]
for line in pathlib.Path('candidates/raw/phase45_round256/llms.txt').read_text().splitlines():
 m=re.search(r'\[(.*?)\]\((https://[^)]+)\)',line)
 if m:
  u=urllib.parse.unquote(m.group(2)).split('#')[0].replace('.md','')
  if '/docs/en/' in u: pages.append((m.group(1),u))
for t,u in pages:
 ids=urlmap.get(u,[])
 if len(ids)<=1:
  print(len(ids),u,'|',t,'|',','.join(ids[:2]))
