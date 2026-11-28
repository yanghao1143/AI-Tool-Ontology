#!/usr/bin/env python3
"""Add traceable changelog concepts not already present in the ontology."""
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

new = [
    {
        'id': 'feat_agents_view_queued_reply_deferred_slash',
        'class': 'Capability',
        'label': 'claude agents 回复排队到达；回合运行中除 /stop 外斜杠命令延迟到回合结束执行',
        'license_status': 'changelog-derived',
        'summary': '代理视图回复以排队消息形式到达；回合正在运行时发送的斜杠命令，除 /stop 外都会等到当前回合结束后再执行。',
        'sources': [changelog_src],
        'attributes': {'area': 'agents-view', 'surface': 'CLI'},
    },
    {
        'id': 'feat_plugin_npm_pack_ignore_scripts_integrity',
        'class': 'Plugin',
        'label': '插件 npm 源安装：npm pack --ignore-scripts 抓取并校验完整性，安装脚本不执行',
        'license_status': 'changelog-derived',
        'summary': '来自 npm 源的插件包以 npm pack --ignore-scripts 方式抓取并做完整性校验；包安装脚本不再随安装流程执行。',
        'sources': [changelog_src],
        'attributes': {'area': 'plugin-install', 'security': 'install-scripts-not-run'},
    },
    {
        'id': 'feat_code_review_inline_prompts_uncustomized_models',
        'class': 'Capability',
        'label': '/code-review 为无定制调参模型使用精简内联评审提示，不再派生多个评审子代理',
        'license_status': 'changelog-derived',
        'summary': '对没有专属调参配置的模型，/code-review 使用更精简的内联评审提示，替代派生多个评审子代理的做法。',
        'sources': [changelog_src],
        'attributes': {'area': 'code-review', 'mode': 'inline-prompt'},
    },
    {
        'id': 'feat_mcp_tool_result_images_persisted_file',
        'class': 'Tool',
        'label': 'MCP 工具返回图片保存为文件，供 Bash/Read 打开',
        'license_status': 'changelog-derived',
        'summary': 'MCP 工具结果中的图片会被保存为文件，使 Bash、Read 等工具可以直接打开查看。',
        'sources': [changelog_src],
        'attributes': {'area': 'mcp-tool-result', 'artifact': 'image-file'},
    },
    {
        'id': 'fix_headless_mcp_transient_connect_retry_without_slowest_wait',
        'class': 'Capability',
        'label': '无头模式 MCP 远程服务器瞬时首连失败可重试，不必等待最慢服务器完成连接',
        'license_status': 'changelog-derived',
        'summary': '无头模式下，远程 MCP 服务器首次连接瞬时失败时会重试；该重试不需要等待最慢的其他服务器先完成连接。',
        'sources': [changelog_src],
        'attributes': {'area': 'mcp-startup', 'mode': 'headless'},
    },
    {
        'id': 'feat_stream_json_startup_deferred_mcp_arrive_later',
        'class': 'Capability',
        'label': 'stream-json 首轮不再等待尚未连接的延迟加载 MCP；工具在后续回合到达',
        'license_status': 'changelog-derived',
        'summary': '使用 --input-format stream-json 的会话首轮不再等待仍在连接、且由工具搜索延迟加载的 MCP 服务器；其工具列表在后续回合到达。',
        'sources': [changelog_src],
        'attributes': {'area': 'cli-stream-json', 'deferred': 'mcp-tools'},
    },
    {
        'id': 'feat_monitor_notification_output_exit_single',
        'class': 'Tool',
        'label': 'Monitor 最终输出与退出码合并为一条通知，节省模型回合',
        'license_status': 'changelog-derived',
        'summary': 'Monitor 后台脚本的最终输出与退出状态合并为一条通知送达，不再分成两条通知，从而节省一次模型回合。',
        'sources': [changelog_src],
        'attributes': {'area': 'monitor-notification'},
    },
    {
        'id': 'feat_worktree_submodule_removal_safety_check',
        'class': 'Capability',
        'label': '删除含子模块检出的代理 worktree 前执行安全检查',
        'license_status': 'changelog-derived',
        'summary': '移除代理使用的 Git worktree 前，会检查其中是否包含子模块检出；存在子模块时先经过安全检查再删除。',
        'sources': [changelog_src],
        'attributes': {'area': 'worktree-safety', 'vcs': 'git-submodule'},
    },
    {
        'id': 'feat_local_session_artifact_watch_no_automatic_turn',
        'class': 'Capability',
        'label': '本地会话监听 Artifact 外部重发布不再自动开启新回合，改由后续 Artifact 工具结果获知',
        'license_status': 'changelog-derived',
        'summary': '本地会话中，已监听 Artifact 在别处发布新版本时不再自动触发新回合；Claude 在后续 Artifact 工具结果中获知版本变化。',
        'sources': [changelog_src],
        'attributes': {'area': 'artifact-watch', 'session': 'local'},
    },
    {
        'id': 'feat_commit_verify_skill_pre_commit',
        'class': 'Skill',
        'label': '提交前运行名为 verify 的项目/用户技能；纯文档或纯测试提交除外',
        'license_status': 'changelog-derived',
        'summary': '当项目或用户技能中存在名为 verify 的技能时，Claude 在提交前运行该技能；纯文档提交与纯测试提交不触发这一前置检查。',
        'sources': [changelog_src],
        'attributes': {'area': 'git-commit', 'skill_name': 'verify', 'exclusions': ['docs-only', 'tests-only']},
    },
    {
        'id': 'feat_background_workflow_status_row',
        'class': 'Capability',
        'label': '后台 Workflow 状态行展示名称、进度条、宽屏代理数、耗时、token 与大工作流警告',
        'license_status': 'changelog-derived',
        'summary': '提示下方的后台 Workflow 状态行显示名称、进度条；宽屏终端显示代理数量，并展示已用时间、总 token 数以及大工作流警告。',
        'sources': [changelog_src],
        'attributes': {'area': 'workflow-ui', 'surface': 'terminal'},
    },
    {
        'id': 'feat_mcp_managed_config_parse_failure_exclusive_warn',
        'class': 'Capability',
        'label': 'managed-mcp.json 不可读或解析失败时保留 MCP 独占控制并在启动时告警',
        'license_status': 'changelog-derived',
        'summary': '企业托管 managed-mcp.json 无法读取或解析时，仍保持独占 MCP 控制：用户、项目与插件服务器不加载，并在启动时给出告警。',
        'sources': [changelog_src],
        'attributes': {'area': 'managed-mcp', 'policy': 'exclusive-control-on-parse-failure'},
    },
    {
        'id': 'feat_api_retry_budget_shared_whole_model_call',
        'class': 'Capability',
        'label': 'API 请求重试预算按整个模型调用共享；流式与非流式兜底、中途断连不再另起预算',
        'license_status': 'changelog-derived',
        'summary': '失败 API 请求的重试预算覆盖整个模型调用；默认重试设置下一次失败调用最多发送 14 个请求，流式与非流式兜底、中途断连共享同一预算。',
        'sources': [changelog_src],
        'attributes': {'area': 'api-retry', 'budget_scope': 'whole-model-call'},
    },
    {
        'id': 'feat_system_prompt_dynamic_boundary_global_cache',
        'class': 'Capability',
        'label': '含 __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ 的 --system-prompt：分隔线上方文本全局缓存',
        'license_status': 'changelog-derived',
        'summary': '--system-prompt 中包含 __SYSTEM_PROMPT_DYNAMIC_BOUNDARY__ 行时，该行上方文本按全局方式缓存；行为与 SDK 的数组形式一致。',
        'sources': [changelog_src],
        'attributes': {'area': 'system-prompt-caching', 'marker': '__SYSTEM_PROMPT_DYNAMIC_BOUNDARY__'},
    },
]

links = [
    ('feat_agents_view_queued_reply_deferred_slash', 'integrates_with', 'cli_cmd_agents_view', '排队回复与延迟命令作用于 agents 代理视图'),
    ('feat_agents_view_queued_reply_deferred_slash', 'integrates_with', 'cap_subagents', '后台子代理会话通过代理视图接收排队回复'),
    ('feat_plugin_npm_pack_ignore_scripts_integrity', 'integrates_with', 'plugin_install_registry_only', '安装脚本隔离与 registry-only 来源限制同属插件安装安全规则'),
    ('feat_plugin_npm_pack_ignore_scripts_integrity', 'bundles', 'plugin_bundle', '校验后的插件包随插件打包单元分发'),
    ('feat_code_review_inline_prompts_uncustomized_models', 'integrates_with', 'bp_code_review_subagent', '内联提示模式替代或补充独立评审子代理路径'),
    ('feat_code_review_inline_prompts_uncustomized_models', 'integrates_with', 'feat_code_review_max_findings', '评审提示精简后仍受发现条数上限参数约束'),
    ('feat_mcp_tool_result_images_persisted_file', 'integrates_with', 'tool_mcp_resources', '图片结果来自 MCP 工具/资源返回通道'),
    ('feat_mcp_tool_result_images_persisted_file', 'integrates_with', 'tool_read', '落盘图片可由 Read 文件读取工具打开'),
    ('fix_headless_mcp_transient_connect_retry_without_slowest_wait', 'connects_via', 'mcp_transport_http_sse_ws', '瞬时重试作用于远程 HTTP/SSE/WebSocket MCP 传输'),
    ('fix_headless_mcp_transient_connect_retry_without_slowest_wait', 'integrates_with', 'feat_mcp_startup_wait_ms', '重试语义与启动阶段 MCP 等待上限共同约束首回合连接行为'),
    ('feat_stream_json_startup_deferred_mcp_arrive_later', 'integrates_with', 'session_script_json', '延迟 MCP 工具到达行为发生在 stream-json 结构化会话接口中'),
    ('feat_stream_json_startup_deferred_mcp_arrive_later', 'integrates_with', 'mcp_always_load_false', '延迟加载服务器对应 alwaysLoad:false 的首回合非阻塞模式'),
    ('feat_monitor_notification_output_exit_single', 'integrates_with', 'tool_monitor', '合并通知由 Monitor 后台监控工具产生'),
    ('feat_worktree_submodule_removal_safety_check', 'integrates_with', 'tool_enter_worktree', '安全检查围绕代理进入和移除的 Git worktree 执行'),
    ('feat_worktree_submodule_removal_safety_check', 'integrates_with', 'cap_subagents', '受检查的 worktree 属于子代理隔离运行环境'),
    ('feat_local_session_artifact_watch_no_automatic_turn', 'integrates_with', 'tool_artifact', '监听对象是 Artifact 工具发布的制品'),
    ('feat_local_session_artifact_watch_no_automatic_turn', 'integrates_with', 'feat_artifact_watch_limit', '不自动开回合的行为与同时监听数量上限同属 Artifact 监听规则'),
    ('feat_commit_verify_skill_pre_commit', 'integrates_with', 'cap_git_workflow', 'verify 技能挂载到提交前的 Git 工作流环节'),
    ('feat_background_workflow_status_row', 'integrates_with', 'tool_workflow', '状态行展示的数据来自 Workflow 动态工作流工具'),
    ('feat_mcp_managed_config_parse_failure_exclusive_warn', 'integrates_with', 'mcp_managed_config', '解析失败兜底是托管 MCP 配置策略的启动期边界规则'),
    ('feat_api_retry_budget_shared_whole_model_call', 'integrates_with', 'env_nonstreaming_timeout_retries', '共享重试预算与既有非流式超时重试上限配置相互约束'),
    ('feat_system_prompt_dynamic_boundary_global_cache', 'integrates_with', 'cli_system_prompt_flags', '动态边界缓存规则作用于 --system-prompt 系列命令行提示入口'),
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
