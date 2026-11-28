#!/usr/bin/env python3
"""Add traceable concepts for the 10-minute ontology phase."""
import json
from pathlib import Path

p = Path('claude_code_ontology.json')
d = json.loads(p.read_text(encoding='utf-8'))
inst = d['instances']
rel = d['relations']
by_id = {i['id']: i for i in inst}
ids = set(by_id)
triples = {(r['source_id'], r['relation'], r['target_id']) for r in rel}

changelog_src = 'https://code.claude.com/docs/en/changelog'
plugins_docs = 'https://code.claude.com/docs/en/plugins'

new = [
    {
        'id': 'plugin_mod_hooks_module',
        'class': 'Capability',
        'label': 'Mod：插件钩子模块（JS 函数，可绘制面板并新增命令）',
        'license_status': 'public-docs-derived',
        'summary': 'Mod 是带 JavaScript 钩子模块的插件组件；钩子函数可以绘制插件面板并添加命令，部分 Mod 内置于 Claude Code。',
        'sources': [plugins_docs],
        'attributes': {'area': 'plugin-mod', 'implementation': 'javascript-hooks-module'},
    },
    {
        'id': 'fix_mcp_tool_proto_permission_ceiling',
        'class': 'SecurityBoundary',
        'label': '__proto__ 命名 MCP 工具：组织级每工具权限上限不再被静默丢弃',
        'license_status': 'changelog-derived',
        'summary': '修复名为 __proto__ 的 MCP 工具导致组织托管的每工具权限上限被静默丢弃的问题；该边界作用于 MCP 工具规则与托管权限策略。',
        'sources': [changelog_src],
        'attributes': {'area': 'mcp-permission', 'tool_name': '__proto__', 'scope': 'organization-managed-ceiling'},
    },
]

links = [
    ('plugin_mod_hooks_module', 'integrates_with', 'plugin_bundle', 'Mod 作为插件打包单元内的钩子模块组件加载'),
    ('plugin_mod_hooks_module', 'integrates_with', 'feat_you_should_know', 'You should know 是内置 Mod 形态的监督侧代理示例'),
    ('fix_mcp_tool_proto_permission_ceiling', 'constrained_by', 'boundary_permission_sandbox', '权限上限保持属于组织托管权限与沙箱边界'),
    ('fix_mcp_tool_proto_permission_ceiling', 'integrates_with', 'perm_mcp_rule_pattern', '修复对象是 MCP 工具命名规则对应的权限规则边界'),
    ('fix_mcp_tool_proto_permission_ceiling', 'connects_via', 'mcp_protocol', '__proto__ 工具经由 MCP 协议暴露给会话'),
]

added_inst = 0
added_rel = 0
for item in new:
    if item['id'] in ids:
        continue
    inst.append(item)
    ids.add(item['id'])
    by_id[item['id']] = item
    added_inst += 1
    triple = ('class:' + item['class'], 'instance_of', item['id'])
    if triple not in triples:
        rel.append({
            'source_id': 'class:' + item['class'],
            'relation': 'instance_of',
            'relation_label': 'instance of',
            'target_id': item['id'],
            'target_label': item['label'],
            'source_label': item['class'],
            'channel_or_note': '类到实例的层级归类关系，供按类查询其全部实例',
        })
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    if sid not in by_id or tid not in by_id:
        continue
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si, ti = by_id[sid], by_id[tid]
    rel.append({
        'source_id': sid,
        'relation': prop,
        'relation_label': next((r['label'] for r in d['ontology']['relation_types'] if r['id'] == prop), prop),
        'target_id': tid,
        'target_label': ti['label'],
        'source_label': si['label'],
        'channel_or_note': note,
    })
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
print('added instances', added_inst, 'added relations', added_rel, 'total', len(inst), len(rel), len(d['boundaries']))
