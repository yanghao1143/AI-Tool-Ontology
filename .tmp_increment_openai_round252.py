#!/usr/bin/env python3
"""OpenAI parallel ontology increment — round 252.

Only official public OpenAI GitHub repositories and official GitHub Pages docs
are referenced. Existing TBox classes, relation signatures and boundaries are
not modified.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

WHISPER_REPO = "https://github.com/openai/whisper"
GUARDRAILS_PY_REPO = "https://github.com/openai/openai-guardrails-python"
GUARDRAILS_PY_DOCS = "https://openai.github.io/openai-guardrails-python/"
GUARDRAILS_JS_REPO = "https://github.com/openai/openai-guardrails-js"
GUARDRAILS_JS_DOCS = "https://openai.github.io/openai-guardrails-js/"
TERRAFORM_REPO = "https://github.com/openai/terraform-provider-openai"

NEW_INSTANCES = [
    {
        "id": "repo_openai_whisper",
        "class": "RepositoryArtifact",
        "label": "openai/whisper 官方 Whisper 开源代码与模型仓库",
        "license_status": "mit-verify-repository-license",
        "permissions": "仓库代码与模型权重按 LICENSE 以 MIT 发布；该本地开源仓库不等同于托管 API 中的 whisper-1 模型服务，也不包含私有训练数据或服务端部署细节。",
        "summary": "Whisper 是 OpenAI 官方通用语音识别项目，代码与模型权重在 MIT 许可证下公开；仓库承载语音识别、多语言转写、语音翻译与语言识别相关模型、代码与示例。它与托管音频 API 中的 legacy whisper-1 分开标注：开放分发的本地模型仓库不代表 OpenAI 托管推理服务、API 配额或云端模型部署。",
        "sources": [WHISPER_REPO],
        "attributes": {
            "language": "Python",
            "license": "MIT",
            "artifact_role": "open-source-model-and-code-repository",
        },
    },
    {
        "id": "sdk_openai_guardrails_python",
        "class": "ClientSDK",
        "label": "OpenAI Guardrails Python 客户端库（`openai-guardrails`）",
        "license_status": "mit-verify-repository-license",
        "permissions": "客户端库许可证以官方仓库 LICENSE 为准；OpenAI API、模型服务、密钥与调用配额不在本地 SDK 许可证覆盖范围内。",
        "summary": "OpenAI Guardrails Python 预览版客户端库封装 OpenAI Python 客户端，对应用输入与输出执行可配置的安全与合规检查；仓库同时提供与 OpenAI Agents SDK 的集成。该独立护栏客户端库与 Agents SDK 内建 Guardrails 能力分开建模，不合并为同一节点。",
        "sources": [GUARDRAILS_PY_REPO, GUARDRAILS_PY_DOCS],
        "attributes": {
            "package": "openai-guardrails",
            "runtime": "Python",
            "license": "MIT",
            "language": "Python",
        },
    },
    {
        "id": "repo_openai_guardrails_python",
        "class": "RepositoryArtifact",
        "label": "openai/openai-guardrails-python 官方 Guardrails Python 仓库",
        "license_status": "mit-verify-repository-license",
        "permissions": "源码许可证、依赖与示例以官方仓库 LICENSE 与 README 为准；仓库不替代 OpenAI 服务端策略、审计或 API 数据处理条款。",
        "summary": "openai/openai-guardrails-python 是 Guardrails Python 预览版官方源码仓库，承载输入/输出检查配置、Python 客户端封装、Agents SDK 集成示例与官方文档链接；仓库许可证为 MIT。",
        "sources": [GUARDRAILS_PY_REPO, GUARDRAILS_PY_DOCS],
        "attributes": {
            "language": "Python",
            "license": "MIT",
            "artifact_role": "official-client-sdk-repository",
        },
    },
    {
        "id": "sdk_openai_guardrails_typescript",
        "class": "ClientSDK",
        "label": "OpenAI Guardrails TypeScript 客户端库（`@openai/guardrails`）",
        "license_status": "mit-verify-repository-license",
        "permissions": "客户端库许可证以官方仓库 LICENSE 为准；OpenAI API、模型服务、密钥与调用配额不在本地 SDK 许可证覆盖范围内。",
        "summary": "OpenAI Guardrails TypeScript 预览版客户端库封装 OpenAI JavaScript/TypeScript 客户端，提供输入与输出检查；README 说明其支持 Responses 与 Chat Completions 调用路径，并提供 Agents SDK 集成。该独立护栏客户端库与 Agents SDK 内建 Guardrails 能力分开建模。",
        "sources": [GUARDRAILS_JS_REPO, GUARDRAILS_JS_DOCS],
        "attributes": {
            "package": "@openai/guardrails",
            "runtime": "Node.js",
            "license": "MIT",
            "language": "TypeScript",
        },
    },
    {
        "id": "repo_openai_guardrails_js",
        "class": "RepositoryArtifact",
        "label": "openai/openai-guardrails-js 官方 Guardrails TypeScript 仓库",
        "license_status": "mit-verify-repository-license",
        "permissions": "源码许可证、依赖与示例以官方仓库 LICENSE 与 README 为准；仓库不替代 OpenAI 服务端策略、审计或 API 数据处理条款。",
        "summary": "openai/openai-guardrails-js 是 Guardrails TypeScript 预览版官方源码仓库，承载 JS/TS 客户端封装、输入/输出检查、配置向导、迁移说明、Agents SDK 集成示例与官方文档；仓库许可证为 MIT。",
        "sources": [GUARDRAILS_JS_REPO, GUARDRAILS_JS_DOCS],
        "attributes": {
            "language": "TypeScript",
            "license": "MIT",
            "artifact_role": "official-client-sdk-repository",
        },
    },
    {
        "id": "repo_openai_terraform_provider",
        "class": "RepositoryArtifact",
        "label": "openai/terraform-provider-openai 官方 Terraform 提供者仓库",
        "license_status": "apache-2.0-verify-repository-license",
        "permissions": "Terraform 提供者源码许可证以官方仓库 LICENSE 为准；提供者管理的组织、身份、配额与 Webhook 资源仍受 OpenAI 服务端 API、认证与权限策略约束。",
        "summary": "OpenAI 官方 Terraform Provider 源码仓库，用基础设施即代码管理 OpenAI 管理 API 的组织资源（项目、用户、组、角色、服务账号、证书、速率限制与支出告警）、项目级 Webhook 端点与事件类型、Codex 工作区身份提供者与联合规则，以及面向 ChatGPT 工作区或 API 组织的租户级共享身份提供者与规则；Webhook 管理在 README 中标注为 beta。",
        "sources": [TERRAFORM_REPO],
        "attributes": {
            "language": "HCL / Go",
            "license": "Apache-2.0",
            "artifact_role": "infrastructure-as-code-provider-repository",
        },
    },
]

NEW_RELATIONS = [
    ("model_openai_audio_transcription", "documented_by", "repo_openai_whisper"),
    ("sdk_openai_guardrails_python", "documented_by", "repo_openai_guardrails_python"),
    ("product_openai_agents_sdk", "integrates_with", "sdk_openai_guardrails_python"),
    ("sdk_openai_guardrails_typescript", "documented_by", "repo_openai_guardrails_js"),
    ("product_openai_agents_sdk", "integrates_with", "sdk_openai_guardrails_typescript"),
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

    for instance in NEW_INSTANCES:
        if instance["id"] in by_id:
            raise SystemExit(f"Duplicate instance id: {instance['id']}")
        if any(item["label"] == instance["label"] for item in instances):
            raise SystemExit(f"Duplicate instance label: {instance['label']}")
        instances.append(instance)
        by_id[instance["id"]] = instance

    added_relations = 0
    for source, relation, target in NEW_RELATIONS:
        if source not in by_id or target not in by_id:
            raise SystemExit(f"Missing endpoint: {source} -> {target}")
        if relation not in RELATION_LABELS:
            raise SystemExit(f"Relation outside TBox whitelist: {relation}")
        triple = (source, relation, target)
        if triple in existing_triples:
            continue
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

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={len(NEW_INSTANCES)} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
