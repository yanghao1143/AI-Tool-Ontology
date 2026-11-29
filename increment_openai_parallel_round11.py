#!/usr/bin/env python3
"""OpenAI Agents SDK parallel ontology increment — round 11.

Only official public OpenAI sources are referenced. TBox classes, relation
signatures and existing boundaries are not changed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

RESULTS_URL = "https://openai.github.io/openai-agents-python/results/"
TRANSPORT_URL = "https://openai.github.io/openai-agents-python/realtime/transport/"
AGENTS_HOME = "https://openai.github.io/openai-agents-python/"
TOOLS_URL = "https://openai.github.io/openai-agents-python/tools/"
REALTIME_GUIDE = "https://openai.github.io/openai-agents-python/realtime/guide/"

NEW_INSTANCES = [
    {
        "id": "cap_openai_agents_results",
        "class": "Capability",
        "label": "Agents SDK · Results（运行结果、回放项与中断状态）",
        "license_status": "apache-2.0-verify-package-metadata",
        "permissions": "RunResult / RunResultStreaming 的输出类型、中断状态与回放字段以 Agents SDK Python 官方文档为准。",
        "summary": "Runner.run 与 run_sync 返回 RunResult，run_streamed 返回 RunResultStreaming；二者继承 RunResultBase，暴露 final_output、new_items、last_agent、raw_responses、to_state() 等共享表面，流式结果另提供 stream_events、current_agent、is_complete 与 cancel；new_items 携带代理、工具、移交与审批元数据，interruptions 保存待审批与可恢复快照。",
        "sources": [RESULTS_URL, AGENTS_HOME],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI Agents SDK",
            "result_types": ["RunResult", "RunResultStreaming", "RunResultBase"],
            "surfaces": [
                "final_output",
                "new_items",
                "last_agent",
                "raw_responses",
                "to_state",
                "interruptions",
                "to_input_list",
            ],
        },
    },
    {
        "id": "proto_openai_realtime_transport",
        "class": "Protocol",
        "label": "Realtime Agent 传输通道（服务端 WebSocket / SIP attach，WebRTC 边界）",
        "license_status": "proprietary-cloud-api-surface",
        "permissions": "传输拓扑、端点覆盖、呼叫接入与 WebRTC 适用范围以 Realtime API 与 Agents SDK Python 官方文档为准；凭证与配额不记录在本体中。",
        "summary": "Python Agents SDK 的默认实时路径由 RealtimeRunner 管理服务端 WebSocket 会话；电话语音接入经 SIP attach，由 call_id 绑定既有实时呼叫，并由 incoming-call webhook 触发接入；浏览器 WebRTC 属于 Realtime API 独立客户端主题，Python SDK 不提供 RTCPeerConnection 抽象或现成浏览器示例。",
        "sources": [TRANSPORT_URL, REALTIME_GUIDE],
        "attributes": {
            "region": "international",
            "transport": ["server-side WebSocket", "SIP attach"],
            "boundary": "Browser WebRTC is outside the Python Agents SDK transport scope.",
        },
    },
    {
        "id": "tool_openai_tool_search",
        "class": "Tool",
        "label": "Responses Tool Search（按需检索并加载工具目录）",
        "license_status": "official-hosted-api-tool",
        "permissions": "可检索工具范围、返回数量与模型/平台支持以 Responses API 与 Agents SDK 官方文档为准。",
        "summary": "工具目录较大时，模型发起工具检索请求，匹配工具按需加载；Results 层以 ToolSearchCallItem 记录检索请求、ToolSearchOutputItem 记录加载结果，并与 Function Calling 及 MCP 工具目录衔接。",
        "sources": [RESULTS_URL, TOOLS_URL],
        "attributes": {
            "hosted_by": "OpenAI Responses API",
            "tool_type": "tool search",
        },
    },
]

NEW_RELATIONS = [
    ("product_openai_agents_sdk", "exposes", "cap_openai_agents_results"),
    ("cap_openai_agents_results", "integrates_with", "agent_sdk_openai_runner"),
    ("product_openai_agents_sdk", "connects_via", "proto_openai_realtime_transport"),
    ("cap_openai_realtime_agents", "integrates_with", "proto_openai_realtime_transport"),
    ("product_openai_agents_sdk", "exposes", "tool_openai_tool_search"),
    ("tool_openai_tool_search", "integrates_with", "cap_openai_function_tools"),
    ("api_openai_responses", "exposes", "tool_openai_tool_search"),
]

RELATION_LABELS = {
    "instance_of": "归类为",
    "implements": "实现",
    "depends_on": "依赖",
    "integrates_with": "集成",
    "exposes": "提供能力",
    "delegates_to": "委派",
    "connects_via": "经由协议连通",
    "constrained_by": "受边界约束",
    "bundles": "捆绑",
    "communicates_with": "通信",
    "offers": "提供",
    "serves_backend_for": "作为后端服务于",
    "exposes_surface": "暴露接入面",
    "documented_by": "由公开文档说明",
}


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    by_id = {item["id"]: item for item in instances}
    existing_triples = {
        (r["source_id"], r["relation"], r["target_id"]) for r in relations
    }

    added_instances = 0
    for instance in NEW_INSTANCES:
        if instance["id"] in by_id:
            raise SystemExit(f"Duplicate instance id: {instance['id']}")
        if any(item["label"] == instance["label"] for item in instances):
            raise SystemExit(f"Duplicate instance label: {instance['label']}")
        instances.append(instance)
        by_id[instance["id"]] = instance
        added_instances += 1

    added_relations = 0
    for source, relation, target in NEW_RELATIONS:
        if source not in by_id or target not in by_id:
            raise SystemExit(f"Missing endpoint: {source} -> {target}")
        triple = (source, relation, target)
        if triple in existing_triples:
            continue
        if relation not in RELATION_LABELS:
            raise SystemExit(f"Relation outside TBox whitelist: {relation}")
        relations.append(
            {
                "source_id": source,
                "source_label": by_id[source]["label"],
                "relation": relation,
                "relation_label": RELATION_LABELS[relation],
                "target_id": target,
                "target_label": by_id[target]["label"],
                "channel_or_note": "",
            }
        )
        existing_triples.add(triple)
        added_relations += 1

    ONTOLOGY.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
