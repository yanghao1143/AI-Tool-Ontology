#!/usr/bin/env python3
"""Round 259 OpenAI Sign in with ChatGPT auth SDK and repository ABox increment."""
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
        "id": "sdk_openai_auth_javascript",
        "class": "ClientSDK",
        "label": "OpenAI Sign in with ChatGPT Auth SDK · JavaScript/TypeScript/React（`@openai/auth` 与 `@openai/auth-react`）",
        "license_status": "official-open-source-sdk-apache-2-0-verify-repository",
        "permissions": "源码 Apache-2.0 以官方仓库 LICENSE 为准；OpenAI 认证服务条款、客户端 ID、令牌校验与应用会话策略不在本地 SDK 许可证覆盖范围内。",
        "summary": "官方 Sign in with ChatGPT 前端认证 SDK：`@openai/auth` 提供 DOM 按钮、共享交互状态与 TypeScript 契约，`@openai/auth-react` 提供 React 组件、hooks 与头像。SDK 只衔接宿主应用既有认证流程；回调凭证核验、令牌校验和应用会话创建由宿主后端完成。",
        "sources": [
            "https://github.com/openai/auth-javascript",
            "https://raw.githubusercontent.com/openai/auth-javascript/main/README.md",
            "https://raw.githubusercontent.com/openai/auth-javascript/main/docs/getting-started.md",
            "https://raw.githubusercontent.com/openai/auth-javascript/main/packages/core/README.md",
            "https://raw.githubusercontent.com/openai/auth-javascript/main/packages/react/README.md",
            "https://registry.npmjs.org/@openai/auth",
            "https://registry.npmjs.org/@openai/auth-react",
        ],
        "attributes": {
            "package": "@openai/auth; @openai/auth-react",
            "runtime": "Node.js / browser",
            "license": "Apache-2.0",
            "language": "TypeScript",
            "boundary_note": "宿主后端负责凭证回调校验、令牌核验与应用会话管理；SDK 不持有应用会话后端。",
        },
    },
    {
        "id": "repo_openai_auth_javascript",
        "class": "RepositoryArtifact",
        "label": "openai/auth-javascript 官方 Sign in with ChatGPT Auth JS/React 仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "源码、依赖、示例与许可证以官方仓库 LICENSE 和 README 为准；仓库不替代 OpenAI 认证服务条款、审计记录或宿主会话策略。",
        "summary": "openai/auth-javascript 是 Sign in with ChatGPT JavaScript、TypeScript 与 React 认证 SDK 的官方 monorepo，承载 core 与 react 包、Auth.js 和浏览器示例、接入文档及 Apache-2.0 LICENSE。",
        "sources": [
            "https://github.com/openai/auth-javascript",
            "https://raw.githubusercontent.com/openai/auth-javascript/main/package.json",
            "https://raw.githubusercontent.com/openai/auth-javascript/main/LICENSE",
            "https://raw.githubusercontent.com/openai/auth-javascript/main/docs/getting-started.md",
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


rel("class:ClientSDK", "instance_of", "sdk_openai_auth_javascript")
rel("class:RepositoryArtifact", "instance_of", "repo_openai_auth_javascript")
rel("vendor_openai", "offers", "sdk_openai_auth_javascript", "OpenAI 提供官方 Sign in with ChatGPT 前端认证 SDK。")
rel("sdk_openai_auth_javascript", "documented_by", "repo_openai_auth_javascript", "Auth SDK 实例挂接其官方源码仓库。")
rel("repo_openai_auth_javascript", "implements", "sdk_openai_auth_javascript", "官方仓库实现对应 Sign in with ChatGPT Auth SDK。")

ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(new_instances)} relations=5")
