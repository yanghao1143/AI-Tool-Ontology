#!/usr/bin/env python3
"""Temporary round255 Gemini ABox increment; excluded from formal commit."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = ontology["instances"]
relations = ontology["relations"]
by_id = {item["id"]: item for item in instances}

existing_ids = set(by_id)
existing_labels = {item["label"].lower() for item in instances}
existing_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instances = [
    {
        "id": "boundary_gemini_computer_use_runtime_sandbox",
        "class": "SecurityBoundary",
        "label": "Gemini Computer Use runtime isolation, action handler and safety policy boundary",
        "license_status": "official-doc-derived",
        "summary": "Computer Use 代理必须运行在隔离的沙箱 VM、容器或受限权限专用浏览器配置中；客户端运行时负责接收截图、坐标、鼠标点击与键盘输入并执行。官方安全策略提供类别与覆盖项，可选开启截图提示注入扫描；本条目只记录公开边界类别，不收录内部策略常量、审核规则或密钥。",
        "sources": [
            "https://ai.google.dev/gemini-api/docs/computer-use"
        ],
        "attributes": {
            "framework": "Gemini Interactions API",
            "boundary_classes": [
                "sandboxed-vm-container-browser-profile",
                "client-side-action-handler",
                "safety-policy-categories-and-overrides",
                "optional-prompt-injection-scanning"
            ]
        }
    },
    {
        "id": "boundary_antigravity_local_execution_policy",
        "class": "SecurityBoundary",
        "label": "Antigravity local execution safe defaults, proxying and approval-gate policy boundary",
        "license_status": "official-doc-derived",
        "summary": "Antigravity 共享代理底座以安全默认值、本地代理和细粒度工具审批门保障本地执行；Python SDK 提供声明式工具访问策略、inspect/decide/transform 生命周期钩子与交互式人工审批。边界只记录公开策略表面，不记录未公开内部规则或凭证。",
        "sources": [
            "https://antigravity.google/docs/home/",
            "https://antigravity.google/docs/sdk/overview/"
        ],
        "attributes": {
            "framework": "Antigravity",
            "boundary_classes": [
                "safe-defaults",
                "local-proxying",
                "granular-tool-approval-gates",
                "declarative-tool-policies",
                "lifecycle-hooks"
            ]
        }
    },
    {
        "id": "integration_antigravity_mcp_tools",
        "class": "IntegrationArtifact",
        "label": "Antigravity SDK MCP external server and tool connector",
        "license_status": "official-public-docs-derived",
        "summary": "Antigravity Python SDK 通过 MCP 客户端接入外部 Model Context Protocol 服务器，把外部工具、资源与数据接入自定义代理；该接入件只表示协议连接器，不等同于官方认证、相同许可证或服务条款合并。",
        "sources": [
            "https://antigravity.google/docs/sdk/overview/"
        ],
        "attributes": {
            "framework": "Antigravity SDK",
            "protocol": "MCP",
            "architecture": "client-server"
        }
    }
]

new_relations = [
    {
        "source_id": "class:SecurityBoundary",
        "source_label": "class:SecurityBoundary",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "boundary_gemini_computer_use_runtime_sandbox",
        "target_label": new_instances[0]["label"],
        "channel_or_note": ""
    },
    {
        "source_id": "api_gemini_interactions",
        "source_label": by_id["api_gemini_interactions"]["label"],
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "boundary_gemini_computer_use_runtime_sandbox",
        "target_label": new_instances[0]["label"],
        "channel_or_note": "Computer Use 经 Interactions API 暴露，运行时代理隔离、客户端动作执行与安全策略受该边界约束。"
    },
    {
        "source_id": "class:SecurityBoundary",
        "source_label": "class:SecurityBoundary",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "boundary_antigravity_local_execution_policy",
        "target_label": new_instances[1]["label"],
        "channel_or_note": ""
    },
    {
        "source_id": "product_antigravity",
        "source_label": by_id["product_antigravity"]["label"],
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "boundary_antigravity_local_execution_policy",
        "target_label": new_instances[1]["label"],
        "channel_or_note": "Antigravity 各表面共享本地执行安全默认值、本地代理与工具审批策略边界。"
    },
    {
        "source_id": "class:IntegrationArtifact",
        "source_label": "class:IntegrationArtifact",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": "integration_antigravity_mcp_tools",
        "target_label": new_instances[2]["label"],
        "channel_or_note": ""
    },
    {
        "source_id": "sdk_impl_antigravity",
        "source_label": by_id["sdk_impl_antigravity"]["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "integration_antigravity_mcp_tools",
        "target_label": new_instances[2]["label"],
        "channel_or_note": "Antigravity SDK 集成外部 MCP 服务器连接器。"
    },
    {
        "source_id": "integration_antigravity_mcp_tools",
        "source_label": new_instances[2]["label"],
        "relation": "connects_via",
        "relation_label": "经由协议连通",
        "target_id": "mcp_protocol",
        "target_label": by_id["mcp_protocol"]["label"],
        "channel_or_note": "MCP 连接器经由 Model Context Protocol 与外部服务器通信。"
    },
    {
        "source_id": "agent_gemini_deep_research",
        "source_label": by_id["agent_gemini_deep_research"]["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "api_gemini_interactions",
        "target_label": by_id["api_gemini_interactions"]["label"],
        "channel_or_note": "Deep Research 代理仅通过 Interactions API 暴露，不经由 generate_content 调用。"
    },
    {
        "source_id": "model_gemini_deep_research_max",
        "source_label": by_id["model_gemini_deep_research_max"]["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "api_gemini_interactions",
        "target_label": by_id["api_gemini_interactions"]["label"],
        "channel_or_note": "Deep Research Max 档位同样经由 Interactions API 调用，不经由 generate_content。"
    }
]

for item in new_instances:
    if item["id"] in existing_ids:
        raise SystemExit(f"Duplicate instance id: {item['id']}")
    if item["label"].lower() in existing_labels:
        raise SystemExit(f"Duplicate instance label: {item['label']}")
    instances.append(item)

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_keys:
        raise SystemExit(f"Duplicate relation: {key}")
    if rel["target_id"] not in by_id and rel["target_id"] not in {x["id"] for x in new_instances}:
        raise SystemExit(f"Missing target: {rel['target_id']}")
    relations.append(rel)

deep_research_doc = "https://ai.google.dev/gemini-api/docs/deep-research"
for node_id in ["agent_gemini_deep_research", "model_gemini_deep_research_max"]:
    sources = by_id[node_id].setdefault("sources", [])
    if deep_research_doc not in sources:
        sources.append(deep_research_doc)

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(new_relations)} total_instances={len(instances)} total_relations={len(relations)}")
