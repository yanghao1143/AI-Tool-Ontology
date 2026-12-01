#!/usr/bin/env python3
"""OpenAI ChatKit / Agent Builder ontology increment — round 208.

Only official public OpenAI documentation is referenced. TBox classes,
relation signatures and existing boundaries are not changed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

AGENT_BUILDER_URL = "https://platform.openai.com/docs/guides/agent-builder"
CHATKIT_URL = "https://platform.openai.com/docs/guides/chatkit"
AGENTS_GUIDE_URL = "https://platform.openai.com/docs/guides/agents"

NEW_INSTANCES = [
    {
        "id": "product_openai_agent_builder",
        "class": "Product",
        "label": "OpenAI Agent Builder（可视化代理工作流编排画布）",
        "license_status": "organization-agent-platform-entry-verify-terms",
        "permissions": "节点类型、工作流版本与预览/发布流程以官方 Agent Builder 文档为准；本节点不记录私有提示词、工作流 ID 之外的内部运行状态或未发布参数。",
        "summary": "Agent Builder 是 OpenAI 平台上的可视化画布，用于组装、调试和导出多步骤代理工作流。用户可从模板起步，拖放代理、工具与控制流节点，配置类型化输入输出，并使用实时数据预览运行；工作流发布后成为带版本的对象，可交由 ChatKit 嵌入站点，或下载 Agents SDK 代码自行部署。",
        "sources": [AGENT_BUILDER_URL, AGENTS_GUIDE_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI AgentKit",
            "product_form": ["Web visual canvas", "workflow authoring", "versioned workflow publish"],
            "ecosystem_tags": ["agent-workflow", "visual-authoring", "agents-sdk"],
        },
    },
    {
        "id": "surface_openai_chatkit",
        "class": "Surface",
        "label": "OpenAI ChatKit（嵌入前端的代理聊天组件与会话接入形态）",
        "license_status": "organization-agent-platform-entry-verify-terms",
        "permissions": "托管与自托管高级集成边界、会话密钥交换流程以官方 ChatKit 文档为准；客户端密钥只在服务端生成后转交前端，本节点不记录密钥值或会话快照。",
        "summary": "ChatKit 是把代理工作流嵌入产品前端的聊天组件与会话接入形态。推荐集成由 OpenAI 托管后端并连接 Agent Builder 工作流；高级集成可在开发者自有基础设施上运行 ChatKit，通过前端组件连接任意代理后端。前端会话由服务端调用 ChatKit 会话接口创建，并向客户端返回短期客户端密钥。",
        "sources": [CHATKIT_URL, AGENT_BUILDER_URL, AGENTS_GUIDE_URL],
        "attributes": {
            "region": "international",
            "belongs_to": "OpenAI AgentKit",
            "surface_form": ["embedded chat widget", "React bindings", "hosted or self-hosted advanced integration"],
            "ecosystem_tags": ["chat-ui", "agent-workflow", "session-client"],
        },
    },
    {
        "id": "api_openai_chatkit_sessions",
        "class": "APISurface",
        "label": "OpenAI ChatKit Sessions API（会话创建与客户端密钥接入面）",
        "license_status": "proprietary-cloud-api-surface",
        "permissions": "会话接口路径、请求字段与客户端密钥用途以官方 ChatKit 文档为准；本节点只记录公开接入面，不记录密钥、用户标识内部存储或后端工作流实现。",
        "summary": "ChatKit Sessions 接入面在服务端创建聊天会话：请求携带工作流标识与用户标识，返回供前端打开或刷新会话的客户端密钥。前端组件据此连接 Agent Builder 托管工作流或开发者自托管的代理后端。",
        "sources": [CHATKIT_URL],
        "attributes": {
            "region": "international",
            "api_path": "/v1/chatkit/sessions",
            "belongs_to": "OpenAI ChatKit",
            "ecosystem_tags": ["session-api", "chatkit", "agent-workflow"],
        },
    },
]

NEW_RELATIONS = [
    ("vendor_openai", "offers", "product_openai_agent_builder"),
    ("product_openai_agent_builder", "integrates_with", "product_openai_agents_sdk"),
    ("product_openai_agent_builder", "communicates_with", "surface_openai_chatkit"),
    ("vendor_openai", "offers", "surface_openai_chatkit"),
    ("surface_openai_chatkit", "communicates_with", "product_openai_agent_builder"),
    ("vendor_openai", "offers", "api_openai_chatkit_sessions"),
    ("surface_openai_chatkit", "exposes_surface", "api_openai_chatkit_sessions"),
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
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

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
