#!/usr/bin/env python3
"""Phase 05 round 175: add verified Claude Code documentation concepts."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_targets = existing_ids

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
PERM_SOURCE = "https://code.claude.com/docs/en/permissions"
HOOK_SOURCE = "https://code.claude.com/docs/en/hooks"
MCP_SOURCE = "https://code.claude.com/docs/en/mcp-quickstart"
SUBAGENT_SOURCE = "https://code.claude.com/docs/en/subagents"

anchors = [
    "perm_rule_allow",
    "hook_matcher_field",
    "hook_pre_tool_use",
    "hook_post_tool_use",
    "doc_hook_common_handler_fields",
    "hook_decision_precedence",
    "mcp_cli_add",
    "mcp_protocol",
    "sa_agent_definition",
    "doc_subagent_model_alias_family_resolution",
]
missing = [a for a in anchors if a not in existing_targets]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

new_instances = [
    {
        "id": "doc_perm_network_path_read_approval",
        "class": "PermissionBoundary",
        "label": "Network paths：网络路径 Read 仍需审批的权限边界",
        "license_status": "official-doc-derived",
        "summary": "官方权限文档：网络路径上的 Read 调用不会被 Allow 规则预先批准；即使规则覆盖整个 Read 工具也不例外。PreToolUse Hook 返回 allow 同样不能跳过提示；Auto 模式下提示仍到达用户，分类器不替该读取作出放行决定。条目只记录公开审批边界，不收录路径解析内部算法。",
        "sources": [PERM_SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "permissions / Network paths",
            "topic": "network-path read approval boundary for permission rules, hooks and auto mode",
        },
    },
    {
        "id": "doc_hook_monitor_command_matcher",
        "class": "HookEvent",
        "label": "Match Monitor commands：Monitor 命令 Hook 匹配器语义",
        "license_status": "official-doc-derived",
        "summary": "官方 Hooks 文档：匹配器包含 Monitor（如 Bash|Monitor、.* 或空匹配器）时，Hook 收到 Monitor 调用自身输入，allow 与 updatedInput 生效。if 条件应命名 Monitor（例如 Monitor(tail *)），遵循 Bash 匹配规则；若 if 命名 Bash，Hook 仍收到 Monitor 输入，但 allow 与 updatedInput 不生效；Bash 匹配器只运行于 Bash 调用。",
        "sources": [HOOK_SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "hooks / Match Monitor commands",
            "topic": "Monitor command matcher and if-field tool-name semantics",
        },
    },
    {
        "id": "doc_hook_post_tool_use_classifier_context",
        "class": "HookEvent",
        "label": "classifierContext：PostToolUse 自动模式分类器结果注解",
        "license_status": "official-doc-derived",
        "summary": "官方 Hooks 文档：PostToolUse 的 hookSpecificOutput.classifierContext 向 Auto 模式分类器补充工具结果上下文说明。该字段只是结果注解与补充证据，本身不授予审批、不替代权限决策，也不改变 Hook 的 allow/deny/ask/defer 优先级。",
        "sources": [HOOK_SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "hooks / Annotate a result for the auto mode classifier",
            "topic": "PostToolUse classifierContext annotation for auto-mode classifier",
        },
    },
    {
        "id": "doc_hook_defer_tool_call_later_semantics",
        "class": "HookEvent",
        "label": "Defer a tool call for later：延迟工具调用决策语义",
        "license_status": "official-doc-derived",
        "summary": "官方 Hooks 文档：defer 决策把工具调用推迟到后续处理。交互式会话中该结果仅记录警告并被忽略；多个工具调用同时运行时，defer 同样带警告被忽略，工具回到普通权限流程继续执行。条目只记录公开决策行为与降级边界，不收录排队调度内部实现。",
        "sources": [HOOK_SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "hooks / Defer a tool call for later",
            "topic": "defer Hook decision semantics in interactive and concurrent tool-call flows",
        },
    },
    {
        "id": "doc_mcp_desktop_config_import_cli",
        "class": "Capability",
        "label": "claude mcp add-from-claude-desktop：从 Claude Desktop 配置导入 MCP 服务器",
        "license_status": "official-doc-derived",
        "summary": "官方 MCP Quickstart：CLI 提供 add-from-claude-desktop 入口，用于把 Claude Desktop 配置中的 MCP 服务器引入 Claude Code。该命令属于 CLI MCP 注册通道，与 claude.ai 账号连接器、项目级 .mcp.json 配置文件分属不同来源；条目不记录桌面配置中的服务器密钥或令牌。",
        "sources": [MCP_SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "mcp-quickstart / Claude Desktop configuration import",
            "topic": "CLI command importing MCP servers from Claude Desktop configuration",
        },
    },
    {
        "id": "doc_subagent_model_inherit_field",
        "class": "Capability",
        "label": "model: inherit：子代理模型继承字段",
        "license_status": "official-doc-derived",
        "summary": "官方子代理文档：子代理 model 字段取 inherit，或省略 model 字段时，跟随主会话模型；嵌套子代理则跟随派生它的子代理模型。该继承字段区别于显式模型别名、完整模型 ID 以及跨提供商家族别名解析；条目只记录公开字段语义与边界。",
        "sources": [SUBAGENT_SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "subagents / Choose a model",
            "topic": "subagent model inherit field for main-session and nested subagent model follow",
        },
    },
]

new_relations = [
    {
        "source_id": "doc_perm_network_path_read_approval",
        "relation": "constrained_by",
        "target_id": "perm_rule_allow",
        "channel_or_note": "Allow 整工具规则不能预先批准网络路径 Read；该边界挂接 Allow 规则锚点",
    },
    {
        "source_id": "doc_hook_monitor_command_matcher",
        "relation": "integrates_with",
        "target_id": "hook_matcher_field",
        "channel_or_note": "Monitor 命令匹配器挂接 Hook matcher 字段匹配层",
    },
    {
        "source_id": "doc_hook_monitor_command_matcher",
        "relation": "constrained_by",
        "target_id": "hook_pre_tool_use",
        "channel_or_note": "Monitor/Bash 调用匹配语义作用于工具执行前 Hook 事件",
    },
    {
        "source_id": "doc_hook_post_tool_use_classifier_context",
        "relation": "integrates_with",
        "target_id": "hook_post_tool_use",
        "channel_or_note": "classifierContext 挂接 PostToolUse 工具结果事件",
    },
    {
        "source_id": "doc_hook_post_tool_use_classifier_context",
        "relation": "integrates_with",
        "target_id": "doc_hook_common_handler_fields",
        "channel_or_note": "分类器上下文作为 Hook 处理器公开输出字段建模，不替代审批决策",
    },
    {
        "source_id": "doc_hook_defer_tool_call_later_semantics",
        "relation": "integrates_with",
        "target_id": "hook_decision_precedence",
        "channel_or_note": "defer 语义挂接 Hook 决策优先级记录",
    },
    {
        "source_id": "doc_hook_defer_tool_call_later_semantics",
        "relation": "constrained_by",
        "target_id": "hook_pre_tool_use",
        "channel_or_note": "延迟工具调用决策发生在工具执行前的 Hook 流程内",
    },
    {
        "source_id": "doc_mcp_desktop_config_import_cli",
        "relation": "integrates_with",
        "target_id": "mcp_cli_add",
        "channel_or_note": "桌面配置导入命令挂接 CLI MCP 注册命令组",
    },
    {
        "source_id": "doc_mcp_desktop_config_import_cli",
        "relation": "integrates_with",
        "target_id": "mcp_protocol",
        "channel_or_note": "导入后的服务器经 MCP 协议通道接入 Claude Code",
    },
    {
        "source_id": "doc_subagent_model_inherit_field",
        "relation": "integrates_with",
        "target_id": "sa_agent_definition",
        "channel_or_note": "model: inherit 作为子代理定义的公开字段挂接子代理定义锚点",
    },
    {
        "source_id": "doc_subagent_model_inherit_field",
        "relation": "integrates_with",
        "target_id": "doc_subagent_model_alias_family_resolution",
        "channel_or_note": "继承字段与模型别名/家族解析记录相邻，区分继承跟随与显式别名解析",
    },
]

for inst in new_instances:
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    if inst["label"] in existing_labels:
        raise SystemExit(f"duplicate instance label: {inst['label']}")
    instances.append(inst)

anchor_label = {i["id"]: i["label"] for i in instances}
for rel in new_relations:
    triple = (rel["source_id"], rel["relation"], rel["target_id"])
    if triple in existing_triples:
        continue
    if rel["target_id"] not in existing_targets:
        raise SystemExit(f"dangling relation target: {rel['target_id']}")
    relations.append(
        {
            "source_id": rel["source_id"],
            "source_label": anchor_label[rel["source_id"]],
            "relation": rel["relation"],
            "relation_label": rel["relation"],
            "target_id": rel["target_id"],
            "target_label": anchor_label[rel["target_id"]],
            "channel_or_note": rel["channel_or_note"],
        }
    )

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(
    f"added {len(new_instances)} instances, {len(new_relations)} relations; "
    f"total {len(instances)} instances, {len(relations)} relations"
)
