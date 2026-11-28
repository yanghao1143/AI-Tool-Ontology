#!/usr/bin/env python3
"""30-minute phase: add traceable changelog concepts not already modeled."""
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
        'id': 'fix_hook_matcher_input_serialization_block',
        'class': 'Capability',
        'label': 'PreToolUse / PermissionRequest 钩子匹配失败或工具输入无法序列化时阻断调用',
        'license_status': 'changelog-derived',
        'summary': '当钩子匹配失败，或工具输入不能序列化为 JSON 时，PreToolUse 与 PermissionRequest 钩子原先会被跳过；修复后该工具调用被阻断，避免绕过钩子决策。',
        'sources': [changelog],
        'attributes': {'area': 'hook-decision', 'events': ['PreToolUse', 'PermissionRequest'], 'guard': 'block-on-match-or-serialization-failure'},
    },
    {
        'id': 'fix_fresh_session_model_switch_builtin_limit_window',
        'class': 'Capability',
        'label': '新环境或模型切换后首个请求使用服务端输出上限与自动压缩窗口',
        'license_status': 'changelog-derived',
        'summary': '全新环境或模型切换后的首个请求原先使用客户端内置输出上限与自动压缩窗口，而不是服务端配置；修复后采用服务端配置，该请求最多可能等待 1.5 秒。',
        'sources': [changelog],
        'attributes': {'area': 'session-limit', 'trigger': ['fresh-environment', 'model-switch'], 'wait_upper_bound_seconds': 1.5},
    },
    {
        'id': 'fix_screen_reader_short_announcement_persistence',
        'class': 'Capability',
        'label': '屏幕阅读器短播报保留到下次按键或上方界面变化',
        'license_status': 'changelog-derived',
        'summary': '删除单词等短屏幕阅读器播报原先可能立即消失；改进后播报保留到下一次按键，或屏幕上方其他内容发生变化为止。',
        'sources': [changelog],
        'attributes': {'area': 'screen-reader-ui', 'announcement_lifetime': 'until-next-key-or-above-change'},
    },
    {
        'id': 'fix_screen_reader_answered_dialog_label',
        'class': 'Capability',
        'label': '屏幕阅读器问题对话框答复后播报 answered 标记',
        'license_status': 'changelog-derived',
        'summary': '问题对话框中的问题被答复后，屏幕阅读器现在会在输入框旁播报 answered，标识该问答已经完成。',
        'sources': [changelog],
        'attributes': {'area': 'screen-reader-ui', 'dialog_state': 'answered'},
    },
    {
        'id': 'fix_fullscreen_transcript_cursor_search_follow',
        'class': 'Capability',
        'label': '全屏转录查看器搜索与 /theme 自定义颜色搜索中光标跟随已输入文本',
        'license_status': 'changelog-derived',
        'summary': '全屏转录查看器的搜索框，以及 /theme 的自定义颜色搜索框，原先终端光标可能不跟随输入文本；修复后光标随已输入内容移动。',
        'sources': [changelog],
        'attributes': {'area': 'terminal-ui', 'components': ['fullscreen-transcript-search', 'theme-custom-color-search']},
    },
    {
        'id': 'fix_cloud_admin_session_switch_security_setting_lock',
        'class': 'Capability',
        'label': '云会话管理开关不再被无关安全设置加载或失败状态锁定关闭',
        'license_status': 'changelog-derived',
        'summary': 'Claude Code 管理设置中的 Cloud sessions 开关，原先可能在无关安全设置加载中或加载失败时保持锁定关闭；修复后不再受该无关状态影响。',
        'sources': [changelog],
        'attributes': {'area': 'admin-cloud-sessions', 'setting_scope': 'managed-settings'},
    },
]

links = [
    ('fix_hook_matcher_input_serialization_block', 'integrates_with', 'hook_pre_tool_use', '阻断规则作用于 PreToolUse 工具调用前事件'),
    ('fix_hook_matcher_input_serialization_block', 'integrates_with', 'hook_event_permission_request', '阻断规则作用于 PermissionRequest 权限请求事件'),
    ('fix_hook_matcher_input_serialization_block', 'integrates_with', 'sdk_cap_hooks', '钩子决策语义由 SDK 与 CLI 共享的生命周期钩子机制承载'),
    ('fix_hook_matcher_input_serialization_block', 'constrained_by', 'boundary_permission_sandbox', '阻断不改变权限沙箱规则，只防止钩子在异常输入下被静默跳过'),
    ('fix_fresh_session_model_switch_builtin_limit_window', 'integrates_with', 'session_compact', '自动压缩窗口与输出上限共同约束首个请求的上下文边界'),
    ('fix_fresh_session_model_switch_builtin_limit_window', 'integrates_with', 'hook_post_model_switch', '模型切换触发场景衔接切换后的模型会话配置'),
    ('fix_fresh_session_model_switch_builtin_limit_window', 'integrates_with', 'model_service_claude', '服务端模型配置决定输出上限与自动压缩窗口'),
    ('fix_screen_reader_short_announcement_persistence', 'integrates_with', 'fix_screen_reader_permissions_announcements', '同属屏幕阅读器界面播报可见性修复'),
    ('fix_screen_reader_short_announcement_persistence', 'exposes', 'surface_terminal_cli', '播报行为作用于终端 CLI 界面'),
    ('fix_screen_reader_answered_dialog_label', 'integrates_with', 'fix_screen_reader_permissions_announcements', '同属屏幕阅读器对话框状态播报改进'),
    ('fix_screen_reader_answered_dialog_label', 'exposes', 'surface_terminal_cli', '对话框状态标记作用于终端 CLI 界面'),
    ('fix_fullscreen_transcript_cursor_search_follow', 'exposes', 'surface_terminal_cli', '光标跟随作用于终端全屏搜索界面'),
    ('fix_cloud_admin_session_switch_security_setting_lock', 'integrates_with', 'settings_managed', '锁定状态来源为托管管理设置加载流程'),
    ('fix_cloud_admin_session_switch_security_setting_lock', 'integrates_with', 'settings_cloud_session_scope', '修复对象是云会话功能的管理设置开关'),
]

relation_labels = {r['id']: r['label'] for r in d['ontology']['relation_types']}
relation_labels.update({'instance_of': 'instance of'})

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
