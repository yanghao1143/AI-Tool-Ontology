#!/usr/bin/env python3
"""Phase 30 round 56: add verified Agent SDK Python reference types and removed TypeScript V2 session API after disk dedup."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

PYTHON_REF = "https://code.claude.com/docs/en/agent-sdk/python.md"
TS_V2_REF = "https://code.claude.com/docs/en/agent-sdk/typescript-v2-preview.md"

instances = [
    {
        "id": "doc_sdk_python_sdk_mcp_tool_return_type",
        "class": "AgentSDK",
        "label": "SdkMcpTool[Any]: Python @tool decorator return type for typed custom MCP tools",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 Python Agent SDK 参考类型；仅记录类型用途与边界，不记录内部实现。",
        "summary": "Python Agent SDK 的 @tool 装饰器返回 SdkMcpTool[Any]，用于把带类型输入 schema 的自定义工具包装为 SDK/MCP 工具；该类型依附于公开工具定义入口，不代表工具本身已注册。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK custom-tool decorator return type", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_system_prompt_preset",
        "class": "AgentSDK",
        "label": "SystemPromptPreset: ClaudeAgentOptions system_prompt preset selection type",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 配置参考类型；默认提示词选择边界以官方参考页为准。",
        "summary": "SystemPromptPreset 是 ClaudeAgentOptions.system_prompt 的预设系统提示选择类型，用于在 SDK 配置中选择官方预设；本条只记录公开配置类型，不推断预设文本或内部渲染逻辑。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK system prompt preset option type", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_system_prompt_custom",
        "class": "AgentSDK",
        "label": "SystemPromptCustom: explicit custom system prompt option type",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 配置参考类型；自定义提示词内容由调用方提供。",
        "summary": "SystemPromptCustom 表示 ClaudeAgentOptions.system_prompt 的显式自定义系统提示类型，与预设类型并列；本条只记录选项类型，不记录提示词合并顺序或模板内部实现。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK custom system prompt option type", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_system_prompt_file",
        "class": "AgentSDK",
        "label": "SystemPromptFile: file-backed system prompt option type",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 配置参考类型；文件路径与读取规则以官方参考页为准。",
        "summary": "SystemPromptFile 是 ClaudeAgentOptions.system_prompt 的文件承载系统提示类型，用于从文件提供系统提示；本条只记录公开选项类型，不推断文件加载、缓存或覆盖规则。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK file-backed system prompt option type", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_tools_preset",
        "class": "AgentSDK",
        "label": "ToolsPreset: preset built-in tool configuration TypedDict for ClaudeAgentOptions.tools",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 配置参考类型；内置工具集合与预设名称以官方参考页为准。",
        "summary": "ToolsPreset 是 ClaudeAgentOptions.tools 使用的预设内置工具配置 TypedDict，用于选择 SDK 默认工具集合；本条只记录公开配置类型，不推断工具启用策略或权限审批内部实现。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK preset tool configuration type", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_tool_permission_context",
        "class": "PermissionBoundary",
        "label": "ToolPermissionContext: callback context passed to Python can_use_tool permission handler",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 权限回调上下文；回调收到的工具调用上下文字段以官方参考页为准。",
        "summary": "ToolPermissionContext 传给 Python can_use_tool 权限回调，承载工具调用标识、子代理标识、阻断路径、决策原因等上下文；本条只记录公开回调上下文边界，不记录权限判定内部算法。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK tool permission callback context", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_permission_result",
        "class": "PermissionBoundary",
        "label": "PermissionResult: union result returned by Python tool permission callback",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 权限回调结果联合类型；允许或拒绝结果由回调显式返回。",
        "summary": "PermissionResult 是 Python 工具权限回调返回结果的联合类型，覆盖允许与拒绝两类结果；本条只记录公开结果类型，不替代权限规则、模式或托管策略。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK permission callback result union", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_permission_result_allow",
        "class": "PermissionBoundary",
        "label": "PermissionResultAllow: allow callback result with optional updated tool input",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 权限允许结果；允许后的工具输入改写范围以官方参考页为准。",
        "summary": "PermissionResultAllow 表示权限回调允许工具调用，可附带更新后的工具输入；本条只记录公开允许结果类型，不记录输入改写后的校验或审批流程内部实现。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK permission allow result", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_permission_result_deny",
        "class": "PermissionBoundary",
        "label": "PermissionResultDeny: deny callback result with message and optional interrupt flag",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 权限拒绝结果；拒绝消息与中断标志以官方参考页为准。",
        "summary": "PermissionResultDeny 表示权限回调拒绝工具调用，可携带拒绝消息与可选中断标志；本条只记录公开拒绝结果类型，不绕过托管权限规则或组织策略。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK permission deny result", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_permission_update",
        "class": "PermissionBoundary",
        "label": "PermissionUpdate: programmatic permission rule, mode, directory or destination update configuration",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 程序化权限更新配置；更新类型、规则与目标位置以官方参考页为准。",
        "summary": "PermissionUpdate 描述程序化权限更新操作，可覆盖规则增删替换、模式、目录与目标设置位置；本条只记录公开配置类型，不记录规则合并、持久化或安全校验内部实现。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK programmatic permission update", "language": "Python"},
    },
    {
        "id": "doc_sdk_python_permission_rule_value",
        "class": "PermissionBoundary",
        "label": "PermissionRuleValue: tool-name rule content carried by a permission update",
        "license_status": "official-public-docs-derived",
        "permissions": "公开 SDK 权限规则值；工具名与规则内容以官方参考页为准。",
        "summary": "PermissionRuleValue 是权限更新携带的单条规则值，包含工具名与可选规则内容；本条只记录公开规则值结构，不推断规则匹配顺序、通配符解析或缓存行为。",
        "sources": [PYTHON_REF],
        "attributes": {"concept": "Python SDK permission rule value", "language": "Python"},
    },
    {
        "id": "doc_sdk_ts_v2_create_session",
        "class": "AgentSDK",
        "label": "unstable_v2_createSession(): TypeScript V2 session API creates a multi-turn SDKSession",
        "license_status": "official-public-docs-derived",
        "permissions": "公开已移除 V2 预览 API 参考；不稳定 API 名称与签名以官方参考页为准。",
        "summary": "unstable_v2_createSession() 创建用于多轮对话的 TypeScript V2 SDKSession；该 V2 会话 API 不支持全部 V1 功能，本条只记录公开方法用途与边界，不记录内部会话进程实现。",
        "sources": [TS_V2_REF],
        "attributes": {"concept": "TypeScript V2 session creation method", "language": "TypeScript", "status": "removed-preview-api"},
    },
    {
        "id": "doc_sdk_ts_v2_resume_session",
        "class": "AgentSDK",
        "label": "unstable_v2_resumeSession(): TypeScript V2 resumes an existing session by ID",
        "license_status": "official-public-docs-derived",
        "permissions": "公开已移除 V2 预览 API 参考；会话 ID 与选项以官方参考页为准。",
        "summary": "unstable_v2_resumeSession() 按会话 ID 恢复既有 TypeScript V2 会话；该方法属于已移除预览 API，本条只记录公开恢复入口，不记录 transcript 存储、状态还原或缓存内部实现。",
        "sources": [TS_V2_REF],
        "attributes": {"concept": "TypeScript V2 session resume method", "language": "TypeScript", "status": "removed-preview-api"},
    },
    {
        "id": "doc_sdk_ts_v2_prompt",
        "class": "AgentSDK",
        "label": "unstable_v2_prompt(): TypeScript V2 one-shot convenience query function",
        "license_status": "official-public-docs-derived",
        "permissions": "公开已移除 V2 预览 API 参考；一次性查询结果消息以官方参考页为准。",
        "summary": "unstable_v2_prompt() 是 TypeScript V2 单轮查询便捷函数，用于不需要保持会话的一次性提示；本条只记录公开方法用途，不记录流式响应、消息类型或后台任务内部实现。",
        "sources": [TS_V2_REF],
        "attributes": {"concept": "TypeScript V2 one-shot prompt method", "language": "TypeScript", "status": "removed-preview-api"},
    },
    {
        "id": "doc_sdk_ts_v2_sdk_session",
        "class": "AgentSDK",
        "label": "SDKSession V2 interface: sessionId, send(), stream() and close() lifecycle methods",
        "license_status": "official-public-docs-derived",
        "permissions": "公开已移除 V2 预览 API 接口；接口字段与方法签名以官方参考页为准。",
        "summary": "SDKSession 是 TypeScript V2 会话接口，暴露只读 sessionId、send()、stream() 与 close() 生命周期方法；本条只记录公开接口边界，不记录会话生命周期进程、消息队列或清理内部实现。",
        "sources": [TS_V2_REF],
        "attributes": {"concept": "TypeScript V2 SDKSession interface", "language": "TypeScript", "status": "removed-preview-api"},
    },
]

relations = [
    ("doc_sdk_python_sdk_mcp_tool_return_type", "integrates_with", "doc_sdk_custom_tool_definition_four_parts", "Python SDK MCP tool return type mounts on the existing custom-tool definition anchor."),
    ("doc_sdk_python_system_prompt_preset", "integrates_with", "doc_sdk_config_options_object_session", "SystemPromptPreset mounts on the existing Agent SDK options configuration anchor."),
    ("doc_sdk_python_system_prompt_custom", "integrates_with", "doc_sdk_config_options_object_session", "SystemPromptCustom mounts on the existing Agent SDK options configuration anchor."),
    ("doc_sdk_python_system_prompt_file", "integrates_with", "doc_sdk_config_options_object_session", "SystemPromptFile mounts on the existing Agent SDK options configuration anchor."),
    ("doc_sdk_python_tools_preset", "integrates_with", "doc_sdk_config_options_object_session", "ToolsPreset mounts on the existing Agent SDK options configuration anchor."),
    ("doc_sdk_python_tool_permission_context", "integrates_with", "agent_sdk_python", "Python permission callback context belongs with the existing Python Agent SDK anchor."),
    ("doc_sdk_python_permission_result", "integrates_with", "agent_sdk_python", "Python permission callback result union belongs with the existing Python Agent SDK anchor."),
    ("doc_sdk_python_permission_result_allow", "integrates_with", "agent_sdk_python", "Python allow result type belongs with the existing Python Agent SDK anchor."),
    ("doc_sdk_python_permission_result_deny", "integrates_with", "agent_sdk_python", "Python deny result type belongs with the existing Python Agent SDK anchor."),
    ("doc_sdk_python_permission_update", "integrates_with", "agent_sdk_python", "Python programmatic permission update belongs with the existing Python Agent SDK anchor."),
    ("doc_sdk_python_permission_rule_value", "integrates_with", "agent_sdk_python", "Python permission rule value belongs with the existing Python Agent SDK anchor."),
    ("doc_sdk_ts_v2_create_session", "integrates_with", "agent_sdk_typescript", "V2 createSession method mounts on the existing TypeScript Agent SDK anchor."),
    ("doc_sdk_ts_v2_resume_session", "integrates_with", "session_resume", "V2 resumeSession method attaches to the existing session resume lifecycle anchor."),
    ("doc_sdk_ts_v2_prompt", "integrates_with", "doc_sdk_single_shot_query_call_mode", "V2 one-shot prompt method attaches to the existing single-shot query mode anchor."),
    ("doc_sdk_ts_v2_sdk_session", "integrates_with", "agent_sdk_typescript", "V2 SDKSession interface mounts on the existing TypeScript Agent SDK anchor."),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_ids = {item["id"] for item in data["instances"]}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    instance_by_id = {item["id"]: item for item in data["instances"]}

    add_instances = [item for item in instances if item["id"] not in existing_ids]
    skipped_instances = len(instances) - len(add_instances)

    add_relations = []
    skipped_relations = 0
    for source, relation, target, note in relations:
        triple = (source, relation, target)
        if triple in existing_rel or source not in instance_by_id or target not in instance_by_id:
            skipped_relations += 1
            continue
        add_relations.append({
            "source_id": source,
            "source_label": instance_by_id[source]["label"],
            "relation": relation,
            "relation_label": relation,
            "target_id": target,
            "target_label": instance_by_id[target]["label"],
            "channel_or_note": note,
        })

    # Controlled class mount edges, deduped against existing triples.
    class_labels = {item["class"]: item["class"] for item in data["instances"]}
    for item in add_instances:
        mount = (f"class:{item['class']}", "instance_of", item["id"])
        if mount not in existing_rel:
            add_relations.append({
                "source_id": mount[0],
                "source_label": class_labels[item["class"]],
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": item["id"],
                "target_label": item["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })

    data["instances"].extend(add_instances)
    data["relations"].extend(add_relations)
    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(add_instances)} skipped_instances={skipped_instances}; added relations={len(add_relations)} skipped_relations={skipped_relations}")


if __name__ == "__main__":
    main()
