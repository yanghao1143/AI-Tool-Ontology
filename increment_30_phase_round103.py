#!/usr/bin/env python3
"""Phase 30 round103: add stall/timeout/loop-prevention, memory, runner, gateway, plugin env entries."""
import json, os, re, html, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ONT = os.path.join(ROOT, 'claude_code_ontology.json')
o = json.load(open(ONT, encoding='utf-8'))
inst = {i['id']: i for i in o['instances']}
rels = {(r['source_id'], r['relation'], r['target_id']) for r in o['relations']}

DOC = 'https://code.claude.com/docs/en'
CHANGELOG = 'https://code.claude.com/docs/en/changelog'

# id, var, label tail, summary, anchor, relation, class
entries = [
    ('env_async_agent_stall_timeout_ms', 'CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS',
     '异步代理停滞超时（含 Workflow 外子代理）',
     '官方文档：设置异步代理停滞判定超时；该超时同样适用于 Workflow 之外的子代理，用于代理长时间无进展时触发停滞处理而非无限挂起。边界：只约束停滞等待，不改变代理权限或上下文隔离。',
     'sa_general', 'integrates_with', 'Capability'),
    ('env_max_web_searches_per_session', 'CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION',
     '每会话 WebSearch 调用次数上限',
     '官方 changelog：会话级 WebSearch 工具调用次数上限（默认 200，可用该变量调整），用于阻止失控的搜索循环。边界：只约束搜索调用次数，不限制 WebFetch 抓取。',
     'tool_web_search', 'integrates_with', 'Capability'),
    ('env_web_search_refills_per_hour', 'CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR',
     'WebSearch 预算按小时补充速率',
     '官方 changelog：交互会话 WebSearch 预算随时间补充（默认 100 次/小时）；该变量设置补充速率，置 0 关闭补充。边界：与每会话次数上限配合，不改变搜索结果来源。',
     'tool_web_search', 'integrates_with', 'Capability'),
    ('env_enable_stream_watchdog', 'CLAUDE_ENABLE_STREAM_WATCHDOG',
     '响应流看门狗（无事件 5 分钟中止重试）',
     '官方 changelog：响应流在 5 分钟内未产生任何事件时中止并重试；置 0 关闭。用于检测流冻结/挂起，避免请求无限等待。边界：只覆盖流式响应事件空闲判定，不约束工具执行超时。',
     'env_retry_watchdog_max_wait_ms', 'integrates_with', 'Capability'),
    ('env_stream_first_byte_timeout_ms', 'CLAUDE_STREAM_FIRST_BYTE_TIMEOUT_MS',
     '流式首字节超时',
     '官方 changelog：流式响应首字节到达超时阈值；修复该变量在 Claude apps 网关会话中被忽略的问题。边界：与空闲超时分别约束首包与后续事件。',
     'env_retry_watchdog_max_wait_ms', 'integrates_with', 'Capability'),
    ('env_goal_checkin_minutes', 'CLAUDE_CODE_GOAL_CHECKIN_MINUTES',
     '/goal 长时间运行检查间隔（分钟）',
     '官方 changelog：运行超过 30 分钟的目标任务由 Claude 主动检查进度，而非无限等待；置 0 退出该检查。边界：只约束长时间目标任务的检查节奏，不改变退出条件判定。',
     'tool_task', 'integrates_with', 'Capability'),
    ('env_disable_auto_memory', 'CLAUDE_CODE_DISABLE_AUTO_MEMORY',
     '关闭自动记忆写入开关',
     '官方 memory 文档：置 1 通过环境变量关闭 Auto Memory 自动记忆。边界：只关闭自动记忆写入，不删除已有记忆文件，也不影响手动读取记忆。',
     'mem_auto_memory', 'integrates_with', 'Capability'),
    ('env_memory_stores', 'CLAUDE_MEMORY_STORES',
     '已挂载团队记忆存储清单',
     '官方 changelog：远程会话中挂载的团队记忆存储（memory stores）配置；修复远程会话无法检索已挂载团队记忆存储的问题。边界：只声明记忆存储挂载，不等同于本地记忆文件。',
     'mem_memory_md_index', 'integrates_with', 'Capability'),
    ('env_tool_memory_limit', 'CLAUDE_CODE_TOOL_MEMORY_LIMIT',
     'Linux Bash 工具命令内存 cgroup 上限',
     '官方 changelog：可选的 Bash 工具命令内存 cgroup 支持（Linux），使失控的构建进程无法占满内存导致会话停滞。边界：仅适用 Linux 工具命令，不约束模型上下文内存。',
     'tool_shell', 'integrates_with', 'Capability'),
    ('env_script_caps', 'CLAUDE_CODE_SCRIPT_CAPS',
     '每会话脚本调用次数上限',
     '官方 changelog：配合子进程环境隔离，限制每会话脚本调用次数；用于约束脚本类工具的重复派生。边界：只计数脚本调用，不限制普通 Bash 命令。',
     'tool_shell', 'integrates_with', 'Capability'),
    ('env_max_retries', 'CLAUDE_CODE_MAX_RETRIES',
     '瞬时错误重试次数上限',
     '官方 changelog：非容量类瞬时错误的重试次数上限（重试计数提升至 300，并解除原先 15 的上限约束）。边界：只约束瞬时错误重试，不覆盖 429/529 容量看门狗等待。',
     'env_retry_watchdog_max_wait_ms', 'integrates_with', 'Capability'),
    ('env_resume_interrupted_turn', 'CLAUDE_CODE_RESUME_INTERRUPTED_TURN',
     '恢复时续跑被中断回合开关',
     '官方 changelog：会话恢复时是否重跑被中断的回合；修复 Hook continue:false 停止的回合被该变量重新执行的问题。边界：只影响恢复路径的回合重跑，不改变正常完成回合。',
     'cli_session_persistence', 'integrates_with', 'Session'),
    ('env_resume_interrupted_turn_max_age_ms', 'CLAUDE_CODE_RESUME_INTERRUPTED_TURN_MAX_AGE_MS',
     '可续跑中断回合的最大年龄（毫秒）',
     '官方 changelog：会话迁移到新 runner 时，超过该年龄的未完成工具调用回合不再续跑。边界：与中断回合开关配合，只约束旧回合恢复时限。',
     'cli_session_persistence', 'integrates_with', 'Session'),
    ('env_runner_session_uuid', 'CLAUDE_RUNNER_SESSION_UUID',
     '自托管 Runner 会话 UUID 注入',
     '官方 changelog：自托管 runner 会话与其检出目录同时设置该会话 UUID；用于 runner 会话标识与关联。边界：标识变量，不携带凭证内容。',
     'cli_cmd_self_hosted_runner', 'integrates_with', 'Session'),
    ('env_runner_correlation_id', 'CLAUDE_RUNNER_CORRELATION_ID',
     'spawn-runner 钩子关联 ID 注入',
     '官方 CLI 参考：使用 --environment 时，将关联 ID 作为 CLAUDE_RUNNER_CORRELATION_ID 传入 spawn-runner 钩子环境；要求 Claude Code v2.1.328 及以上。边界：仅传递关联标识。',
     'cli_cmd_self_hosted_runner', 'integrates_with', 'Session'),
    ('env_runner_spawn_reason', 'CLAUDE_RUNNER_SPAWN_REASON',
     'Runner 派生原因注入 spawn-runner 钩子',
     '官方 changelog：编排器 spawn-runner 钩子环境中加入派生原因（例如 runner 类型），说明 Anthropic 为何发送该请求。边界：只记录派生原因，不控制派生决策。',
     'cli_cmd_self_hosted_runner', 'integrates_with', 'Session'),
    ('env_gateway_log_format', 'CLAUDE_CODE_GATEWAY_LOG_FORMAT',
     'Claude apps 网关日志格式（json）',
     '官方 changelog：网关日志行设为 JSON（含 severity、time、message），供日志采集系统解析。边界：只改变日志输出格式，不改变网关路由或鉴权。',
     'cli_cmd_gateway', 'integrates_with', 'Capability'),
    ('env_gateway_proxy_is_egress_boundary', 'CLAUDE_GATEWAY_PROXY_IS_EGRESS_BOUNDARY',
     '网关前向代理作为唯一出口边界',
     '官方 changelog：置 1 用于仅以前向代理为出口的 Claude apps 网关；所有出站请求经代理转交。边界：声明网络出口边界，不等同于鉴权或访问控制策略。',
     'cli_cmd_gateway', 'constrained_by', 'SecurityBoundary'),
    ('env_plugin_data', 'CLAUDE_PLUGIN_DATA',
     '插件持久状态目录变量（跨更新保留）',
     '官方 changelog：提供 ${CLAUDE_PLUGIN_DATA} 变量存放插件持久状态，插件更新后保留；卸载插件前会提示是否删除。边界：状态目录定位，不涉及插件代码执行授权。',
     'tool_plugin_skill', 'integrates_with', 'Plugin'),
    ('env_session_id_substitution', 'CLAUDE_SESSION_ID',
     '技能可用的当前会话 ID 字符串替换',
     '官方 changelog：为技能提供 ${CLAUDE_SESSION_ID} 字符串替换以访问当前会话 ID。边界：仅会话标识，不暴露会话历史内容。',
     'cli_session_persistence', 'integrates_with', 'Session'),
    ('env_max_output_tokens', 'CLAUDE_CODE_MAX_OUTPUT_TOKENS',
     '网关模型输出 token 上限覆盖',
     '官方 changelog：在模型输出 token 更少的网关之后，将该变量设为对应输出上限，避免 max_tokens 报错。边界：只覆盖输出上限，不改变上下文窗口输入额度。',
     'env_retry_watchdog_max_wait_ms', 'integrates_with', 'Capability'),
    ('env_disable_mcp_tasks', 'CLAUDE_CODE_DISABLE_MCP_TASKS',
     '关闭 MCP 任务开关',
     '官方 changelog：置 1 关闭 MCP 任务（在 Bedrock、Vertex、Foundry、LLM 网关等场景下与遥测开关并列）。边界：只关闭 MCP 任务调度，不卸载已配置的 MCP 服务器。',
     'tool_web', 'connects_via', 'Capability'),
    ('env_disable_bg_exit_handoff', 'CLAUDE_CODE_DISABLE_BG_EXIT_HANDOFF',
     '关闭后台任务退出移交',
     '官方 agent-view 文档：置 1 使后台任务随进程一并停止，不再把携带内容移交给后续会话。边界：只改变后台任务退出移交行为，不影响前台会话恢复。',
     'tool_task', 'integrates_with', 'Capability'),
    ('env_disable_agent_progress_summaries', 'CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES',
     '关闭子代理进度摘要',
     '官方 changelog（自 2.1.318）：置 1 关闭子代理进度摘要及其请求输出。边界：只抑制进度展示，不改变子代理执行结果回交。',
     'sa_general', 'integrates_with', 'Capability'),
]

added_i, added_r = 0, 0
for eid, var, tail, summary, anchor, rel, cls in entries:
    if eid in inst:
        continue
    if anchor not in inst:
        print('MISSING ANCHOR', anchor); sys.exit(1)
    if (eid, rel, anchor) in rels:
        continue
    inst[eid] = {
        'id': eid, 'class': cls,
        'label': f'{var} {tail}',
        'license_status': 'configuration-documentation',
        'summary': summary,
        'sources': [CHANGELOG if 'changelog' in summary or 'CLI' not in summary else DOC],
    }
    o['relations'].append({
        'source_id': eid, 'source_label': inst[eid]['label'],
        'relation': rel,
        'relation_label': {'integrates_with': '集成于', 'constrained_by': '受边界约束', 'connects_via': '经由连接'}[rel],
        'target_id': anchor, 'target_label': inst[anchor]['label'],
    })
    rels.add((eid, rel, anchor)); added_i += 1; added_r += 1

json.dump(o, open(ONT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
# reload from disk to confirm persistence
o2 = json.load(open(ONT, encoding='utf-8'))
print('added instances', added_i, 'relations', added_r, 'total', len(o2['instances']), len(o2['relations']))
