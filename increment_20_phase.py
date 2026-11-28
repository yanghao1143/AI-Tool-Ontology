#!/usr/bin/env python3
"""20-minute phase: add official changelog concepts not already modeled."""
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
        'id': 'feat_permission_prompt_stack_count',
        'class': 'Capability',
        'label': '堆叠权限请求的 “2 of 5” 数量提示',
        'license_status': 'official-public-docs-derived',
        'summary': '当多个权限请求排队叠加时，权限提示显示 “2 of 5” 这类计数，帮助用户识别当前请求在整批待审批请求中的位置。',
        'sources': [changelog],
        'attributes': {'area': 'permission-prompt', 'ui_element': 'stacked-request-count'},
    },
    {
        'id': 'feat_list_mouse_support',
        'class': 'Capability',
        'label': '全屏列表 “N more” 行鼠标跳转与悬停按压状态',
        'license_status': 'official-public-docs-derived',
        'summary': '全屏模式下列表的 “N more” 行支持鼠标点击跳转到列表对应末端，并提供 hover 与 pressed 状态反馈。',
        'sources': [changelog],
        'attributes': {'area': 'terminal-list-ui', 'input': 'mouse'},
    },
    {
        'id': 'fix_cloud_credentials_expiry_refresh',
        'class': 'Capability',
        'label': 'GCP/AWS 刷新凭证过期时避免重复打开登录浏览器',
        'license_status': 'official-public-docs-derived',
        'summary': 'gcpAuthRefresh 或 awsAuthRefresh 凭证过期时，多个 Claude Code 进程与 IDE 扩展原先可能各自打开登录浏览器；修复后避免重复唤起登录窗口。',
        'sources': [changelog],
        'attributes': {'area': 'cloud-auth-refresh', 'credentials': ['gcpAuthRefresh', 'awsAuthRefresh']},
    },
    {
        'id': 'fix_explore_subagent_model_inheritance',
        'class': 'Capability',
        'label': 'Explore 子代理继承未知代理模型 ID',
        'license_status': 'official-public-docs-derived',
        'summary': '当会话运行代理无法识别的模型 ID（例如代理后的自定义模型）时，Explore 子代理原先切换到 Claude API 的 Opus；修复后继承当前会话模型。',
        'sources': [changelog],
        'attributes': {'area': 'subagent-model', 'component': 'Explore subagent'},
    },
    {
        'id': 'fix_loop_visible_status_updates',
        'class': 'Capability',
        'label': '自节奏 /loop 状态更新与停止结果可见输出',
        'license_status': 'official-public-docs-derived',
        'summary': '自节奏模式下 /loop 的状态更新原先只写在推理中，界面不可见；修复后每次更新以及循环停止时的结果都作为可见文本输出。',
        'sources': [changelog],
        'attributes': {'area': 'loop-status', 'mode': 'self-paced'},
    },
    {
        'id': 'setting_mcp_connection_timeout_env',
        'class': 'Capability',
        'label': 'MCP 连接阻塞模式与连接超时环境变量',
        'license_status': 'official-public-docs-derived',
        'summary': 'MCP_CONNECTION_NONBLOCKING=0 控制非阻塞连接行为；MCP_CONNECT_TIMEOUT_MS 控制 MCP 服务器连接等待超时，替代旧的固定 1 秒放弃行为。',
        'sources': [changelog],
        'attributes': {'area': 'mcp-connection', 'env_vars': ['MCP_CONNECTION_NONBLOCKING', 'MCP_CONNECT_TIMEOUT_MS']},
    },
]

links = [
    ('feat_permission_prompt_stack_count', 'integrates_with', 'sdk_cap_permissions', '计数提示伴随叠加权限审批流程'),
    ('feat_permission_prompt_stack_count', 'constrained_by', 'boundary_permission_sandbox', '提示计数不改变权限规则与沙箱边界'),
    ('feat_list_mouse_support', 'exposes', 'surface_terminal_cli', '鼠标交互作用于终端全屏列表界面'),
    ('fix_cloud_credentials_expiry_refresh', 'integrates_with', 'cli_cmd_auth_login', '刷新凭证过期处理衔接登录认证流程'),
    ('fix_explore_subagent_model_inheritance', 'delegates_to', 'sa_explore', '模型继承规则作用于 Explore 只读探索子代理'),
    ('fix_loop_visible_status_updates', 'integrates_with', 'sched_loop', '可见状态输出作用于会话内 /loop 轮询机制'),
    ('setting_mcp_connection_timeout_env', 'connects_via', 'mcp_protocol', '超时与阻塞模式约束 MCP 服务器连接阶段'),
    ('setting_mcp_connection_timeout_env', 'integrates_with', 'mcp_connection_status', '连接等待行为影响 MCP 服务器连接状态判定'),
]

relation_labels = {r['id']: r['label'] for r in d['ontology']['relation_types']}
relation_labels.update({
    'instance_of': 'instance of',
    'delegates_to': '委派',
    'connects_via': '经由协议连通',
    'exposes': '暴露能力',
    'integrates_with': '集成关联',
    'constrained_by': '受边界约束',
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
