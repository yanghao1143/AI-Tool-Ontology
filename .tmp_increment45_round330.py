#!/usr/bin/env python3
import json, sys
from pathlib import Path
BASE=Path('.')
p=BASE/'claude_code_ontology.json'
o=json.loads(p.read_text(encoding='utf-8'))

NEW_ID='entry_2_1_333_mod_session_messages_running_rows_since_compaction'
NEW_LABEL='Mods API `$.session.messages()`：读取运行中会话自上次压缩以来各行（每行带 handle）'
ANCHOR='doc_mod_api_session_messages_by_id'

inst_ids={i['id'] for i in o['instances']}
inst_labels={(i.get('label') or '').strip() for i in o['instances']}
rel_keys={(r['source_id'],r['relation'],r['target_id']) for r in o['relations']}

if NEW_ID in inst_ids:
    print('DUP instance id; abort'); sys.exit(0)
if NEW_LABEL in inst_labels:
    print('DUP label; abort'); sys.exit(0)

new_instance={
 "id": NEW_ID,
 "class": "Capability",
 "label": NEW_LABEL,
 "license_status": "official-public-changelog-entry",
 "summary": "2.1.333 changelog：Mod 在终端会话读取当前运行会话自上次压缩以来的各行，每行附带 handle；与按 id 读取其他已保存会话的 `$.session.messages({ id })` 同属 messages API。访问范围与权限以官方文档为准；不收录内部句柄或会话状态实现。",
 "sources": [
  "https://code.claude.com/docs/en/changelog",
  "https://code.claude.com/docs/en/plugins/mods/api"
 ],
 "attributes": {
  "origin": "changelog-2.1.333",
  "concept": "mods-api-namespace",
  "namespace": "$.session.messages",
  "scope": "running-session-rows-since-compaction"
 }
}

anchor_label=next(i['label'] for i in o['instances'] if i['id']==ANCHOR)
rels=[]
r1=("class:Capability", "instance_of", NEW_ID)
r2=(NEW_ID, "integrates_with", ANCHOR)
for k in (r1,r2):
    if k in rel_keys:
        print('DUP relation',k); continue
    rel_keys.add(k)
rels.append({
 "source_id": r1[0], "source_label": "class:Capability",
 "relation": "instance_of", "relation_label": "属于类",
 "target_id": r1[2], "target_label": NEW_LABEL, "channel_or_note": ""
})
rels.append({
 "source_id": r2[0], "source_label": NEW_LABEL,
 "relation": "integrates_with", "relation_label": "挂接既有锚点",
 "target_id": r2[2], "target_label": anchor_label,
 "channel_or_note": "同属 $.session.messages API 命名空间"
})

o['instances'].append(new_instance)
o['relations'].extend(rels)

p.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding='utf-8')
print('added instance', NEW_ID)
print('added relations', len(rels))
print('instances', len(o['instances']), 'relations', len(o['relations']), 'boundaries', len(o['boundaries']))
