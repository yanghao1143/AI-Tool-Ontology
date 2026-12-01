import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
print('TOP KEYS',list(o.keys()))
for i in o['instances']:
    if i['id'] in ('env_disable_session_scoped_cron','setting_prompt_suggestion_enabled','doc_screen_reader_mode_flat_text_output'):
        print('\nINSTANCE',json.dumps(i,ensure_ascii=False,indent=2)[:1500])
for r in o['relations'][:3]: print('REL',r)
# find relations touching sample ids
for i in o['instances']:
    if i['id'].startswith('env_'):
        print('\nENV SAMPLE',i['id']); print(json.dumps(i,ensure_ascii=False,indent=2)[:1200]); break
