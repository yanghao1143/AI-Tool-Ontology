#!/usr/bin/env python3
"""45-minute phase: add verified official subagent, team, MCP, permission and settings concepts."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

add_instances = [
    {
        "id": "doc_subagent_extended_thinking_inheritance",
        "class": "Capability",
        "label": "子代理继承主会话 Extended thinking 配置",
        "license_status": "configuration-documentation",
        "summary": "官方子代理文档：子代理继承主对话的 extended thinking 配置；没有按单个子代理单独设置 thinking 的字段。",
        "sources": ["https://code.claude.com/docs/en/subagents"],
        "attributes": {"area": "subagent-model", "doc_concept": "extended-thinking-inheritance"},
    },
    {
        "id": "doc_subagent_api_error_partial_output",
        "class": "Capability",
        "label": "子代理 API 错误与部分输出回交",
        "license_status": "configuration-documentation",
        "summary": "子代理因限流、过载或服务器错误结束时，把失败报告回交主会话；前台子代理若已产出文本，Agent 工具返回截断部分输出并说明任务未完成。",
        "sources": ["https://code.claude.com/docs/en/subagents"],
        "attributes": {"area": "subagent-runtime", "doc_concept": "api-error-reporting"},
    },
    {
        "id": "doc_subagent_output_report_scan",
        "class": "PermissionBoundary",
        "label": "子代理最终报告指令注入扫描边界",
        "license_status": "configuration-documentation",
        "summary": "主会话读取子代理最终报告前扫描其来源文本；扫描不移除或改写内容，只处理模仿指令文本中的转义提示，防止子代理读取过的外部材料直接向主对话注入指令。",
        "sources": ["https://code.claude.com/docs/en/subagents"],
        "attributes": {"area": "subagent-security", "doc_concept": "output-scanning"},
    },
    {
        "id": "doc_subagent_spawnable_type_restriction",
        "class": "PermissionBoundary",
        "label": "可派生子代理类型限制（Agent(agent_type) tools 规则）",
        "license_status": "configuration-documentation",
        "summary": "以 claude --agent 运行的主线程可用 Agent 工具派生子代理；tools 字段中的 Agent(agent_type) 语法限制允许派生的子代理类型；Task(...) 旧写法作为 Agent 别名兼容。",
        "sources": ["https://code.claude.com/docs/en/subagents"],
        "attributes": {"area": "subagent-permission", "doc_concept": "spawn-restriction"},
    },
    {
        "id": "doc_subagent_nested_model_inheritance",
        "class": "Capability",
        "label": "嵌套子代理模型默认继承父级",
        "license_status": "configuration-documentation",
        "summary": "嵌套子代理默认运行在派生它的父级子代理模型上；要切换模型，需在子代理 model 字段或调用参数中显式指定。",
        "sources": ["https://code.claude.com/docs/en/subagents"],
        "attributes": {"area": "subagent-model", "doc_concept": "nested-model-inheritance"},
    },
    {
        "id": "doc_team_display_mode",
        "class": "Surface",
        "label": "Agent Teams 显示模式（in-process / split panes）",
        "license_status": "configuration-documentation",
        "summary": "Agent Teams 支持进程内终端面板切换队友，或分屏为每个队友独立窗格；分屏需要 tmux 或 iTerm2，进程内模式可在普通终端使用。",
        "sources": ["https://code.claude.com/docs/en/agent-teams"],
        "attributes": {"area": "team-interface", "doc_concept": "display-mode"},
    },
    {
        "id": "doc_team_task_assign_claim_dependency",
        "class": "Capability",
        "label": "团队任务清单：分配、领取与依赖阻塞",
        "license_status": "configuration-documentation",
        "summary": "共享任务列表含 pending、in progress、completed 状态；任务可依赖其他任务，依赖未完成时显示 blocked；队友不自行领取阻塞任务，但主会话或 team lead 仍可分配。",
        "sources": ["https://code.claude.com/docs/en/agent-teams"],
        "attributes": {"area": "team-workflow", "doc_concept": "task-claim-dependency"},
    },
    {
        "id": "doc_mcp_list_changed_notification_reconnect",
        "class": "Protocol",
        "label": "MCP v2 list_changed 通知流与重连限制",
        "license_status": "configuration-documentation",
        "summary": "v2 MCP 运行时通过保持打开的通知流接收服务器 list_changed；流关闭后重连：10 秒内反复关闭最多重连三次；超过 10 秒后关闭的连接按各自重连规则处理。",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"area": "mcp-runtime", "doc_concept": "notification-stream-reconnect"},
    },
    {
        "id": "doc_mcp_channel_push_message_capability",
        "class": "Protocol",
        "label": "MCP claude/channel 推送消息能力",
        "license_status": "configuration-documentation",
        "summary": "MCP Server 声明 claude/channel 能力并由启动 --channels 选项启用后，可直接向会话推送 CI 结果、监控告警或聊天消息等外部事件，供 Claude 响应。",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"area": "mcp-channel", "doc_concept": "push-messages"},
    },
    {
        "id": "doc_mcp_tool_call_timeout",
        "class": "PermissionBoundary",
        "label": "MCP 工具调用超时边界（per-server timeout / MCP_TOOL_TIMEOUT）",
        "license_status": "configuration-documentation",
        "summary": "MCP 服务器条目 timeout 字段为单次工具调用的硬墙钟上限，服务器进度通知不延长该上限；全局 MCP_TOOL_TIMEOUT 作为兜底；低于 1000 毫秒的值忽略并回退全局设置。",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"area": "mcp-permission", "doc_concept": "tool-call-timeout"},
    },
    {
        "id": "doc_mcp_long_call_backgrounding",
        "class": "Session",
        "label": "长时间 MCP 工具调用自动转入后台任务",
        "license_status": "configuration-documentation",
        "summary": "主会话中仍在运行超过两分钟的 MCP 工具调用转入后台任务，避免阻塞会话；Claude 立即收到任务 ID 并继续工作；可由环境变量关闭自动后台化。",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"area": "mcp-runtime", "doc_concept": "long-call-backgrounding"},
    },
    {
        "id": "doc_mcp_server_task_extension",
        "class": "IntegrationArtifact",
        "label": "MCP Tasks 扩展：服务器侧长任务",
        "license_status": "configuration-documentation",
        "summary": "报告导出、构建等长作业由 MCP Server 通过 MCP tasks 扩展自行运行；主会话工具调用在服务器接受任务后返回，等待、停止、查询结果或追加提问通过任务机制处理。",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"area": "mcp-integration", "doc_concept": "server-task"},
    },
    {
        "id": "doc_mcp_project_server_trust_approvals",
        "class": "PermissionBoundary",
        "label": "项目 MCP Server 审批与工作区信任边界",
        "license_status": "configuration-documentation",
        "summary": "未签入仓库的 .mcp.json 审批只能在工作区被信任后读取；克隆仓库不能自行批准项目服务器；enableAllProjectMcpServers 或 enabledMcpjsonServers 等项目级开关受信任边界约束。",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"area": "mcp-permission", "doc_concept": "project-server-trust"},
    },
    {
        "id": "doc_mcp_cached_tool_list_status",
        "class": "Protocol",
        "label": "MCP 服务器缓存工具列表状态（cached）",
        "license_status": "configuration-documentation",
        "summary": "/mcp 与插件管理器中，历史使用过的远程 HTTP/SSE 服务器可显示 cached 状态；工具列表来自上次会话发现缓存而非启动时连接，首次使用时再连接。",
        "sources": ["https://code.claude.com/docs/en/mcp"],
        "attributes": {"area": "mcp-status", "doc_concept": "cached-tool-list"},
    },
    {
        "id": "doc_perm_compound_command_separators",
        "class": "PermissionMode",
        "label": "Bash 复合命令分隔符与逐条放行规则",
        "license_status": "configuration-documentation",
        "summary": "Bash 规则识别 &&、||、;、|、|&、& 与换行等命令分隔符；复合命令要无提示运行，每个子命令都需匹配允许规则或属于只读命令，单条前缀规则不会放行整条复合命令。",
        "sources": ["https://code.claude.com/docs/en/permissions"],
        "attributes": {"area": "permission-bash", "doc_concept": "compound-commands"},
    },
    {
        "id": "doc_perm_agent_subagent_rule",
        "class": "PermissionMode",
        "label": "Agent(AgentName) 子代理权限规则",
        "license_status": "configuration-documentation",
        "summary": "Agent(Explore)、Agent(Plan) 或 Agent(自定义名称) 规则控制可用子代理；可加入 deny 数组，或通过 --disallowedTools CLI 标志禁用指定代理。",
        "sources": ["https://code.claude.com/docs/en/permissions"],
        "attributes": {"area": "permission-agent", "doc_concept": "subagent-rule"},
    },
    {
        "id": "doc_perm_cd_directory_rule",
        "class": "PermissionMode",
        "label": "Cd 目录切换规则边界",
        "license_status": "configuration-documentation",
        "summary": "Cd 规则约束用户执行的 /cd 命令目标目录；Cd 不是模型可调用工具；裸 Cd deny 关闭整个 /cd，Cd(<path>) deny 拦截匹配目标，符号链接跳转路径也纳入检查。",
        "sources": ["https://code.claude.com/docs/en/permissions"],
        "attributes": {"area": "permission-shell", "doc_concept": "cd-rule"},
    },
    {
        "id": "doc_settings_scope_files_comparison",
        "class": "Capability",
        "label": "设置文件作用域比较（机器/队友/云会话/项目）",
        "license_status": "configuration-documentation",
        "summary": "不同设置文件按当前机器、队友机器、云会话与项目目录确定可达范围；从对应目录启动 Claude Code 时，用户、项目共享、项目本地与托管文件分别作用于不同文件夹集合。",
        "sources": ["https://code.claude.com/docs/en/settings"],
        "attributes": {"area": "settings-scope", "doc_concept": "settings-file-scope"},
    },
    {
        "id": "doc_settings_shared_team_personal_override",
        "class": "PermissionBoundary",
        "label": "团队共享设置与个人本地例外覆盖边界",
        "license_status": "configuration-documentation",
        "summary": ".claude/settings.json 提交到仓库供队友共享权限、Hooks 与插件设置；个人例外写入各自 .claude/settings.local.json，不需要提交到仓库；共享团队文件不覆盖个人本地例外。",
        "sources": ["https://code.claude.com/docs/en/settings"],
        "attributes": {"area": "settings-governance", "doc_concept": "shared-personal-override"},
    },
    {
        "id": "doc_settings_broken_headless_run_skip",
        "class": "Capability",
        "label": "无头 -p 运行损坏设置跳过与 stderr 报告",
        "license_status": "configuration-documentation",
        "summary": "-p 运行无对话框；除托管设置文档无法解析外，损坏的用户、项目或本地设置文件或其损坏值会被跳过，其余配置继续加载；默认 text 输出在 stderr 列出未加载内容。",
        "sources": ["https://code.claude.com/docs/en/settings"],
        "attributes": {"area": "settings-runtime", "doc_concept": "broken-headless-settings"},
    },
    {
        "id": "doc_settings_list_keys_merge_not_override",
        "class": "Capability",
        "label": "同类列表键合并而非整体覆盖",
        "license_status": "configuration-documentation",
        "summary": "permissions.allow 等列表键在多个设置文件中出现时合并条目，各文件可追加规则而不移除其他文件条目；fallbackModel 等模型列表或模型条目按各自有序链或合并规则处理。",
        "sources": ["https://code.claude.com/docs/en/settings"],
        "attributes": {"area": "settings-precedence", "doc_concept": "list-merge"},
    },
]

add_relations = [
    ("doc_subagent_extended_thinking_inheritance", "integrates_with", "sa_agent_definition", "子代理 frontmatter 与运行模型配置衔接"),
    ("doc_subagent_api_error_partial_output", "delegates_to", "bg_subagent", "后台/前台子代理失败结果回交主会话"),
    ("doc_subagent_output_report_scan", "constrained_by", "perm_hook_block_overrides", "报告扫描属于子代理输出安全约束层"),
    ("doc_subagent_spawnable_type_restriction", "constrained_by", "tool_agent", "Agent 工具派生范围受 tools/Agent 规则限制"),
    ("doc_subagent_nested_model_inheritance", "integrates_with", "sa_agent_definition", "嵌套子代理模型字段与父级模型关系"),
    ("doc_team_display_mode", "exposes", "team_teammate", "队友会话通过终端面板或分屏展示"),
    ("doc_team_task_assign_claim_dependency", "integrates_with", "team_mailbox", "任务清单与团队消息/协作状态衔接"),
    ("doc_mcp_list_changed_notification_reconnect", "connects_via", "mcp_server_scope", "通知流属于 MCP 服务器运行时连接范围"),
    ("doc_mcp_channel_push_message_capability", "connects_via", "mcp_provenance_source", "通道推送能力由 MCP Server 来源与配置声明"),
    ("doc_mcp_tool_call_timeout", "constrained_by", "perm_mcp_rule_pattern", "MCP 工具调用超时与权限规则共同约束调用边界"),
    ("doc_mcp_long_call_backgrounding", "integrates_with", "bg_session", "长 MCP 调用转入后台会话任务"),
    ("doc_mcp_server_task_extension", "implements", "mcp_scope_project_file", "服务器任务扩展通过 MCP 配置/接入面集成"),
    ("doc_mcp_project_server_trust_approvals", "constrained_by", "perm_workspace_trust", "项目服务器审批依赖工作区信任门禁"),
    ("doc_mcp_cached_tool_list_status", "integrates_with", "mcp_connection_status", "缓存状态归入 MCP 服务器连接状态分类"),
    ("doc_perm_compound_command_separators", "constrained_by", "perm_param_match", "复合命令与参数匹配共同构成 Bash 权限规则"),
    ("doc_perm_agent_subagent_rule", "constrained_by", "doc_subagent_spawnable_type_restriction", "Agent 名称规则与可派生类型限制互相衔接"),
    ("doc_perm_cd_directory_rule", "constrained_by", "cli_add_dir", "目录切换规则与附加工作目录授权边界相关"),
    ("doc_settings_scope_files_comparison", "integrates_with", "cfg_precedence_stack", "设置文件作用域并入优先级栈模型"),
    ("doc_settings_shared_team_personal_override", "integrates_with", "settings_project_local", "个人本地例外覆盖共享项目设置"),
    ("doc_settings_broken_headless_run_skip", "integrates_with", "settings_strict_json", "损坏设置跳过规则与严格 JSON 设置校验衔接"),
    ("doc_settings_list_keys_merge_not_override", "integrates_with", "cfg_precedence_stack", "列表合并规则属于设置优先级处理逻辑"),
]

for item in add_instances:
    if item["id"] in instances:
        continue
    data["instances"].append(item)
    instances[item["id"]] = item

for source, relation, target, note in add_relations:
    if source not in instances or target not in instances:
        raise SystemExit(f"missing anchor: {source} or {target}")
    key = (source, relation, target)
    if key in relations:
        continue
    data["relations"].append({
        "source_id": source,
        "source_label": instances[source]["label"],
        "relation": relation,
        "relation_label": next(x["label"] for x in data["ontology"]["relation_types"] if x["id"] == relation),
        "target_id": target,
        "target_label": instances[target]["label"],
        "channel_or_note": note,
    })
    relations.add(key)

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={len(add_instances)} added_relations={len(add_relations)} total_instances={len(data['instances'])} total_relations={len(data['relations'])}")
