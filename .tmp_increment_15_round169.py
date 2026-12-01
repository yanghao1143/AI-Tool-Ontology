#!/usr/bin/env python3
"""Round 169 phase-15 ABox increment: dedupe against fresh disk JSON, then add
only official Agent SDK subagent documentation-derived concepts with closed relations."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
SDK_SUBAGENTS_DOC = "https://code.claude.com/docs/en/agent-sdk/subagents"

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

new_instances = [
    {
        "id": "doc_sdk_subagent_dynamic_factory_definition",
        "class": "AgentSDK",
        "label": "Agent SDK 动态代理工厂：按运行时条件返回 AgentDefinition",
        "license_status": "official-public-docs-derived",
        "summary": "Official Agent SDK subagents documentation: a factory function returns an AgentDefinition based on runtime conditions; the agent definition is created at query time, so each request can use a different strictness prompt, tool list and model. Boundary: this records the public SDK composition pattern only, not internal runtime scheduling or unpublished model internals.",
        "permissions": "公开文档描述的代理定义组合方式；工具授权、模型可达性与运行时策略仍以官方权限文档和托管配置为准。",
        "sources": [SDK_SUBAGENTS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "Dynamic agent configuration: factory returns AgentDefinition per runtime condition at query time",
            "provenance_source": "official-doc",
            "boundary": "Only public factory pattern, prompt/tools/model selection; no internal scheduler, queue or unpublished model detail.",
        },
    },
    {
        "id": "doc_sdk_agent_definition_skills_preload_limit",
        "class": "AgentSDK",
        "label": "AgentDefinition.skills 预载上限：仅前 32 个不同技能；未列出技能仍可经 Skill 工具调用",
        "license_status": "official-public-docs-derived",
        "summary": "Official Agent SDK subagents documentation: the skills field lists skill names preloaded into the agent's context at startup; at most the first 32 distinct names are preloaded. Skills absent from the list remain invocable through the Skill tool. Boundary: this describes context preloading, not permission approval; tool and skill access still follow the official permission and MCP/tool rules.",
        "permissions": "公开文档描述的启动上下文预载规则；能否执行技能内命令或访问资源仍受权限、Hook 与托管策略约束。",
        "sources": [SDK_SUBAGENTS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "AgentDefinition.skills preload: first 32 distinct names; unlisted skills still reachable via Skill tool",
            "provenance_source": "official-doc",
            "boundary": "Preload availability is distinct from approval, sandbox and resource boundaries.",
        },
    },
    {
        "id": "doc_sdk_agent_definition_background_invocation_status",
        "class": "AgentSDK",
        "label": "AgentDefinition.background 与子代理等待状态：默认 async_launched，需要结果时阻塞为 completed",
        "license_status": "official-public-docs-derived",
        "summary": "Official Agent SDK subagents documentation: a spawned subagent runs in the background by default; the Agent tool result has status async_launched and the report arrives in a later turn. Claude waits when its next action needs the report: the call blocks and returns status completed. Prompt wording or the definition's background: true flag controls this choice. Boundary: the status describes SDK invocation result flow; approval, sandbox limits and resource quotas remain separate official boundaries.",
        "permissions": "公开文档描述的后台/前台调用结果状态；不把后台运行解释为绕过审批、沙箱或预算限制。",
        "sources": [SDK_SUBAGENTS_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "Subagent background invocation: default async_launched; blocking completed when parent needs report",
            "provenance_source": "official-doc",
            "boundary": "Invocation status only; permission approval, sandbox, concurrency and spend limits are modeled separately.",
        },
    },
]

new_relations = [
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_subagent_dynamic_factory_definition",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_subagent_dynamic_factory_definition",
        "relation": "integrates_with",
        "target_id": "sdk_cap_subagents",
        "channel_or_note": "Official SDK subagent composition entry anchored to existing SDK subagent capability",
    },
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_agent_definition_skills_preload_limit",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_agent_definition_skills_preload_limit",
        "relation": "integrates_with",
        "target_id": "sdk_cap_subagents",
        "channel_or_note": "Official SDK AgentDefinition field boundary anchored to existing SDK subagent capability",
    },
    {
        "source_id": "class:AgentSDK",
        "relation": "instance_of",
        "target_id": "doc_sdk_agent_definition_background_invocation_status",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_sdk_agent_definition_background_invocation_status",
        "relation": "integrates_with",
        "target_id": "sdk_cap_subagents",
        "channel_or_note": "Official SDK subagent invocation-status entry anchored to existing SDK subagent capability",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology.get("instances", [])}
    labels = {item["label"] for item in instances.values()}
    relation_keys = {
        (r["source_id"], r["relation"], r["target_id"])
        for r in ontology.get("relations", [])
    }

    added_instances: list[dict] = []
    added_relations: list[dict] = []

    for inst in new_instances:
        if inst["id"] in instances or inst["label"] in labels:
            continue
        missing = [
            f
            for f in ("id", "class", "label", "license_status", "summary", "sources")
            if not inst.get(f)
        ]
        if missing:
            raise SystemExit(f"reject {inst['id']}: missing {missing}")
        instances[inst["id"]] = inst
        labels.add(inst["label"])
        added_instances.append(inst)

    anchors = set(instances)
    for rel in new_relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in relation_keys:
            continue
        if rel["relation"] != "instance_of":
            if rel["source_id"] not in anchors or rel["target_id"] not in anchors:
                raise SystemExit(f"reject dangling relation {key}")
        elif rel["target_id"] not in anchors:
            raise SystemExit(f"reject missing instance_of target {rel['target_id']}")
        source_label = instances.get(rel["source_id"], {}).get("label", rel["source_id"])
        target_label = instances[rel["target_id"]]["label"]
        added_relations.append(
            {
                "source_id": rel["source_id"],
                "source_label": source_label,
                "relation": rel["relation"],
                "relation_label": rel["relation"].replace("_", " "),
                "target_id": rel["target_id"],
                "target_label": target_label,
                "channel_or_note": rel["channel_or_note"],
            }
        )
        relation_keys.add(key)

    ontology["instances"] = list(instances.values())
    ontology["relations"] = ontology.get("relations", []) + added_relations

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
    print(f"disk_instances={len(ontology['instances'])} disk_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
