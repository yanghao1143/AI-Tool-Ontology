#!/usr/bin/env python3
"""05-minute phase: append verified official changelog concepts not already on disk."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

CHANGELOG = "https://code.claude.com/docs/en/changelog"

# (instance, relation target, relation, note)
NEW = [
    {
        "id": "agent_spawn_teammates",
        "class": "Capability",
        "label": "`agent.spawn` 队友派生：跨插件钩子事件的统一代理 ID，`$.agent.list()` 含 idle/waiting 状态",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：队友代理可经 `agent.spawn` 派生；同一代理 ID 贯穿插件钩子事件；`$.agent.list()` 返回 idle 与 waiting 等运行状态。",
        "sources": [CHANGELOG],
        "attributes": {"area": "agent-teams", "api": "agent.spawn", "list_api": "$.agent.list()", "states": ["idle", "waiting"]},
        "target": "cap_subagents",
        "relation": "delegates_to",
        "note": "队友派生属于子代理编排能力",
    },
    {
        "id": "ui_selection_mods",
        "class": "Capability",
        "label": "Mod `$.ui.selection()`：返回全屏模式最近选中文本；选择位于单条 transcript 行时返回该行",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：Mod 可调用 `$.ui.selection()` 获取全屏模式下最近选中的文本；当选择落在同一条 transcript 行内时，同时返回该行。",
        "sources": [CHANGELOG],
        "attributes": {"area": "mod-ui", "api": "$.ui.selection()", "surface": "fullscreen-transcript"},
        "target": "plugin_bundle",
        "relation": "integrates_with",
        "note": "选择读取能力由插件 Mod 钩子模块提供",
    },
    {
        "id": "built_in_gh_api_cloud_session",
        "class": "Tool",
        "label": "云会话内置 `gh api`：镜像无 GitHub CLI 时可用；过滤文件名、jq 与错误中的控制字符不外泄到终端",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：云会话镜像未安装 GitHub CLI 时提供内置 `gh api`；内置实现会过滤文件名、jq 过滤器与 GitHub 错误中的终端控制字符。",
        "sources": [CHANGELOG],
        "attributes": {"area": "cloud-session-tool", "tool": "gh api", "guard": "strip-terminal-control-characters"},
        "target": "model_service_claude",
        "relation": "integrates_with",
        "note": "内置工具随云会话运行环境提供",
    },
    {
        "id": "prompt_draft_recovery_ctrlc_up",
        "class": "Capability",
        "label": "Ctrl+C 清空提示词后按 Up 恢复草稿，含粘贴文本与图片",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：提示词被 Ctrl+C 清空后，在空提示行按 Up 可恢复草稿；草稿包含此前粘贴的文本与图片。",
        "sources": [CHANGELOG],
        "attributes": {"area": "prompt-draft", "trigger": "Ctrl+C", "restore_key": "Up"},
        "target": "session_compact",
        "relation": "integrates_with",
        "note": "草稿恢复属于会话输入状态衔接",
    },
    {
        "id": "mcp_oauth_scope_reauth_prompt",
        "class": "PermissionMode",
        "label": "工具调用期间 MCP 服务器请求更多 OAuth scope 时触发重新认证提示",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：MCP 服务器在工具调用过程中要求追加 OAuth 授权范围时，客户端给出重新认证提示；该边界作用于 MCP 授权范围与工具调用之间。",
        "sources": [CHANGELOG],
        "attributes": {"area": "mcp-oauth", "trigger": "additional-scope-during-tool-call"},
        "target": "mcp_protocol",
        "relation": "connects_via",
        "note": "重新认证提示经由 MCP OAuth 授权流程",
    },
    {
        "id": "code_review_max_findings_cli",
        "class": "Capability",
        "label": "/code-review `--max-findings <n>|all`：覆盖常规发现条数上限；选择沿用至传入 `--max-findings default`",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：`/code-review` 支持 `--max-findings <n>|all` 调整评审发现条数；该选择被后续复用，直到再次传入 `--max-findings default`。",
        "sources": [CHANGELOG],
        "attributes": {"area": "code-review", "flag": "--max-findings", "reset": "--max-findings default"},
        "target": "cap_git_workflow",
        "relation": "integrates_with",
        "note": "发现条数上限作用于代码评审工作流",
    },
    {
        "id": "agents_view_ctrlf_group_jump_keybindings",
        "class": "Capability",
        "label": "Agents 视图 Ctrl+F 按名称查找会话，Alt+↑/↓ 跳转分组；查找、跳转与重命名可在 keybindings.json 重绑",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：Agents 视图支持 Ctrl+F 按名称查找会话，Alt+↑/↓ 在分组间跳转；查找、分组跳转与重命名均可在 keybindings.json 中重新绑定。",
        "sources": [CHANGELOG],
        "attributes": {"area": "agents-view-keybindings", "keys": ["Ctrl+F", "Alt+↑", "Alt+↓"], "config": "keybindings.json"},
        "target": "cap_subagents",
        "relation": "integrates_with",
        "note": "键盘导航作用于后台代理会话视图",
    },
    {
        "id": "permission_mode_plan_shift_tab_announcement",
        "class": "PermissionMode",
        "label": "批准计划时播报新权限模式；Shift+Tab 切换同样播报",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：批准计划后，屏幕阅读器会播报当前新权限模式；使用 Shift+Tab 切换权限模式时也触发该播报。",
        "sources": [CHANGELOG],
        "attributes": {"area": "permission-accessibility", "key": "Shift+Tab"},
        "target": "sdk_cap_permissions",
        "relation": "integrates_with",
        "note": "权限模式播报伴随权限审批流程",
    },
    {
        "id": "allowed_providers_managed_setting",
        "class": "PermissionMode",
        "label": "托管设置 `allowedProviders`：限制机器可用 API 提供方（Anthropic、自定义端点、Bedrock、Mantle、Vertex、Foundry、AWS Claude Platform、Cloud 网关）",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog：`allowedProviders` 托管设置限定机器可使用的 API 提供方；枚举覆盖 Anthropic API、自定义端点、Bedrock、Mantle、Vertex AI、Foundry、AWS 上的 Claude Platform 与 Cloud 网关。",
        "sources": [CHANGELOG],
        "attributes": {"area": "managed-provider-policy", "setting": "allowedProviders"},
        "target": "settings_managed",
        "relation": "constrained_by",
        "note": "提供方白名单属于托管策略边界",
    },
    {
        "id": "disable_web_fetch_env",
        "class": "Tool",
        "label": "`CLAUDE_CODE_DISABLE_WEB_FETCH` 环境变量关闭 WebFetch 工具",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：设置 `CLAUDE_CODE_DISABLE_WEB_FETCH` 环境变量可关闭 WebFetch 工具；该开关只控制 WebFetch，不替代网络沙箱域名规则。",
        "sources": [CHANGELOG],
        "attributes": {"area": "tool-disable", "env": "CLAUDE_CODE_DISABLE_WEB_FETCH", "tool": "WebFetch"},
        "target": "tool_web_fetch",
        "relation": "constrained_by",
        "note": "环境变量开关约束 WebFetch 工具可用性",
    },
    {
        "id": "claude_desktop_open_flag",
        "class": "Surface",
        "label": "`claude --desktop`：在当前目录打开 Claude 桌面应用；可配合 `--continue` 或 `--resume <id>` 打开既有会话",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：`claude --desktop` 在当前目录打开 Claude 桌面应用；与 `--continue` 或 `--resume <id>` 组合时打开对应既有会话。",
        "sources": [CHANGELOG],
        "attributes": {"area": "desktop-launch", "flag": "--desktop", "session_flags": ["--continue", "--resume <id>"]},
        "target": "model_service_claude",
        "relation": "exposes_surface",
        "note": "命令行入口暴露桌面应用形态",
    },
    {
        "id": "plugin_configure_command",
        "class": "PluginSkill",
        "label": "`claude plugin configure <plugin>`：展示插件选项与未设置项；`--values-stdin` 从标准输入保存新值",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：`claude plugin configure <plugin>` 展示插件选项及尚未设置的项；`--values-stdin` 从标准输入读取并保存新配置值。",
        "sources": [CHANGELOG],
        "attributes": {"area": "plugin-config", "command": "claude plugin configure", "flag": "--values-stdin"},
        "target": "plugin_bundle",
        "relation": "bundles",
        "note": "配置命令随插件打包单元提供",
    },
    {
        "id": "plugin_install_config_mcpb",
        "class": "PluginSkill",
        "label": "`claude plugin install --config <server>.<key>=<value>`：安装时设置捆绑 `.mcpb` MCP 服务器选项，无需进入 `/plugin → Configure`",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：插件安装命令的 `--config` 接受 `<server>.<key>=<value>`；捆绑 `.mcpb` MCP 服务器可在安装阶段写入自身设置，启动时不必再打开 `/plugin → Configure`。",
        "sources": [CHANGELOG],
        "attributes": {"area": "plugin-install-config", "artifact": ".mcpb", "flag": "--config"},
        "target": "plugin_bundle",
        "relation": "bundles",
        "note": "安装期配置作用于插件捆绑的 MCP 服务器",
    },
    {
        "id": "bedrock_gateway_assume_role",
        "class": "Protocol",
        "label": "Claude 应用网关 Bedrock 上游 `assume_role`：经 STS 假设 IAM 角色；可跨 AWS 账号，可选每开发者一个会话",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：Claude 应用网关在 Bedrock 上游支持 `assume_role`；网关通过 STS 假设 IAM 角色调用 Bedrock，可位于另一 AWS 账号，并可选为每个开发者使用独立会话。",
        "sources": [CHANGELOG],
        "attributes": {"area": "gateway-bedrock-auth", "mechanism": "STS AssumeRole", "cross_account": True},
        "target": "model_service_claude",
        "relation": "connects_via",
        "note": "角色假设连接网关与 Bedrock 模型上游",
    },
    {
        "id": "mcp_tool_hooks_wait_connecting",
        "class": "HookEvent",
        "label": "阻塞事件上的 `mcp_tool` 钩子等待 MCP 服务器连接，最长到 MCP 连接超时",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：PreToolUse 等阻塞事件上的 `mcp_tool` 钩子原先在 MCP 服务器仍连接时被跳过；修复后等待服务器连接，等待上限为 MCP 连接超时。",
        "sources": [CHANGELOG],
        "attributes": {"area": "mcp-tool-hook", "events": ["PreToolUse"], "wait_bound": "MCP connect timeout"},
        "target": "hook_pre_tool_use",
        "relation": "integrates_with",
        "note": "等待语义作用于阻塞型工具钩子事件",
    },
    {
        "id": "managed_settings_resolved_otel_event",
        "class": "Capability",
        "label": "`claude_code.managed_settings_resolved` OTel 事件：托管设置来源与策略辅助状态；`OTEL_LOG_MANAGED_SETTINGS=1` 记录脱敏设置与摘要",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：OpenTelemetry 事件 `claude_code.managed_settings_resolved` 记录托管设置来源与策略辅助状态；设置 `OTEL_LOG_MANAGED_SETTINGS=1` 后可记录脱敏后的设置与摘要。",
        "sources": [CHANGELOG],
        "attributes": {"area": "observability", "otel_event": "claude_code.managed_settings_resolved", "env": "OTEL_LOG_MANAGED_SETTINGS"},
        "target": "settings_managed",
        "relation": "integrates_with",
        "note": "可观测事件反映托管设置解析结果",
    },
    {
        "id": "workflow_max_concurrent_agents_setting",
        "class": "Capability",
        "label": "`CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`（1–256）：调高 Workflow 工具单次运行的并发代理上限",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：环境变量 `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` 取值 1–256，用于调高 Workflow 工具单次运行的并发代理数量，面向推理受限的扇出场景。",
        "sources": [CHANGELOG],
        "attributes": {"area": "workflow-concurrency", "env": "CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS", "range": "1-256"},
        "target": "tool_workflow",
        "relation": "integrates_with",
        "note": "并发上限约束 Workflow 工具的代理扇出",
    },
    {
        "id": "max_effort_level_setting",
        "class": "Capability",
        "label": "`maxEffortLevel` 设置（顶层或 `modelSettings` 下按模型）：在所有提供方限制 effort 等级；用户仍可选更低等级",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：`maxEffortLevel` 可置于顶层或 `modelSettings` 下按模型配置；它在所有提供方（含 Bedrock、Vertex、Foundry）限制 effort 等级，用户仍可选择更低等级。",
        "sources": [CHANGELOG],
        "attributes": {"area": "model-effort-policy", "setting": "maxEffortLevel", "scope": ["top-level", "per-model"]},
        "target": "settings_precedence",
        "relation": "integrates_with",
        "note": "effort 上限属于模型调用策略设置",
    },
    {
        "id": "per_command_allowed_domains_auto_mode",
        "class": "PermissionMode",
        "label": "自动模式沙箱下 Bash/PowerShell/Monitor 按命令配置 `allowed_domains`：仅为该命令评审并开放所需主机",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：自动模式带沙箱时，Bash、PowerShell 与 Monitor 可按命令设置 `allowed_domains`；命令所需主机随命令一起评审并单独开放，其他主机被拒绝。",
        "sources": [CHANGELOG],
        "attributes": {"area": "sandbox-network-permission", "field": "allowed_domains", "tools": ["Bash", "PowerShell", "Monitor"]},
        "target": "perm_rule_deny",
        "relation": "constrained_by",
        "note": "按命令域名白名单受权限与沙箱边界约束",
    },
    {
        "id": "monitor_watch_deadline_30_min",
        "class": "Capability",
        "label": "Monitor 监听始终带截止时间：最长 30 分钟；单提示 `-p` 运行中为 10 分钟；到期通知 Claude 重新武装",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：Monitor 监听不再使用无超时的 persistent 选项；监听始终带截止时间，常规上限 30 分钟，单提示 `-p` 运行中为 10 分钟；到期后通知 Claude 重新武装监听。",
        "sources": [CHANGELOG],
        "attributes": {"area": "monitor-watch", "default_deadline_minutes": 30, "noninteractive_deadline_minutes": 10},
        "target": "tool_monitor",
        "relation": "integrates_with",
        "note": "截止时间规则约束 Monitor 后台监听",
    },
    {
        "id": "host_config_snapshot_option",
        "class": "Capability",
        "label": "`--host-config-snapshot disk|memory`：主机配置目录超 64 MiB 时避免静默丢失设置、技能、插件与 MCP 服务器",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：自托管运行器在主机配置目录超过 64 MiB 时曾静默丢失设置、技能、插件与 MCP 服务器；`--host-config-snapshot disk|memory` 选择配置快照保存方式，规避该丢失。",
        "sources": [CHANGELOG],
        "attributes": {"area": "host-config", "flag": "--host-config-snapshot", "options": ["disk", "memory"], "size_limit_mib": 64},
        "target": "settings_managed",
        "relation": "integrates_with",
        "note": "快照方式影响主机配置加载完整性",
    },
    {
        "id": "gateway_hint_headers",
        "class": "Protocol",
        "label": "LLM 网关提示头：`x-claude-code-request-class`、`agent-type`、`prev-tool-durations`、`compaction`、`context-compacted`；`CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` 开启",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：LLM 网关可接收 `x-claude-code-request-class`、`x-claude-code-agent-type`、`x-claude-code-prev-tool-durations`、`x-claude-code-compaction` 与 `x-claude-code-context-compacted` 请求头；通过 `CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` 开启。",
        "sources": [CHANGELOG],
        "attributes": {"area": "gateway-headers", "env": "CLAUDE_CODE_GATEWAY_HINT_HEADERS", "headers": [
            "x-claude-code-request-class", "x-claude-code-agent-type",
            "x-claude-code-prev-tool-durations", "x-claude-code-compaction",
            "x-claude-code-context-compacted",
        ]},
        "target": "model_service_claude",
        "relation": "connects_via",
        "note": "提示头经由网关请求连接传递",
    },
    {
        "id": "mcp_disconnect_reconnect_giveup_notification",
        "class": "Capability",
        "label": "MCP 会话中断且自动重连放弃后通知用户，并指向 `/mcp`",
        "license_status": "changelog-derived",
        "summary": "官方 changelog：MCP 服务器在会话中途断开且自动重连放弃后，客户端发出通知并指向 `/mcp`；该状态区别于服务器尚未连接的初始 Pending 状态。",
        "sources": [CHANGELOG],
        "attributes": {"area": "mcp-connection", "notification_target": "/mcp"},
        "target": "mcp_connection_status",
        "relation": "integrates_with",
        "note": "放弃重连通知对应 MCP 连接状态分类",
    },
]


def main() -> None:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    inst = d["instances"]
    rel = d["relations"]
    ids = {i["id"] for i in inst}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}

    added_instances = 0
    added_relations = 0
    for item in NEW:
        target = item.pop("target")
        relation = item.pop("relation")
        note = item.pop("note")
        if item["id"] in ids:
            continue
        inst.append(item)
        ids.add(item["id"])
        added_instances += 1
        triple = (item["id"], relation, target)
        if triple not in triples:
            rel.append({
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": relation,
                "relation_label": relation,
                "target_id": target,
                "target_label": next((i["label"] for i in inst if i["id"] == target), target),
                "channel_or_note": note,
            })
            triples.add(triple)
            added_relations += 1

    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations} total_instances={len(inst)} total_relations={len(rel)}")


if __name__ == "__main__":
    main()
