#!/usr/bin/env python3
"""Phase 35 round104: add verified-fresh changelog entries (session notice,
hook memory runaway, MCP SSE reconnect, Remote Control wait state, permission
counting, Code Mode stopped-command wait, stop-hook last reply, Monitor memory,
Code Mode runaway loop limit, status-line script no-end memory freeze).
Dedup by instance ID, label and relation triple against disk latest JSON.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ONT = os.path.join(ROOT, 'claude_code_ontology.json')
o = json.load(open(ONT, encoding='utf-8'))
inst = {i['id']: i for i in o['instances']}
rels = {(r['source_id'], r['relation'], r['target_id']) for r in o['relations']}

CHANGELOG = 'https://code.claude.com/docs/en/changelog'

# id, class, label, summary, anchor, relation
entries = [
    ('entry_2_1_332_resumed_session_messages_not_loaded_notice', 'Session',
     '恢复会话早期消息未加载提示（VS Code / Desktop Code 标签页）',
     '官方 changelog 2.1.332：恢复会话时早期消息未被加载，Code 标签页给出提示（终端已有同类提示）。边界：只提示加载缺口，不补读或重建历史消息。',
     'session_compact', 'integrates_with'),
    ('entry_2_1_332_hook_output_no_end_memory_runaway', 'Capability',
     'Hook 无结束输出导致冻结与内存失控修复',
     '官方 changelog 2.1.332：Hook 持续打印输出而没有结束标记时，原先造成冻结与内存失控；该版本修复该失控路径。边界：约束 Hook 输出堆积与内存增长，不改变 Hook 事件触发条件或退出码语义。',
     'otel_hook_exec_size', 'integrates_with'),
    ('entry_2_1_332_mcp_sse_reconnect_after_stream_cut', 'Capability',
     'SSE MCP 事件流切断后挂起/拒绝工具调用修复',
     '官方 changelog 2.1.332：SSE MCP 服务器事件流被切断并在新端点返回（或未返回）后，原先挂起或拒绝全部工具调用，需手动重连；该版本修复。边界：只覆盖 SSE 重连后的工具可用性，不改变 MCP 协议语义或服务器鉴权。',
     'cap_mcp_tools', 'integrates_with'),
    ('entry_2_1_332_remote_control_waiting_dialog_mcp_question', 'Product',
     'Remote Control 等待对话框/MCP 提问时误报运行中修复',
     '官方 changelog 2.1.332：Remote Control 会话在等待对话框或 MCP 服务器提问时，原先在桌面应用、VS Code 或 Agent SDK 中显示为运行中；该版本修正状态判定。边界：只修正运行/等待状态展示，不改变遥控会话的权限或上下文隔离。',
     'chan_remote_control', 'integrates_with'),
    ('entry_2_1_332_declined_permission_tool_call_counted_done', 'Session',
     '拒绝权限后未运行工具调用被计入完成修复',
     '官方 changelog 2.1.332：会话重启后拒绝权限提示，未实际运行的工具调用原先被计入聊天摘要的完成项；该版本修复。边界：只修正摘要计数，不改变权限审批结果或工具执行边界。',
     'tool_task', 'integrates_with'),
    ('entry_2_1_332_codemode_background_slow_command_wait', 'Capability',
     'Code Mode 等待已停止慢命令及后台通知修复',
     '官方 changelog 2.1.332：Code Mode 原先会在命令已经停止后仍等待数分钟；同时修复慢命令转后台、后台命令时限与脚本空输出的告知。边界：只覆盖命令停止后的等待与通知，不改变脚本执行隔离或权限模式。',
     'fix_code_mode_background_command_empty_output_notice', 'integrates_with'),
    ('entry_2_1_331_subagent_stop_hook_wait_last_reply', 'HookEvent',
     'Stop / SubagentStop 钩子等待最后一条回复',
     '官方 changelog 2.1.331：读取转录的 Stop 钩子在 Claude Desktop 原先缺失最后一条回复；SubagentStop 钩子现在同样等待该回复。边界：只调整钩子输入等待时机，不改变钩子拒绝或继续的退出码行为。',
     'otel_hook_exec_size', 'integrates_with'),
    ('entry_2_1_330_monitor_keeps_earlier_conversation_memory', 'Session',
     'Monitor 运行期间保留早期会话内存修复',
     '官方 changelog 2.1.330：Monitor 在结束前原先一直保留早期对话占用内存；该版本修复该内存滞留路径。边界：只约束 Monitor 会话内存释放，不改变监控触发条件或事件上报。',
     'tool_task', 'integrates_with'),
    ('entry_2_1_329_codemode_runaway_loop_memory_limit_stop', 'Capability',
     'Code Mode 失控循环占满内存，现按上限停止',
     '官方 changelog 2.1.329：Code Mode 中占满机器内存的失控循环原先继续运行；该版本使其在达到上限时停止。边界：上限只约束循环导致的内存失控，不改变回合数、预算上限或工具权限判定。',
     'cap_code_mode', 'integrates_with'),
    ('entry_2_1_329_status_line_script_no_end_memory_freeze', 'Capability',
     '状态栏脚本无结束输出冻结提示并占用 GB 内存修复',
     '官方 changelog 2.1.329：状态栏脚本持续打印而无结束标记时，原先冻结提示行并占用 GB 级内存；该版本修复。边界：约束状态栏脚本输出堆积，不改变脚本配置位置或 Hook/状态栏数据格式。',
     'otel_hook_exec_size', 'integrates_with'),
]

added_i, added_r = 0, 0
for cid, cls, label, summary, anchor, rel in entries:
    if cid in inst:
        continue
    if anchor not in inst:
        print('MISSING ANCHOR', anchor); sys.exit(1)
    if (cid, rel, anchor) in rels:
        continue
    inst[cid] = {
        'id': cid, 'class': cls, 'label': label,
        'license_status': 'configuration-documentation',
        'permissions': '官方公开 changelog 条目；概念边界与触发条件以官方文档为准，不收录内部实现细节。',
        'summary': summary,
        'sources': [CHANGELOG],
        'attributes': {'source_track': 'official-changelog'},
    }
    o['relations'].append({
        'source_id': cid, 'source_label': label,
        'relation': rel,
        'relation_label': {'integrates_with': '集成于', 'constrained_by': '受边界约束',
                           'connects_via': '经由连接'}[rel],
        'target_id': anchor, 'target_label': inst[anchor]['label'],
        'channel_or_note': '',
    })
    rels.add((cid, rel, anchor)); added_i += 1; added_r += 1

json.dump(o, open(ONT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
o2 = json.load(open(ONT, encoding='utf-8'))
print('added instances', added_i, 'relations', added_r,
      'total', len(o2['instances']), len(o2['relations']),
      'boundaries', len(o2.get('boundaries', [])))
