#!/usr/bin/env python3
"""Round 256 OpenAI ChatKit SDK and repository ABox increment."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = ontology["instances"]
relations = ontology["relations"]
by_id = {item["id"]: item for item in instances}
existing_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instances = [
    {
        "id": "sdk_openai_chatkit_python",
        "class": "ClientSDK",
        "label": "OpenAI ChatKit Python 后端 SDK（`openai-chatkit`）",
        "license_status": "official-open-source-sdk-apache-2-0-verify-repository",
        "permissions": "源码许可证以官方仓库 LICENSE 为准；OpenAI API、模型服务、密钥、会话配额与服务端数据条款不在本地 SDK 许可证覆盖范围内。",
        "summary": "OpenAI ChatKit Python 后端 SDK 用于高级自托管 ChatKit 集成，在服务端承载会话存储、访问控制、工具接入与后端功能；官方 pyproject 包名为 openai-chatkit，并依赖 OpenAI Python 客户端与 OpenAI Agents SDK。",
        "sources": [
            "https://platform.openai.com/docs/guides/chatkit",
            "https://github.com/openai/chatkit-python",
            "https://raw.githubusercontent.com/openai/chatkit-python/main/pyproject.toml",
        ],
        "attributes": {
            "package": "openai-chatkit",
            "runtime": "Python",
            "license": "Apache-2.0",
            "language": "Python",
        },
    },
    {
        "id": "repo_openai_chatkit_python",
        "class": "RepositoryArtifact",
        "label": "openai/chatkit-python 官方 ChatKit Python 仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "源码、依赖、示例与许可证以官方仓库 LICENSE 和 README 为准；仓库不替代 OpenAI 服务端策略、审计记录或 API 数据处理条款。",
        "summary": "openai/chatkit-python 是 ChatKit Python 后端 SDK 的官方源码仓库，承载后端 SDK 实现、依赖声明、示例与官方文档链接；仓库 LICENSE 为 Apache License 2.0。",
        "sources": [
            "https://platform.openai.com/docs/guides/chatkit",
            "https://github.com/openai/chatkit-python",
            "https://raw.githubusercontent.com/openai/chatkit-python/main/LICENSE",
        ],
        "attributes": {
            "language": "Python",
            "license": "Apache-2.0",
            "artifact_role": "official-client-sdk-repository",
        },
    },
    {
        "id": "sdk_openai_chatkit_typescript",
        "class": "ClientSDK",
        "label": "OpenAI ChatKit TypeScript/JavaScript 前端 SDK（`@openai/chatkit` 与 `@openai/chatkit-react`）",
        "license_status": "official-open-source-sdk-apache-2-0-verify-repository",
        "permissions": "源码许可证以官方仓库 LICENSE 为准；OpenAI API、模型服务、密钥、会话配额与服务端数据条款不在本地 SDK 许可证覆盖范围内。",
        "summary": "OpenAI ChatKit JS/TS 前端 SDK 提供可嵌入聊天组件、React 绑定与前端会话接入能力；官方 monorepo 同时发布 @openai/chatkit 与 @openai/chatkit-react 包，并在平台文档中与 ChatKit 嵌入脚本和会话密钥流程配套说明。",
        "sources": [
            "https://platform.openai.com/docs/guides/chatkit",
            "https://github.com/openai/chatkit-js",
            "https://raw.githubusercontent.com/openai/chatkit-js/main/package.json",
        ],
        "attributes": {
            "package": "@openai/chatkit; @openai/chatkit-react",
            "runtime": "Node.js / browser",
            "license": "Apache-2.0",
            "language": "TypeScript",
        },
    },
    {
        "id": "repo_openai_chatkit_js",
        "class": "RepositoryArtifact",
        "label": "openai/chatkit-js 官方 ChatKit JS/React SDK 仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "源码、依赖、示例与许可证以官方仓库 LICENSE 和 README 为准；仓库不替代 OpenAI 服务端策略、审计记录或 API 数据处理条款。",
        "summary": "openai/chatkit-js 是 ChatKit JS/React 前端 SDK 的官方 monorepo，承载 @openai/chatkit 与 @openai/chatkit-react 包实现、组件绑定、示例与文档链接；仓库 LICENSE 为 Apache License 2.0。",
        "sources": [
            "https://platform.openai.com/docs/guides/chatkit",
            "https://github.com/openai/chatkit-js",
            "https://raw.githubusercontent.com/openai/chatkit-js/main/LICENSE",
        ],
        "attributes": {
            "language": "TypeScript",
            "license": "Apache-2.0",
            "artifact_role": "official-client-sdk-repository",
        },
    },
]

for item in new_instances:
    if item["id"] in by_id:
        raise SystemExit(f"duplicate instance id: {item['id']}")
    if any(item["label"] == old["label"] for old in instances):
        raise SystemExit(f"duplicate instance label: {item['label']}")
    instances.append(item)
    by_id[item["id"]] = item

def rel(source_id: str, relation: str, target_id: str, note: str = "") -> dict[str, str]:
    source_label = source_id if source_id.startswith("class:") else by_id[source_id]["label"]
    target_label = target_id if target_id.startswith("class:") else by_id[target_id]["label"]
    relation_label = relation if relation == "instance_of" else next(
        t["label"] for t in ontology["ontology"]["relation_types"] if t["id"] == relation
    )
    record = {
        "source_id": source_id,
        "source_label": source_label,
        "relation": relation,
        "relation_label": relation_label,
        "target_id": target_id,
        "target_label": target_label,
        "channel_or_note": note,
    }
    key = (source_id, relation, target_id)
    if key in existing_keys:
        raise SystemExit(f"duplicate relation: {key}")
    relations.append(record)
    existing_keys.add(key)

for sdk, repo in [
    ("sdk_openai_chatkit_python", "repo_openai_chatkit_python"),
    ("sdk_openai_chatkit_typescript", "repo_openai_chatkit_js"),
]:
    rel(f"class:ClientSDK", "instance_of", sdk)
    rel(f"class:RepositoryArtifact", "instance_of", repo)
    rel("vendor_openai", "offers", sdk, "OpenAI 提供官方 ChatKit SDK。")
    rel(sdk, "documented_by", repo, "ChatKit SDK 实例挂接其官方源码仓库。")
    rel(repo, "implements", sdk, "官方仓库实现对应 ChatKit SDK。")
    rel("surface_openai_chatkit", "integrates_with", sdk, "ChatKit 接入面集成对应官方 SDK 完成前后端会话组件接入。")

new_relation_count = 12
ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(new_instances)} relations={new_relation_count}")
