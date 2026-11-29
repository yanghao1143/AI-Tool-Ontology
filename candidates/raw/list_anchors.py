import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
for i in o['instances']:
 t=(i['id']+' '+i['label']).lower()
 if i['id'].startswith(('plugin_','perm_','setting_','doc_perm','doc_cloud_session','glossary_cloud')):
  if any(x in t for x in ['plugin','permission','cloud','session']):
   print(i['id'],'|',i['class'],'|',i['label'][:85])
