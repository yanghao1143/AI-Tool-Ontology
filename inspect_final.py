import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
ids=['setting_include_git_instructions','setting_feedback_survey_rate','setting_away_summary_enabled','doc_routine_schedule_trigger','setting_ide_auto_connect','setting_ide_extension_auto_install']
by={i['id']:i for i in o['instances']}
for k in ids:
    print('\n###',k); print(json.dumps(by[k],ensure_ascii=False,indent=2))
rels={}
for r in o['relations']:
    rels.setdefault(r['source_id'],[]).append(r)
for k in ids:
    print('\nRELS',k)
    for r in rels.get(k,[]): print(' ',r['relation'],r['target_id'],r['channel_or_note'])
