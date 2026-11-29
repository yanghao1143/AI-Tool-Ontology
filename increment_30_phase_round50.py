#!/usr/bin/env python3
"""30-minute phase round 50: merge verified official agent-loop, advisor and agent-view entries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_AGENT_LOOP = "https://code.claude.com/docs/en/agent-sdk/agent-loop"
DOC_ADVISOR = "https://code.claude.com/docs/en/advisor"
DOC_AGENT_VIEW = "https://code.claude.com/docs/en/agent-view"

instances = [
    {
        "id": "doc_sdk_system_message_subtypes_init_compact_worker_info",
        "class": "AgentSDK",
        "label": "SDK SystemMessage subtypes：init、compact_boundary、informational 与 worker_shutting_down",
        "license_status": "official-public-documentation",
        "permissions": "公开 Agent SDK 消息阶段语义；不代表 SDK 源码开放或内部实现可追溯。",
        "summary": "官方 agent-loop 文档：SystemMessage 生命周期细分中，init 携带会话元数据；compact_boundary 在压缩后出现；informational 是普通文本状态横幅；worker_shutting_down 表示宿主正在退出或 Remote Control 已断开。本条只记录公开消息阶段边界，不收录内部队列、进程调度或未发布事件。",
        "sources": [DOC_AGENT_LOOP],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "system-message-subtypes",
            "subtypes": ["init", "compact_boundary", "informational", "worker_shutting_down"],
        },
    },
    {
        "id": "doc_advisor_subagent_inherits_configured_pairing",
        "class": "Capability",
        "label": "Advisor 子代理继承已配置 advisor，并按自身模型通过同一配对校验",
        "license_status": "official-public-documentation",
        "permissions": "公开 advisor 配对规则；提供者、网关与不支持模型的限制以既有 advisor 可用性条目为准。",
        "summary": "官方 advisor 文档：子代理继承已配置的 advisor，并针对自己的模型执行同一配对校验。本条记录继承配置与配对边界；不推断 advisor 调用频率、服务端路由或未公开评分算法。",
        "sources": [DOC_ADVISOR],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "advisor-subagent-pairing-inheritance",
            "boundary": "记录公开继承关系与配对校验；不含内部模型排序实现。",
        },
    },
    {
        "id": "doc_agent_view_background_session_kind_vs_interactive",
        "class": "Session",
        "label": "Agent-view 后台会话类型：background job attached/unattended，直接 claude 会话为 interactive",
        "license_status": "official-public-documentation",
        "permissions": "公开会话类型状态；具体后台进程、存储与脚本读取边界以 agent-view 官方文档为准。",
        "summary": "官方 agent-view 文档：agent view 列表中的每个会话都按后台会话处理，无论当前是否附着；/status 在该会话中显示 background job · attached 或 background job · unattended。直接运行 claude 启动的会话绑定原终端，除非发送到后台，否则状态为 interactive。",
        "sources": [DOC_AGENT_VIEW],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "agent-view-session-kind",
            "states": ["background job · attached", "background job · unattended", "interactive"],
        },
    },
    {
        "id": "doc_agent_view_respawn_restart_saved_conversation",
        "class": "Tool",
        "label": "claude respawn：重启运行或停止的后台会话；保留对话，--all 重启全部运行中会话",
        "license_status": "official-public-documentation",
        "permissions": "公开 Shell 命令行为；监督进程内部状态、重启调度与退出原因不建模。",
        "summary": "官方 agent-view Shell 参考：claude respawn 重启运行中或已停止的后台会话，例如切换到更新后的 Claude Code 二进制；保存过对话的会话会恢复该对话。claude respawn --all 一次性重启全部运行中会话。本条只记录公开命令与恢复行为边界。",
        "sources": [DOC_AGENT_VIEW],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "agent-view-respawn",
            "command": "claude respawn",
            "all_flag": "--all",
        },
    },
]

relations = [
    {
        "source_id": "doc_sdk_agent_loop_message_types",
        "source_label": "SDK agent loop message types（System/Assistant/User/Stream/Result）",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_system_message_subtypes_init_compact_worker_info",
        "target_label": "SDK SystemMessage subtypes：init、compact_boundary、informational 与 worker_shutting_down",
        "channel_or_note": "消息类型锚点挂载 SystemMessage 子类型公开语义条目。",
    },
    {
        "source_id": "doc_advisor_model_pairing",
        "source_label": "Advisor common main/advisor model pairings",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_advisor_subagent_inherits_configured_pairing",
        "target_label": "Advisor 子代理继承已配置 advisor，并按自身模型通过同一配对校验",
        "channel_or_note": "主模型/advisor 配对锚点挂载子代理继承与配对校验条目。",
    },
    {
        "source_id": "doc_agent_view_attach_session",
        "source_label": "Agent view 附着到会话（Attach to a session）",
        "relation": "depends_on",
        "relation_label": "依赖",
        "target_id": "doc_agent_view_background_session_kind_vs_interactive",
        "target_label": "Agent-view 后台会话类型：background job attached/unattended，直接 claude 会话为 interactive",
        "channel_or_note": "附着会话条目依赖后台会话与 interactive 会话类型公开边界。",
    },
    {
        "source_id": "cli_cmd_respawn",
        "source_label": "claude respawn 重启后台会话",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_agent_view_respawn_restart_saved_conversation",
        "target_label": "claude respawn：重启运行或停止的后台会话；保留对话，--all 重启全部运行中会话",
        "channel_or_note": "既有 respawn 命令锚点挂载保存对话恢复与 --all 公开行为条目。",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_instances = {item["id"]: item for item in ontology["instances"]}
    existing_labels = {item["label"].lower() for item in ontology["instances"]}
    existing_relations = {
        (rel["source_id"], rel["relation"], rel["target_id"]): rel
        for rel in ontology["relations"]
    }

    added_instances = 0
    for item in instances:
        if item["id"] in existing_instances or item["label"].lower() in existing_labels:
            continue
        ontology["instances"].append(item)
        existing_instances[item["id"]] = item
        existing_labels.add(item["label"].lower())
        added_instances += 1

    added_relations = 0
    for rel in relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in existing_relations:
            continue
        source = existing_instances.get(rel["source_id"])
        target = existing_instances.get(rel["target_id"])
        if source is None or target is None:
            raise SystemExit(f"Relation endpoint missing: {key}")
        rel = dict(rel)
        rel.setdefault("source_label", source["label"])
        rel.setdefault("target_label", target["label"])
        ontology["relations"].append(rel)
        existing_relations[key] = rel
        added_relations += 1

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
