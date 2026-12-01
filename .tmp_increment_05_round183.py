#!/usr/bin/env python3
"""Phase 05 round 183: controlled ABox increment against the latest disk JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

DOC_USER_INPUT = "https://code.claude.com/docs/en/agent-sdk/user-input.md"
DOC_OBSERVABILITY = "https://code.claude.com/docs/en/agent-sdk/observability.md"

instances = [
    {
        "id": "doc_sdk_otel_enhanced_trace_beta_gate",
        "class": "Capability",
        "label": "`CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`: enhanced trace beta switch alongside `OTEL_TRACES_EXPORTER`",
        "license_status": "official-public-docs-derived",
        "permissions": "公开观测配置开关；只记录环境变量入口与信号边界，不记录采集后端、保留策略或未公开 span 内部实现。",
        "summary": (
            "官方 Agent SDK Observability 文档：traces 处于 beta；`OTEL_TRACES_EXPORTER` 选择 trace 导出器，"
            "`CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` 同时作为增强 trace 的 beta 开关。metrics 与 log events 不需要该 beta 开关。"
            "边界：本条只记录公开环境变量及其与 traces 信号的关系，不收录 collector 实现、后端留存、鉴权或文档未列出的内部遥测结构。"
        ),
        "sources": [DOC_OBSERVABILITY, "https://code.claude.com/docs/en/env-vars.md"],
        "attributes": {
            "origin": "official-public-docs",
            "signal": "traces",
            "beta": True,
            "paired_exporter": "OTEL_TRACES_EXPORTER",
            "boundary_note": "公开配置约定；不包含后端采集实现、未公开算法、密钥常量或绕过步骤。",
        },
    },
    {
        "id": "doc_sdk_ask_user_host_question_scope",
        "class": "PermissionBoundary",
        "label": "AskUserQuestion host-application scope: questions and options come from Claude; the host cannot add its own flow questions",
        "license_status": "official-public-docs-derived",
        "permissions": "宿主应用只展示 Claude 生成的问题与选项并回传选择；应用自身的问题应在独立应用逻辑中处理。",
        "summary": (
            "官方 SDK user-input 文档：Claude 生成澄清问题和选项，宿主应用负责呈现并返回用户选择；宿主不能把自己的问题加入 AskUserQuestion 流程，"
            "自有问题需在应用逻辑中单独处理。本条记录问题来源与宿主职责边界，不记录问题渲染、审批队列或权限判定内部实现。"
        ),
        "sources": [DOC_USER_INPUT],
        "attributes": {
            "origin": "official-public-docs",
            "tool": "AskUserQuestion",
            "boundary_note": "宿主应用不得向该工具流程注入自有问题；不替代独立应用对话框。",
        },
    },
    {
        "id": "doc_sdk_user_input_pending_callback_defer_boundary",
        "class": "PermissionBoundary",
        "label": "canUseTool callback pending indefinitely: a slow approval may defer through a PreToolUse hook and resume from the persisted session",
        "license_status": "official-public-docs-derived",
        "permissions": "回调未返回前执行保持暂停；长等待场景使用 PreToolUse defer 决策退出进程，并从已持久化会话恢复。",
        "summary": (
            "官方 SDK user-input 文档：`canUseTool` 回调可以无限期处于 pending，执行直到回调返回才继续。"
            "若用户响应可能超过进程可运行时长，应改用 PreToolUse hook 的 `defer` 决策，而不是在回调中等待，使进程可以退出并稍后从持久化会话恢复。"
            "边界：记录公开 hook 决策与会话恢复契约；不收录内部排队结构、审批状态存储，也不构成绕过权限规则的步骤。"
        ),
        "sources": [DOC_USER_INPUT],
        "attributes": {
            "origin": "official-public-docs",
            "callback": "canUseTool",
            "hook_decision": "defer",
            "boundary_note": "公开暂停/恢复边界；权限规则仍由既有权限流程和 hook 决策优先级约束。",
        },
    },
    {
        "id": "doc_sdk_suppress_always_allow_rule_hint",
        "class": "PermissionBoundary",
        "label": "`suppressAlwaysAllowRule: true`: TypeScript callback option suppresses the always-allow choice; Python context does not carry the hint",
        "license_status": "official-public-docs-derived",
        "permissions": "TypeScript Agent SDK v0.3.268 及以上：回调选项带 `suppressAlwaysAllowRule: true` 时跳过始终允许选择；Python context 不携带该提示。",
        "summary": (
            "官方 SDK user-input 文档：当 PermissionUpdate suggestions 的 TypeScript 请求选项携带 `suppressAlwaysAllowRule: true` 时，"
            "宿主应跳过 always-allow 选择；该提示要求 Agent SDK v0.3.268 或更新版本，Python `context` 不携带此字段。"
            "本条只记录公开 SDK 选项与语言/版本边界，不记录规则持久化、本地设置写入或分类器内部实现。"
        ),
        "sources": [DOC_USER_INPUT],
        "attributes": {
            "origin": "official-public-docs",
            "language": "TypeScript",
            "minimum_sdk_version": "v0.3.268",
            "python_context_carries_hint": False,
            "related_update": "PermissionUpdate suggestions / localSettings destination",
        },
    },
    {
        "id": "doc_sdk_ask_user_subagent_and_count_limit_boundary",
        "class": "PermissionBoundary",
        "label": "AskUserQuestion limitation: unavailable in Agent-tool subagents; one call supports 1–4 questions, each with 2–4 options",
        "license_status": "official-public-docs-derived",
        "permissions": "澄清提问工具当前不可用于 Agent 工具派出的子代理；单次调用限制问题数与选项数。",
        "summary": (
            "官方 SDK user-input 文档 Limitations：AskUserQuestion 当前不可用于经 Agent 工具生成的子代理；每次调用支持 1–4 个问题，"
            "每个问题带 2–4 个选项。本条记录公开可用性与数量约束；多选、选项预览、自由文本答案的存储和渲染不在本条展开。"
        ),
        "sources": [DOC_USER_INPUT],
        "attributes": {
            "origin": "official-public-docs",
            "tool": "AskUserQuestion",
            "question_count_range": "1–4",
            "option_count_range": "2–4",
            "subagent_available": False,
        },
    },
]

relations_spec = [
    # 1. Beta gate capability.
    ("instance_of", "class:Capability", "Capability", "doc_sdk_otel_enhanced_trace_beta_gate", "class instance relation"),
    ("depends_on", "doc_sdk_otel_enhanced_trace_beta_gate", "doc_sdk_otel_enhanced_trace_beta_gate", "otel_traces_exporter_var", "Beta trace gate accompanies the traces exporter selector."),
    ("integrates_with", "doc_sdk_otel_enhanced_trace_beta_gate", "doc_sdk_otel_enhanced_trace_beta_gate", "doc_otel_per_call_env_options", "Configured through Agent SDK per-call / process environment options."),
    # 2. Host question scope.
    ("instance_of", "class:PermissionBoundary", "PermissionBoundary", "doc_sdk_ask_user_host_question_scope", "class instance relation"),
    ("integrates_with", "doc_sdk_ask_user_host_question_scope", "doc_sdk_ask_user_host_question_scope", "doc_sdk_user_input_page", "Official SDK approval and clarifying-question documentation anchor."),
    ("depends_on", "doc_sdk_ask_user_host_question_scope", "doc_sdk_ask_user_host_question_scope", "tool_ask_user_question", "Scope boundary applies to the AskUserQuestion tool flow."),
    # 3. Pending callback defer boundary.
    ("instance_of", "class:PermissionBoundary", "PermissionBoundary", "doc_sdk_user_input_pending_callback_defer_boundary", "class instance relation"),
    ("integrates_with", "doc_sdk_user_input_pending_callback_defer_boundary", "doc_sdk_user_input_pending_callback_defer_boundary", "doc_sdk_user_input_page", "Official SDK approval and clarifying-question documentation anchor."),
    ("depends_on", "doc_sdk_user_input_pending_callback_defer_boundary", "doc_sdk_user_input_pending_callback_defer_boundary", "hook_pre_tool_use", "Long-wait defer decision is handled through the PreToolUse hook contract."),
    # 4. Suppress always-allow hint.
    ("instance_of", "class:PermissionBoundary", "PermissionBoundary", "doc_sdk_suppress_always_allow_rule_hint", "class instance relation"),
    ("integrates_with", "doc_sdk_suppress_always_allow_rule_hint", "doc_sdk_suppress_always_allow_rule_hint", "doc_sdk_user_input_page", "Official SDK approval callback documentation anchor."),
    ("depends_on", "doc_sdk_suppress_always_allow_rule_hint", "doc_sdk_suppress_always_allow_rule_hint", "doc_sdk_python_permission_update", "Hint sits beside PermissionUpdate suggestion / destination handling."),
    # 5. Subagent and count limit boundary.
    ("instance_of", "class:PermissionBoundary", "PermissionBoundary", "doc_sdk_ask_user_subagent_and_count_limit_boundary", "class instance relation"),
    ("integrates_with", "doc_sdk_ask_user_subagent_and_count_limit_boundary", "doc_sdk_ask_user_subagent_and_count_limit_boundary", "doc_sdk_user_input_page", "Official SDK approval and clarifying-question documentation anchor."),
    ("depends_on", "doc_sdk_ask_user_subagent_and_count_limit_boundary", "doc_sdk_ask_user_subagent_and_count_limit_boundary", "tool_ask_user_question", "Availability and count limits apply to the AskUserQuestion tool flow."),
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_by_id = {item["id"]: item for item in ontology["instances"]}
    labels = {item["id"]: item["label"] for item in ontology["instances"]}
    existing = {(r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]}

    added_instances = 0
    added_relations: list[tuple[str, str, str]] = []

    for new_instance in instances:
        if new_instance["id"] in existing_by_id:
            print(f"duplicate instance skipped: {new_instance['id']}")
            continue
        existing_by_id[new_instance["id"]] = new_instance
        ontology["instances"].append(new_instance)
        labels[new_instance["id"]] = new_instance["label"]
        added_instances += 1

    for relation, source_id, _source_class, target_id, note in relations_spec:
        # The third slot above keeps the instance's own class label for instance_of;
        # resolve source/target labels from disk for every other relation.
        if relation == "instance_of":
            resolved_source = source_id
            resolved_source_label = labels.get(source_id, source_id)
            resolved_target = target_id
            resolved_target_label = labels.get(target_id, target_id)
        else:
            resolved_source = source_id
            resolved_source_label = labels.get(source_id, source_id)
            resolved_target = target_id
            resolved_target_label = labels.get(target_id, target_id)

        key = (resolved_source, relation, resolved_target)
        if key in existing:
            print(f"duplicate relation skipped: {key}")
            continue

        ontology["relations"].append(
            {
                "source_id": resolved_source,
                "source_label": resolved_source_label,
                "relation": relation,
                "relation_label": relation.replace("_", " "),
                "target_id": resolved_target,
                "target_label": resolved_target_label,
                "channel_or_note": note,
            }
        )
        existing.add(key)
        added_relations.append(key)

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(
        f"instances={len(instances)} relations={len(ontology['relations'])} "
        f"added_instances={added_instances} added_relations={len(added_relations)}"
    )


if __name__ == "__main__":
    main()
