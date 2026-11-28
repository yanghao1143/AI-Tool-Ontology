#!/usr/bin/env python3
"""20-minute phase incremental ontology update: subagent documentation facts plus changelog fixes."""
import json
import os
import tempfile
from pathlib import Path

p = Path("claude_code_ontology.json")
d = json.loads(p.read_text(encoding="utf-8"))
inst = d["instances"]
rel = d["relations"]
ids = {i["id"] for i in inst}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}

docs_subagents = "https://code.claude.com/docs/en/subagents"
docs_settings = "https://code.claude.com/docs/en/settings"
docs_mcp = "https://code.claude.com/docs/en/mcp-quickstart"
changelog = "https://code.claude.com/docs/en/changelog"
class_labels = {c["id"]: c["label"] for c in d["ontology"]["classes"]}
rel_labels = {r["id"]: r["label"] for r in d["ontology"]["relation_types"]}

new = [
    {
        "id": "env_subagent_model_force",
        "class": "Capability",
        "label": "CLAUDE_CODE_SUBAGENT_MODEL_FORCE 强制统一子代理模型",
        "license_status": "configuration-documentation",
        "summary": "CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1 与 CLAUDE_CODE_SUBAGENT_MODEL 配合，把同一模型默认施加到子代理、队友与 Workflow 代理；force 开启时子代理定义内 model 字段和调用方传入模型均被忽略。边界：只约束模型选择，不改变工具权限、上下文隔离或模型可用性限制。",
        "sources": [docs_subagents],
        "attributes": {"env": "CLAUDE_CODE_SUBAGENT_MODEL_FORCE", "area": "subagent-model-selection"},
    },
    {
        "id": "env_disable_explore_plan_agents",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS 关闭内置 Explore/Plan 代理",
        "license_status": "configuration-documentation",
        "summary": "CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS=1 移除内置 Explore 与 Plan 子代理；对应探索或规划请求改由主会话复用自身提示处理。边界：仅屏蔽内置代理类型，不影响用户级、项目级或自定义子代理定义。",
        "sources": [docs_subagents],
        "attributes": {"env": "CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS", "area": "built-in-subagent-disable"},
    },
    {
        "id": "flag_append_subagent_system_prompt_file",
        "class": "Tool",
        "label": "--append-subagent-system-prompt-file 子代理系统提示文件入口",
        "license_status": "configuration-documentation",
        "summary": "当命令行 --append-subagent-system-prompt 文本过长时，可改用 --append-subagent-system-prompt-file 从文件读取追加到子代理系统提示的内容。边界：文件内容只是子代理提示补充，不替代子代理 frontmatter、tools 字段或权限定义。",
        "sources": [docs_subagents],
        "attributes": {"flag": "--append-subagent-system-prompt-file", "area": "subagent-system-prompt"},
    },
    {
        "id": "cap_subagent_tool_pool_filter",
        "class": "Capability",
        "label": "子代理工具池两层过滤与 fork 豁免",
        "license_status": "configuration-documentation",
        "summary": "子代理继承主会话内置工具与 MCP 工具后，先经第一层固定工具移除过滤；后台运行的子代理再经第二层内置工具范围过滤；fork 跳过两层过滤并保留主会话完整工具池。边界：过滤结果不改变主会话工具池，也不绕过工具自身审批规则。",
        "sources": [docs_subagents],
        "attributes": {"area": "subagent-tool-pool"},
    },
    {
        "id": "cap_subagent_permission_inheritance",
        "class": "PermissionMode",
        "label": "子代理 permissionMode 随主会话模式继承与覆盖规则",
        "license_status": "configuration-documentation",
        "summary": "子代理未设置权限模式时继承主会话模式；bypassPermissions、auto、plan 等主会话模式会覆盖子代理定义中的部分 permissionMode 值，dontAsk 仅拒绝会触发提示的调用。边界：继承只处理模式选择，allow/ask/deny 规则仍按主会话规则栈求值。",
        "sources": [docs_subagents],
        "attributes": {"area": "subagent-permission-inheritance"},
    },
    {
        "id": "env_disable_background_tasks",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS 关闭后台任务等待开关",
        "license_status": "configuration-documentation",
        "summary": "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1 关闭后台任务：子代理需等待完成，后台命令也不可用，Ctrl+B 不再把任务移到后台。边界：只改变等待与后台调度语义，不改变子代理可用工具或权限范围。",
        "sources": [docs_subagents],
        "attributes": {"env": "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "area": "background-task-toggle"},
    },
    {
        "id": "cap_subagent_addressable_name",
        "class": "Capability",
        "label": "Agent name 参数与可寻址子代理/队友名称",
        "license_status": "configuration-documentation",
        "summary": "Agent 工具的 name 参数让子代理获得可寻址名称，任务结束后仍可按名称发消息或恢复；Agent Teams 开启时通常成为 teammate，fork 或调用自身携带 isolation 的情形除外。边界：名称用于消息与恢复寻址，不等同于独立持久账号或跨设备身份。",
        "sources": [docs_subagents],
        "attributes": {"area": "subagent-naming"},
    },
    {
        "id": "fix_mod_render_row_throw_engine_fallback",
        "class": "Plugin",
        "label": "Mod ui.render 行抛错时引擎回退绘制自有行",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：Mod 的 ui.render 钩子写出使行绘制抛错的值时，引擎不再结束会话，改为由自身绘制该行并隔离失败区域。边界：记录渲染失败隔离行为，不收录 Mod 内部绘制实现或未公开接口细节。",
        "sources": [changelog],
        "attributes": {"area": "mod-render-fault-isolation"},
    },
    {
        "id": "fix_plugin_validate_clean_plugin_json",
        "class": "Plugin",
        "label": "plugin validate 不再误判官方市场插件并列出干净 plugin.json",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：claude plugin validate 在官方市场自身插件场景下不再跳过或误报；--json 输出可列出解析干净的 plugin.json 条目。边界：仅描述清单校验命令的公开行为，不推断插件市场内部审核流程。",
        "sources": [changelog],
        "attributes": {"area": "plugin-manifest-validation"},
    },
    {
        "id": "fix_plugin_component_failure_message",
        "class": "Plugin",
        "label": "插件失败组件展示携带的失败原因而非空 Error",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：插件界面组件失败且错误未携带消息时，不再只显示 Error 或空白；界面保留可追溯的失败来源与原因提示。边界：只记录用户可见失败提示口径，不收录插件运行时内部异常结构。",
        "sources": [changelog],
        "attributes": {"area": "plugin-error-display"},
    },
    {
        "id": "fix_mod_client_region_persistent_failure",
        "class": "Plugin",
        "label": "Mod Client 区域单次绘制抛错后不再整会话持续失败",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：Mod Client 在终端绘制过程中抛错后，对应区域不再整段会话保持失败；后续绘制可恢复并隔离已失败的客户端区域。边界：属于前端区域故障恢复行为，不暴露 Mod Client 内部状态模型。",
        "sources": [changelog],
        "attributes": {"area": "mod-client-region-recovery"},
    },
    {
        "id": "fix_remote_attachments_16_file_limit",
        "class": "Tool",
        "label": "云端/遥控会话附件超过 16 个时不再只送达首批",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：Claude apps 消息附带 17 至 20 个文件时，此前只送达前 16 个；修复后附件数量上限行为与消息送达口径一致。边界：描述公开文件送达修复，不记录附件上传协议或内部分片实现。",
        "sources": [changelog],
        "attributes": {"area": "remote-attachment-delivery"},
    },
    {
        "id": "fix_remote_control_mac_idle_sleep",
        "class": "Channel",
        "label": "macOS 空闲睡眠期间 Remote Control 会话不再中途停止",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：macOS 上由 claude remote-control 启动的 Remote Control 会话，不再因机器进入空闲睡眠而在回合中途停止。边界：记录操作系统电源状态对遥控通道的公开影响，不收录睡眠唤醒内部进程机制。",
        "sources": [changelog],
        "attributes": {"area": "remote-control-power-state"},
    },
    {
        "id": "fix_skip_auth_custom_authorization_header",
        "class": "SecurityBoundary",
        "label": "跳过鉴权可用性检查保持自定义 Authorization 头部一致",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：Bedrock、Vertex、Mantle 等第三方提供商在跳过鉴权的可用性检查中，不再因 ANTHROPIC_CUSTOM_HEADERS 重复设置 Authorization 而发送与真实请求不同的头部。边界：属于请求头部一致性与鉴权边界事实，不收录凭证值、令牌格式或认证算法。",
        "sources": [changelog],
        "attributes": {"area": "third-party-provider-auth-header"},
    },
    {
        "id": "feat_agent_reply_queued_delivery",
        "class": "Session",
        "label": "代理回复排队送达与运行中斜杠命令延后执行",
        "license_status": "changelog-derived",
        "summary": "changelog 变更：Claude 代理回复以排队消息形式送达；回合运行期间发送的斜杠命令，除 /stop 外，在当前回合结束后再执行。边界：描述消息队列与命令调度顺序，不改变命令自身权限审批。",
        "sources": [changelog],
        "attributes": {"area": "agent-message-queue"},
    },
    {
        "id": "fix_resume_parallel_tool_call_history_loss",
        "class": "Session",
        "label": "恢复崩溃会话时并行工具调用后的回合记录不再丢失",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：使用 --resume 或 --continue 恢复此前崩溃或被杀掉的会话时，批量并行工具调用之后的历史回合不再丢失。边界：只处理会话记录恢复，不保证外部文件、仓库状态或后台进程自动还原。",
        "sources": [changelog],
        "attributes": {"area": "session-resume-tool-history"},
    },
    {
        "id": "fix_tool_hook_nontext_object_api_400",
        "class": "HookEvent",
        "label": "工具或钩子返回非文本对象不再触发 API 400",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：工具或 Hook 返回对象、数字、布尔值而非文本时，连同已恢复会话在内不再导致后续 API 请求 400；非文本结果按允许的结果类型处理。边界：记录公开结果类型约束，不解析 Hook 内部回调调用结构。",
        "sources": [changelog],
        "attributes": {"area": "tool-hook-result-type"},
    },
    {
        "id": "fix_cloud_large_history_container_wake",
        "class": "Session",
        "label": "超大历史云会话在 transcript 加载期间容器停止后仍可唤醒",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：历史非常庞大的云会话在 transcript 加载期间容器停止后，不再永久无法唤醒；会话恢复路径纳入历史加载完成后的容器调度。边界：属于云会话生命周期公开行为，不收录容器编排或磁盘快照内部实现。",
        "sources": [changelog],
        "attributes": {"area": "cloud-session-history-wake"},
    },
    {
        "id": "fix_fallback_model_standard_speed",
        "class": "ModelService",
        "label": "回退模型无法快速运行时采用标准速度并给出一次性提示",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：被拒绝后重试或 --fallback-model 回退到的模型不能运行快速模式时，按标准速度运行；交互式会话给出一次性提示。边界：回退仍受模型可用性、托管锁定和额度限制约束，不绕过提供商策略。",
        "sources": [changelog],
        "attributes": {"area": "fallback-model-speed"},
    },
    {
        "id": "fix_mcp_auth_reminder_discovery_cache",
        "class": "Protocol",
        "label": "发现缓存开启时重新授权后不再重复提示 MCP 需要认证",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：无头会话在 MCP 发现缓存开启且成功重新授权后，不再重复显示服务器需要认证的提醒。边界：记录连接状态与缓存衔接行为，不收录 OAuth 令牌存储或会话内部状态字段。",
        "sources": [changelog],
        "attributes": {"area": "mcp-auth-cache-state"},
    },
    {
        "id": "fix_subagent_handback_task_id_name",
        "class": "AgentSDK",
        "label": "子代理回交消息优先显示代理名称而非原始 task id",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：子代理未注册名称时，回交消息不再展示原始任务 ID；结果回交界面按可用代理名称或标识呈现。边界：只影响消息标签可读性，不改变子代理结果结构、委派链或权限。",
        "sources": [changelog],
        "attributes": {"area": "subagent-handback-label"},
    },
    {
        "id": "fix_workflow_subagent_stall_restart",
        "class": "Tool",
        "label": "Workflow 子代理连接停滞时不再从原始提示重启",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：Workflow 工具派生的子代理在响应中途连接停滞数分钟后，不再从原始提示重新启动；停滞恢复路径保留已有执行上下文。边界：属于动态工作流代理调度修复，不收录工作流引擎内部队列或状态机。",
        "sources": [changelog],
        "attributes": {"area": "workflow-subagent-recovery"},
    },
    {
        "id": "fix_mcp_dropped_handshake_tools_gap",
        "class": "Protocol",
        "label": "MCP 旧握手断连后工具列表延迟恢复修复",
        "license_status": "changelog-derived",
        "summary": "changelog 修复：MCP 连接器在服务器丢弃旧协议握手后，工具列表可能长达一天不出现；修复后连接状态与工具枚举随握手恢复同步更新。边界：描述公开 MCP 连接状态行为，不推断协议协商内部消息顺序。",
        "sources": [changelog, docs_mcp],
        "attributes": {"area": "mcp-handshake-tool-refresh"},
    },
    {
        "id": "feat_bare_session_minimal_semantics",
        "class": "PermissionMode",
        "label": "--bare 最小会话语义：仅命令行 MCP、无后台任务与系统提醒",
        "license_status": "configuration-documentation",
        "summary": "--bare 会话只连接命令行显式命名的 MCP 服务器，不加载系统提醒与后台任务；shell 超时停止而不是转入后台运行。边界：最小会话仍遵守工具权限、网络与模型提供商边界，不成为无审批隔离模式。",
        "sources": [changelog, docs_settings],
        "attributes": {"flag": "--bare", "area": "bare-session-isolation"},
    },
]

links = [
    ("env_subagent_model_force", "integrates_with", "sa_context", "强制模型选择纳入子代理上下文配置"),
    ("env_disable_explore_plan_agents", "integrates_with", "sa_explore", "开关直接影响内置 Explore 代理是否注册"),
    ("env_disable_explore_plan_agents", "integrates_with", "sa_plan", "开关同时影响内置 Plan 代理是否注册"),
    ("flag_append_subagent_system_prompt_file", "integrates_with", "sa_context", "追加提示文件进入子代理启动上下文"),
    ("cap_subagent_tool_pool_filter", "delegates_to", "tool_agent", "Agent 工具派生子代理时应用工具池过滤"),
    ("cap_subagent_tool_pool_filter", "integrates_with", "sa_context", "工具池范围与子代理上下文加载规则衔接"),
    ("cap_subagent_permission_inheritance", "integrates_with", "perm_plan", "计划模式主会话下的子代理权限继承规则"),
    ("env_disable_background_tasks", "integrates_with", "sa_fork_mode", "后台任务开关与 fork/等待模式相互衔接"),
    ("cap_subagent_addressable_name", "communicates_with", "tool_send_message", "可寻址名称供后续消息发送与恢复使用"),
    ("fix_mod_render_row_throw_engine_fallback", "integrates_with", "feat_mods", "渲染失败隔离属于 Mods 行为修改机制"),
    ("fix_plugin_validate_clean_plugin_json", "integrates_with", "plugin_manifest", "校验行为围绕 plugin.json 清单展开"),
    ("fix_plugin_component_failure_message", "integrates_with", "plugin_bundle", "失败提示由插件打包单元的界面组件展示"),
    ("fix_mod_client_region_persistent_failure", "integrates_with", "feat_mods", "Client 区域恢复归属于 Mods 故障隔离范围"),
    ("fix_remote_attachments_16_file_limit", "integrates_with", "tool_send_user_file", "附件送达行为对应 SendUserFile 文件送达工具"),
    ("fix_remote_control_mac_idle_sleep", "connects_via", "chan_remote_control", "电源状态修复作用于 Remote Control 遥控通道"),
    ("fix_skip_auth_custom_authorization_header", "constrained_by", "boundary_network", "外部提供商请求头部一致性受网络与鉴权边界约束"),
    ("feat_agent_reply_queued_delivery", "communicates_with", "tool_send_message", "排队消息通过跨代理消息通道送达"),
    ("feat_agent_reply_queued_delivery", "integrates_with", "session_transcript", "命令与回复顺序进入会话记录衔接流程"),
    ("fix_resume_parallel_tool_call_history_loss", "integrates_with", "session_resume_state", "并行工具调用历史纳入恢复状态还原"),
    ("fix_tool_hook_nontext_object_api_400", "integrates_with", "hook_event_post_tool_use_failure", "非文本结果处理与 PostToolUse 失败/结果事件链路相关"),
    ("fix_cloud_large_history_container_wake", "integrates_with", "session_transcript_storage", "超大历史唤醒依赖 transcript 加载与保留状态"),
    ("fix_fallback_model_standard_speed", "integrates_with", "set_fallback_model", "回退速度规则作用于 fallbackModel 有序模型链"),
    ("fix_mcp_auth_reminder_discovery_cache", "integrates_with", "mcp_discovery_cache", "重复认证提醒由 MCP 发现缓存状态触发"),
    ("fix_subagent_handback_task_id_name", "integrates_with", "tool_subagent_handback", "标签修复作用于 SubagentHandback 结果回交工具"),
    ("fix_workflow_subagent_stall_restart", "integrates_with", "tool_workflow", "停滞恢复属于 Workflow 动态工作流工具调度"),
    ("fix_mcp_dropped_handshake_tools_gap", "integrates_with", "mcp_connection_status", "握手恢复后同步刷新 MCP 连接状态与工具枚举"),
    ("feat_bare_session_minimal_semantics", "integrates_with", "cli_subprocess_mode", "最小会话语义与 CLI 子进程/非交互调用模式衔接"),
]

added_inst = 0
added_rel = 0
by_id = {i["id"]: i for i in inst}
for item in new:
    if item["id"] in ids:
        continue
    inst.append(item)
    ids.add(item["id"])
    by_id[item["id"]] = item
    added_inst += 1
    triple = ("class:" + item["class"], "instance_of", item["id"])
    if triple not in triples:
        rel.append(
            {
                "source_id": "class:" + item["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": item["id"],
                "target_label": item["label"],
                "source_label": class_labels.get(item["class"], item["class"]),
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            }
        )
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    if sid not in by_id or tid not in by_id:
        raise SystemExit(f"missing link endpoint: {sid} / {tid}")
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si = by_id[sid]
    ti = by_id[tid]
    rel.append(
        {
            "source_id": sid,
            "relation": prop,
            "relation_label": rel_labels[prop],
            "target_id": tid,
            "target_label": ti["label"],
            "source_label": si["label"],
            "channel_or_note": note,
        }
    )
    triples.add(triple)
    added_rel += 1

fd, tmp = tempfile.mkstemp(dir=".", suffix=".json")
with os.fdopen(fd, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
os.replace(tmp, p)
print(f"added instances {added_inst}, added relations {added_rel}, total {len(inst)} instances, {len(rel)} relations, {len(d['boundaries'])} boundaries")
