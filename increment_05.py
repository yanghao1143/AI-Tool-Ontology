#!/usr/bin/env python3
"""05-phase incremental ontology update: unrecovered latest changelog entries."""
import json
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
    {
        'id': 'fix_auto_mode_nonbash_permission_rule_mismatch',
        'class': 'PermissionMode',
        'label': '自动模式拒绝非 Bash 工具时权限规则指向修复',
        'license_status': 'changelog-derived',
        'summary': '2.1.288 修复：自动模式拒绝非 Bash 工具时，不再把提示指向 Bash 权限规则；按实际被拒工具定位对应规则。',
        'sources': [src],
        'attributes': {'area': 'auto-mode-permissions'},
    },
    {
        'id': 'fix_auto_mode_bedrock_mantle_classifier_fallback',
        'class': 'Capability',
        'label': 'Bedrock/Mantle 自动模式旧模型请求后本地分类器切换修复',
        'license_status': 'changelog-derived',
        'summary': 'Bedrock/Mantle 上自动模式在旧模型请求（如 WebFetch 摘要或 sonnet 子代理）之后，不再切换到本地分类器并保持整段会话。',
        'sources': [src],
        'attributes': {'area': 'auto-mode-classifier', 'providers': ['Bedrock', 'Mantle']},
    },
    {
        'id': 'fix_cloud_session_refused_model_reply',
        'class': 'Session',
        'label': '云会话服务器拒绝模型后仍用被拒模型回复修复',
        'license_status': 'changelog-derived',
        'summary': '云会话重启并选中新模型后，即使服务器拒绝该模型，也不再用被拒模型回复；应回到可用模型通道。',
        'sources': [src],
        'attributes': {'area': 'cloud-session-model'},
    },
    {
        'id': 'fix_cowork_webfetch_prompt_unanswered_wait',
        'class': 'Session',
        'label': 'Cowork 云会话 WebFetch 权限提示超时后等待输入状态修复',
        'license_status': 'changelog-derived',
        'summary': 'Cowork 云会话中 WebFetch 权限提示五分钟未获答复后，不再一直标记等待输入，避免会话卡在待提示状态。',
        'sources': [src],
        'attributes': {'area': 'cowork-permission-prompt', 'timeout_seconds': 300},
    },
    {
        'id': 'fix_phone_cowork_session_prompt_suggestion',
        'class': 'Surface',
        'label': '手机加入跨设备 Cowork 云会话时提示建议缺失修复',
        'license_status': 'changelog-derived',
        'summary': '手机加入由另一设备启动的 Cowork 云会话时，提示建议不再缺失。',
        'sources': [src],
        'attributes': {'area': 'mobile-cowork-session'},
    },
    {
        'id': 'fix_mod_stale_view_button_action',
        'class': 'Plugin',
        'label': 'Mod 旧视图按钮偶发执行其他按钮动作修复',
        'license_status': 'changelog-derived',
        'summary': 'Mod 按钮在 Claude Code 重启前绘制的视图上偶发执行其他按钮动作；修复旧视图按钮动作绑定。',
        'sources': [src],
        'attributes': {'area': 'mod-ui'},
    },
    {
        'id': 'fix_plugin_pane_unparsable_diff_plain_code',
        'class': 'Plugin',
        'label': '插件面板不可解析 diff 降级为普通代码绘制修复',
        'license_status': 'changelog-derived',
        'summary': '插件面板中一个 Code 元素持有无法解析的 diff 时不再空白；该元素降级为普通代码绘制。',
        'sources': [src],
        'attributes': {'area': 'plugin-ui-diff'},
    },
    {
        'id': 'fix_plugin_lsp_placeholder_values',
        'class': 'Tool',
        'label': '插件 LSP Server 配置占位符未替换修复',
        'license_status': 'changelog-derived',
        'summary': '插件 LSP Server 的 initializationOptions 与 settings 不再收到字面 ${user_config.*} 与 ${CLAUDE_PLUGIN_ROOT}；改为替换后值或清单默认值。',
        'sources': [src],
        'attributes': {'area': 'plugin-lsp-config'},
    },
    {
        'id': 'fix_plugin_toolcall_hook_worktree_subagent',
        'class': 'HookEvent',
        'label': '插件 tool.call Hook 影响 worktree 子代理 Bash 与文件搜索修复',
        'license_status': 'changelog-derived',
        'summary': '插件 tool.call Hook 不再导致 worktree 子代理中 Bash 失败，或文件搜索进入错误目录。',
        'sources': [src],
        'attributes': {'area': 'plugin-hook-worktree'},
    },
    {
        'id': 'fix_git_subdir_plugin_old_git_cache',
        'class': 'RepositoryArtifact',
        'label': '旧 Git 版本 git-subdir 插件安装与缓存不完整修复',
        'license_status': 'changelog-derived',
        'summary': 'Git 早于 2.39（如 Ubuntu 22.04 的 2.34）上 git-subdir 插件安装失败或缓存不完整的问题修复。',
        'sources': [src],
        'attributes': {'area': 'plugin-install', 'minimum_git': '2.39'},
    },
    {
        'id': 'fix_plugin_dir_configure_options_missing',
        'class': 'Plugin',
        'label': '--plugin-dir 插件 /plugin 配置选项入口缺失修复',
        'license_status': 'changelog-derived',
        'summary': '通过 --plugin-dir 加载的插件在 /plugin 中不再缺失 Configure options 配置入口。',
        'sources': [src],
        'attributes': {'area': 'plugin-configuration'},
    },
    {
        'id': 'fix_background_session_plugin_reload_timers',
        'class': 'Session',
        'label': '插件重载禁用时后台会话定时器与读取被结束修复',
        'license_status': 'changelog-derived',
        'summary': '插件重载或禁用时，其后台定时器或读取仍在运行的后台会话不再被结束。',
        'sources': [src],
        'attributes': {'area': 'plugin-lifecycle-background-session'},
    },
    {
        'id': 'fix_sandbox_heredoc_auto_allow_repeat_prompt',
        'class': 'PermissionMode',
        'label': '沙箱自动允许下 heredoc 重复审批提示修复',
        'license_status': 'changelog-derived',
        'summary': '沙箱自动允许下，未加引号分隔符的 heredoc（如 python3 <<EOF）主体仅含纯文本和简单 $VAR 引用时，不再每次运行都要求审批。',
        'sources': [src],
        'attributes': {'area': 'sandbox-bash-heredoc'},
    },
    {
        'id': 'fix_bash_bashpid_arithmetic_permission_prompt',
        'class': 'PermissionMode',
        'label': 'BASHPID 算术赋值 Bash 权限静默放行修复',
        'license_status': 'changelog-derived',
        'summary': 'Bash 权限检查在 BASHPID 赋值且值会被 shell 当作算术求值前提示，不再静默放行。',
        'sources': [src],
        'attributes': {'area': 'bash-permission-assignment'},
    },
    {
        'id': 'fix_otel_blocked_user_span_source_decision',
        'class': 'Capability',
        'label': 'tool.blocked_on_user OTel span 来源与决策 unknown 修复',
        'license_status': 'changelog-derived',
        'summary': '-p、SDK 会话及 PreToolUse Hook 审批的 claude_code.tool.blocked_on_user span 不再把来源或决策记为 unknown。',
        'sources': [src],
        'attributes': {'area': 'opentelemetry-permission-span'},
    },
    {
        'id': 'fix_unanswered_permission_tool_decision_event',
        'class': 'HookEvent',
        'label': '未答复权限请求遗漏 tool_decision 事件修复',
        'license_status': 'changelog-derived',
        'summary': '-p 或中断回合中未获答复的权限请求不再遗漏 tool_decision 事件。',
        'sources': [src],
        'attributes': {'area': 'permission-hook-event'},
    },
    {
        'id': 'fix_mcp_result_double_call_large_unparseable',
        'class': 'Capability',
        'label': '大型或不可解析 MCP 结果导致工具重复调用修复',
        'license_status': 'changelog-derived',
        'summary': '远程 MCP Server 结果超过 16 MB 或无法解析时，工具调用偶发重复执行的问题修复。',
        'sources': [src],
        'attributes': {'area': 'mcp-tool-result', 'result_limit_mb': 16},
    },
    {
        'id': 'fix_desktop_subagent_memory_mcp_tools',
        'class': 'AgentSDK',
        'label': 'Desktop Code 子代理缺失 memory MCP Server 工具修复',
        'license_status': 'changelog-derived',
        'summary': 'Claude Desktop Code 标签页子代理不再拿不到用户配置的名为 memory 的 MCP Server 工具。',
        'sources': [src],
        'attributes': {'area': 'desktop-subagent-mcp', 'mcp_server': 'memory'},
    },
    {
        'id': 'fix_chrome_allowed_site_screenshot_read_prompt',
        'class': 'PermissionMode',
        'label': 'Chrome 已允许站点截图与页面读取重复询问修复',
        'license_status': 'changelog-derived',
        'summary': '自动模式不可用（disableAutoMode 或旧模型）时，已允许站点的 Claude in Chrome 截图和页面读取不再每次询问；输入、导航与 JavaScript 仍需询问。',
        'sources': [src],
        'attributes': {'area': 'chrome-permission-prompt'},
    },
    {
        'id': 'fix_plugin_install_github_https_fallback',
        'class': 'Plugin',
        'label': '无 SSH Key 机器 GitHub 源插件安装 HTTPS 回退修复',
        'license_status': 'changelog-derived',
        'summary': '无 GitHub SSH Key 的 macOS/Linux 机器上，GitHub 源插件安装不再失败；克隆回退 HTTPS 并打印提示。',
        'sources': [src],
        'attributes': {'area': 'plugin-install-github-transport'},
    },
    {
        'id': 'fix_artifact_org_design_system_missing',
        'class': 'Tool',
        'label': 'Artifact 幻灯片与设计遗漏组织设计系统修复',
        'license_status': 'changelog-derived',
        'summary': 'Team/Enterprise 或托管设置机器上，Artifact 工具启动幻灯片或设计时不再遗漏组织设计系统。',
        'sources': [src],
        'attributes': {'area': 'artifact-design-system'},
    },
    {
        'id': 'fix_subagent_many_agent_entries_stall',
        'class': 'Capability',
        'label': '大量 Agent(...) 工具条目导致代理启动卡顿修复',
        'license_status': 'changelog-derived',
        'summary': 'Agent 的 tools 列表包含大量 Agent(...) 条目时，启动代理不再卡顿。',
        'sources': [src],
        'attributes': {'area': 'subagent-tool-list'},
    },
    {
        'id': 'fix_claude3_pdf_entire_conversation_turn_failure',
        'class': 'Session',
        'label': '整份 PDF 进入对话后 Claude 3 会话每回合失败修复',
        'license_status': 'changelog-derived',
        'summary': '整份 PDF 进入对话后，Claude 3 Opus/Sonnet 会话不再每回合失败。',
        'sources': [src],
        'attributes': {'area': 'pdf-context-session', 'models': ['Claude 3 Opus', 'Claude 3 Sonnet']},
    },
    {
        'id': 'fix_marketplace_ssh_https_both_errors',
        'class': 'Plugin',
        'label': '插件市场 SSH 与 HTTPS 失败错误同时展示修复',
        'license_status': 'changelog-derived',
        'summary': 'owner/repo 插件市场 SSH 与 HTTPS 都失败时，不再只显示第二次尝试错误；两种错误都展示，并优先展示传输层错误。',
        'sources': [src],
        'attributes': {'area': 'plugin-marketplace-transport-error'},
    },
    {
        'id': 'fix_slack_thread_other_channel_follow',
        'class': 'Channel',
        'label': '跨频道相关 Slack 线程跟随修复',
        'license_status': 'changelog-derived',
        'summary': 'Claude 会跟随另一频道中仅被读取过的相关 Slack 线程，使依赖该线程的对话收到后续更新。',
        'sources': [src],
        'attributes': {'area': 'slack-thread-cross-channel'},
    },
]

links = [
    ('fix_auto_mode_nonbash_permission_rule_mismatch', 'integrates_with', 'hook_event_permission_denied', '拒绝规则按实际工具归类，不再误指 Bash 规则'),
    ('fix_auto_mode_bedrock_mantle_classifier_fallback', 'integrates_with', 'feat_server_classifier_default', '分类器通道回退行为纳入自动模式分类器分组'),
    ('fix_cloud_session_refused_model_reply', 'integrates_with', 'feat_set_model_mid_session', '模型切换后的拒绝处理与会话模型状态衔接'),
    ('fix_cowork_webfetch_prompt_unanswered_wait', 'integrates_with', 'settings_cowork_policy', 'Cowork 会话权限提示等待状态受桌面会话策略分组约束'),
    ('fix_phone_cowork_session_prompt_suggestion', 'integrates_with', 'surface_desktop', '手机跨设备加入桌面/Cowork 会话的界面提示链路'),
    ('fix_mod_stale_view_button_action', 'integrates_with', 'feat_mod_ui_selection', 'Mod 旧视图动作绑定归入 Mod UI 能力分组'),
    ('fix_plugin_pane_unparsable_diff_plain_code', 'integrates_with', 'tool_bash_edit_diff', '插件面板 diff 展示与文件改动 diff 视图分组'),
    ('fix_plugin_lsp_placeholder_values', 'integrates_with', 'tool_lsp', '插件 LSP 配置占位符替换作用于 LSP 语言服务器工具'),
    ('fix_plugin_toolcall_hook_worktree_subagent', 'integrates_with', 'hook_lifecycle', 'tool.call Hook 在 worktree 子代理中的生命周期影响'),
    ('fix_git_subdir_plugin_old_git_cache', 'integrates_with', 'flag_plugin_dir', '本地目录插件安装缓存问题归入 --plugin-dir 插件加载分组'),
    ('fix_plugin_dir_configure_options_missing', 'integrates_with', 'feat_plugin_configure', '插件配置选项入口与 plugin configure 能力分组'),
    ('fix_background_session_plugin_reload_timers', 'integrates_with', 'feat_plugin_live_reload', '插件重载生命周期与后台会话运行状态衔接'),
    ('fix_sandbox_heredoc_auto_allow_repeat_prompt', 'constrained_by', 'tool_bash', 'heredoc 审批受 Bash 工具沙箱权限规则约束'),
    ('fix_bash_bashpid_arithmetic_permission_prompt', 'constrained_by', 'tool_bash', 'BASHPID 算术赋值受 Bash 权限检查约束'),
    ('fix_otel_blocked_user_span_source_decision', 'integrates_with', 'otel_tool_output_span', '权限阻断 span 纳入工具输出遥测分组'),
    ('fix_unanswered_permission_tool_decision_event', 'integrates_with', 'hook_event_permission_request', '权限请求事件与 tool_decision 事件链路分组'),
    ('fix_mcp_result_double_call_large_unparseable', 'integrates_with', 'cap_mcp_tools', '大型 MCP 结果处理归入 MCP 外部工具能力分组'),
    ('fix_desktop_subagent_memory_mcp_tools', 'integrates_with', 'sdk_external_tools_mcp', '子代理 MCP 工具可见性归入 SDK 外接 MCP 能力分组'),
    ('fix_chrome_allowed_site_screenshot_read_prompt', 'constrained_by', 'setting_chrome_mcp_allow', 'Chrome 站点截图/读取提示受 Chrome 与托管 MCP 权限设置约束'),
    ('fix_plugin_install_github_https_fallback', 'integrates_with', 'plugin_marketplace', 'GitHub 传输回退归入插件市场安装分组'),
    ('fix_artifact_org_design_system_missing', 'integrates_with', 'tool_artifact', '组织设计系统缺失修复归入 Artifact 工具分组'),
    ('fix_subagent_many_agent_entries_stall', 'integrates_with', 'cap_subagents', '大量 Agent 条目启动卡顿归入子代理编排分组'),
    ('fix_claude3_pdf_entire_conversation_turn_failure', 'integrates_with', 'session_resume_state', 'PDF 上下文导致的会话回合失败归入会话状态恢复分组'),
    ('fix_marketplace_ssh_https_both_errors', 'integrates_with', 'plugin_marketplace', '市场传输错误展示归入插件市场分组'),
    ('fix_slack_thread_other_channel_follow', 'integrates_with', 'chan_claude_slack', '跨频道线程跟随归入 Slack 频道/线程会话分组'),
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
        rel.append({
            'source_id': 'class:' + item['class'],
            'relation': 'instance_of',
            'relation_label': 'instance of',
            'target_id': item['id'],
            'target_label': item['label'],
            'source_label': class_labels.get(item['class'], item['class']),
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
    si = by_id[sid]
    ti = by_id[tid]
    rel.append({
        'source_id': sid,
        'relation': prop,
        'relation_label': rel_labels[prop],
        'target_id': tid,
        'target_label': ti['label'],
        'source_label': si['label'],
        'channel_or_note': note,
    })
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
print('added instances', added_inst, 'added relations', added_rel, 'total', len(inst), len(rel), len(d['boundaries']))
