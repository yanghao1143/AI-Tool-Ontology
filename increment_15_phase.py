#!/usr/bin/env python3
"""15-minute phase: add official changelog concepts not already modeled."""
import json
from pathlib import Path

p = Path('claude_code_ontology.json')
d = json.loads(p.read_text(encoding='utf-8'))
inst = d['instances']
rel = d['relations']
by_id = {i['id']: i for i in inst}
ids = set(by_id)
triples = {(r['source_id'], r['relation'], r['target_id']) for r in rel}

changelog = 'https://code.claude.com/docs/en/changelog'

new = [
    {
        'id': 'fix_mcp_serve_agent_registry',
        'class': 'AgentSDK',
        'label': '`claude mcp serve` Agent 工具子代理注册表修复',
        'license_status': 'official-public-docs-derived',
        'summary': '在 `claude mcp serve` 模式下，Agent 工具原先报告没有可用代理，并拒绝所有 subagent_type；修复后托管服务面可识别已注册的子代理类型。',
        'sources': [changelog],
        'attributes': {'area': 'mcp-serve-agent-tool', 'changed_component': 'Agent tool / subagent registry'},
    },
    {
        'id': 'feat_agents_view_n_filter_match',
        'class': 'Capability',
        'label': 'Agents 视图 `n:<text>` 筛选与回车最佳匹配会话',
        'license_status': 'official-public-docs-derived',
        'summary': 'Agents 视图的 `n:<text>` 筛选匹配会话名称与任务；折叠分区内也显示匹配项，按 Enter 打开最佳匹配的后台会话。',
        'sources': [changelog],
        'attributes': {'area': 'agents-view-filter', 'filter_syntax': 'n:<text>'},
    },
    {
        'id': 'fix_screen_reader_permissions_announcements',
        'class': 'Capability',
        'label': '屏幕阅读器权限规则选择与播报保留',
        'license_status': 'official-public-docs-derived',
        'summary': '屏幕阅读器模式下，在 `/permissions` 输入规则编号会选中对应规则，而不是打开搜索框；短播报保留到下次按键或上方内容变化，已回答的问题对话框会播报 answered。',
        'sources': [changelog],
        'attributes': {'area': 'accessibility', 'surface': 'terminal permissions dialog'},
    },
    {
        'id': 'fix_bare_session_login_credential_hint',
        'class': 'Capability',
        'label': '`--bare` 会话 `/login` 凭证适用范围提示修复',
        'license_status': 'official-public-docs-derived',
        'summary': '全新 `--bare` 会话中的 `/login` 原先可能执行会话从不读取的登录流程，并覆盖已保存登录；修复后明确提示哪些凭证可用于当前会话。',
        'sources': [changelog],
        'attributes': {'area': 'bare-session-auth', 'command': '/login'},
    },
]

links = [
    ('fix_mcp_serve_agent_registry', 'connects_via', 'mcp_protocol', 'MCP serve 通道暴露 Agent 工具与子代理注册表'),
    ('fix_mcp_serve_agent_registry', 'delegates_to', 'sdk_cap_subagents', 'Agent 工具向子代理派生能力提交专项任务'),
    ('feat_agents_view_n_filter_match', 'integrates_with', 'cli_cmd_agents_view', '筛选规则作用于后台代理视图的会话名称与任务'),
    ('feat_agents_view_n_filter_match', 'exposes', 'surface_terminal_cli', '终端 CLI 视图提供筛选与会话跳转交互'),
    ('fix_screen_reader_permissions_announcements', 'integrates_with', 'sdk_cap_permissions', '无障碍播报伴随权限规则选择流程'),
    ('fix_screen_reader_permissions_announcements', 'constrained_by', 'boundary_permission_sandbox', '权限规则选择不改变工作区与工具调用的沙箱边界'),
    ('fix_bare_session_login_credential_hint', 'integrates_with', 'cli_cmd_auth_login', '凭证提示作用于 `/login` 登录命令流程'),
    ('fix_bare_session_login_credential_hint', 'exposes', 'surface_terminal_cli', '非交互 bare 终端会话展示适用凭证提示'),
]

relation_labels = {r['id']: r['label'] for r in d['ontology']['relation_types']}
relation_labels.update({
    'instance_of': 'instance of',
    'delegates_to': '委派',
    'connects_via': '经由协议连通',
    'exposes': '暴露能力',
})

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
        'relation_label': relation_labels.get(prop, prop),
        'target_id': tid,
        'target_label': ti['label'],
        'source_label': si['label'],
        'channel_or_note': note,
    })
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
print('added instances', added_inst, 'added relations', added_rel,
      'total', len(inst), len(rel), len(d['boundaries']))
