import json
o=json.load(open('claude_code_ontology.json',encoding='utf-8'))
want=['settings_precedence','settings_managed','settings_user','settings_project_shared','surface_terminal','surface_desktop','surface_vscode','surface_jetbrains','sched_cloud','doc_platform_away_modes_overview','tool_cron_remote']
by={i['id']:i for i in o['instances']}
for w in want:
    print(w, '=>', bool(w in by), by[w]['label'][:90] if w in by else '')
print('\nIDE/surface candidates')
for i in o['instances']:
    if i['class'] in ('Surface','Channel') and any(k in i['label'].lower() for k in ['ide','terminal','vscode','jetbrains','desktop','session']):
        print(i['id'],'|',i['label'][:80])
