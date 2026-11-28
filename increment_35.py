#!/usr/bin/env python3
import json, os, tempfile
from pathlib import Path

p = Path('claude_code_ontology.json')
d = json.loads(p.read_text(encoding='utf-8'))
inst = d['instances']
rel = d['relations']
ids = {i['id'] for i in inst}
triples = {(r['source_id'], r['relation'], r['target_id']) for r in rel}
src = 'https://code.claude.com/docs/en/changelog'
class_labels = {c['id']: c['label'] for c in d['ontology']['classes']}
rel_labels = {r['id']: r['label'] for r in d['ontology']['relation_types']}

new = [
    {'id': 'fix_noninteractive_partial_response_retry', 'class': 'Session', 'label': '非交互会话与子代理部分响应续跑重试', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复：响应中途 API 超时时，非交互会话与子代理从部分响应继续；仅思考内容的响应会重试。边界：不改变工具结果语义，只处理流响应中断。', 'sources': [src], 'attributes': {'version': '2.1.288', 'area': 'session-recovery'}},
    {'id': 'fix_resume_pre286_thinking_dropped', 'class': 'Session', 'label': '恢复 2.1.286 及更早会话时早期思考内容丢失修复', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复：恢复在 2.1.286 或更早版本开始的对话时，模型早期 thinking 不再被丢弃。', 'sources': [src], 'attributes': {'version': '2.1.288', 'area': 'session-resume'}},
    {'id': 'feat_structured_outputs_disable_env', 'class': 'Capability', 'label': 'CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS 结构化输出关闭开关', 'license_status': 'changelog-derived', 'summary': '网关拒绝结构化输出时，可用环境变量关闭会话标题与提示钩子等结构化输出；用于兼容 Bedrock/Mantle 或自定义网关，不关闭模型推理本身。', 'sources': [src], 'attributes': {'version': '2.1.288', 'env': 'CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS'}},
    {'id': 'fix_lsp_dynamic_capability_timeout', 'class': 'Tool', 'label': 'LSP 动态能力注册或无响应服务 60 秒超时', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复：语言服务器使用动态能力注册或停止响应时，LSP 工具调用不再无限挂起；按服务器 requestTimeout 在 60 秒后超时。', 'sources': [src], 'attributes': {'version': '2.1.288', 'timeout_seconds': 60}},
    {'id': 'fix_inter_session_message_undelivered_notice', 'class': 'Tool', 'label': '跨会话消息被持有时未送达提示与 SDK 中途可见', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复：目标会话仍持有消息时，发送方不再误报已送达；提示说明未送达并命名目标会话；SDK 会话可在轮次中途获知该状态。', 'sources': [src], 'attributes': {'version': '2.1.288', 'area': 'session-messaging'}},
    {'id': 'fix_plugin_defined_agent_custom_config', 'class': 'Capability', 'label': '插件定义代理按名称派生时保留自定义 prompt、工具与限制配置', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复 Agent Teams：按名称派生的插件定义代理使用自身 prompt、tools、disallowedTools 与 effort，而不是默认配置。', 'sources': [src], 'attributes': {'version': '2.1.288', 'area': 'agent-teams'}},
    {'id': 'fix_npm_updater_native_binary_placeholder_stub', 'class': 'RepositoryArtifact', 'label': 'npm 自动更新器原生二进制下载失败占位桩误报成功修复', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复：平台原生二进制下载失败、仅安装占位 claude stub 时，npm 自动更新器不再报告成功；区分包装脚本与可执行二进制。', 'sources': [src], 'attributes': {'version': '2.1.288', 'area': 'packaging-update'}},
    {'id': 'fix_path_scoped_rules_load_on_edit', 'class': 'MemoryFile', 'label': 'Write/Edit 触发路径作用域规则与嵌套 CLAUDE.md 加载', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复：Write 或 Edit 在路径作用域内创建或修改文件时，.claude/rules 与嵌套 CLAUDE.md 文件随之加载；此前仅 Read 触发。', 'sources': [src], 'attributes': {'version': '2.1.288', 'area': 'instruction-loading'}},
    {'id': 'fix_dangerous_rm_shell_wrapper_permission_bypass', 'class': 'PermissionMode', 'label': 'bash -c / sh -c 包装脚本内危险 rm 权限检查绕过修复', 'license_status': 'changelog-derived', 'summary': '2.1.288 修复：bypassPermissions 模式或 shell allow 规则下，bash -c/sh -c 脚本内的危险 rm（如根目录或家目录）不再绕过审批；包装层不免除命令风险检查。', 'sources': [src], 'attributes': {'version': '2.1.288', 'area': 'permission-sandbox'}},
]

links = [
    ('fix_noninteractive_partial_response_retry', 'integrates_with', 'session_resume_state', '部分响应续跑纳入会话恢复状态处理'),
    ('fix_resume_pre286_thinking_dropped', 'integrates_with', 'session_resume', '恢复旧版本会话时保留早期 thinking'),
    ('feat_structured_outputs_disable_env', 'integrates_with', 'settings_env_var_pair', '环境变量与设置键配对覆盖规则适用'),
    ('fix_lsp_dynamic_capability_timeout', 'integrates_with', 'tool_lsp', '超时规则作用于 LSP 语言服务器工具'),
    ('fix_inter_session_message_undelivered_notice', 'integrates_with', 'tool_send_message', '未送达状态由跨代理/会话消息工具反馈'),
    ('fix_plugin_defined_agent_custom_config', 'delegates_to', 'tool_agent', '插件定义代理经 Agent 工具按名称派生'),
    ('fix_npm_updater_native_binary_placeholder_stub', 'integrates_with', 'npm_claude_code', '更新器成功状态需对应原生 npm 包可执行二进制'),
    ('fix_path_scoped_rules_load_on_edit', 'integrates_with', 'hook_instructions_loaded', '规则与嵌套指令文件加载进入 InstructionsLoaded 事件链路'),
    ('fix_dangerous_rm_shell_wrapper_permission_bypass', 'constrained_by', 'boundary_permission_sandbox', '包装脚本内危险命令仍受权限与沙箱边界约束'),
]

added_inst = 0
added_rel = 0
by_id = {i['id']: i for i in inst}
for item in new:
    if item['id'] in ids:
        continue
    inst.append(item)
    ids.add(item['id'])
    by_id[item['id']] = item
    added_inst += 1
    triple = ('class:' + item['class'], 'instance_of', item['id'])
    if triple not in triples:
        rel.append({'source_id': 'class:' + item['class'], 'relation': 'instance_of', 'relation_label': 'instance of', 'target_id': item['id'], 'target_label': item['label'], 'source_label': class_labels.get(item['class'], item['class']), 'channel_or_note': '类到实例的层级归类关系，供按类查询其全部实例'})
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    if sid not in by_id or tid not in by_id:
        continue
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si = by_id[sid]
    ti = by_id[tid]
    rel.append({'source_id': sid, 'relation': prop, 'relation_label': rel_labels[prop], 'target_id': tid, 'target_label': ti['label'], 'source_label': si['label'], 'channel_or_note': note})
    triples.add(triple)
    added_rel += 1

fd, tmp = tempfile.mkstemp(dir='.', suffix='.json')
with os.fdopen(fd, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
os.replace(tmp, p)
print('added instances', added_inst, 'added relations', added_rel, 'total', len(inst), len(rel), len(d['boundaries']))
