#!/usr/bin/env python3
"""Qwen parallel phase round 9: add ModelScope official weights channel and
DashScope Java SDK source repository.

Sources: Alibaba Cloud Model Studio official SDK help docs, Qwen official
documentation index, ModelScope Qwen organization page, GitHub repository
HTML (license marker verified; per-model-card license kept separate).
No TBox class, relation signature, or boundary changes.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

new_instances = [
    {
        "id": "repo_qwen_modelscope",
        "class": "RepositoryArtifact",
        "label": "Qwen Official ModelScope Organization",
        "license_status": "official-model-weights-hosting-channel",
        "permissions": "ModelScope 为 Qwen 开放权重模型的官方分发渠道之一；各模型权重许可证以对应模型卡 / 仓库 LICENSE 为准，不等同于 DashScope / Model Studio 商业 API 服务条款。",
        "summary": "Qwen 团队在 ModelScope 的官方组织主页（modelscope.cn/organization/Qwen），托管 Qwen3、Qwen3-Coder、Qwen-VL 等开放权重模型与量化版本；与 Hugging Face 组织渠道并列，模型家族与分发渠道在本体中分开建模。",
        "sources": [
            "https://www.modelscope.cn/organization/Qwen",
            "https://qwen.readthedocs.io/en/v3.0/_sources/index.rst.txt",
        ],
        "attributes": {
            "host": "ModelScope",
            "organization": "Qwen",
            "channel": "model-weights-hosting",
        },
    },
    {
        "id": "repo_dashscope_sdk_java_github",
        "class": "RepositoryArtifact",
        "label": "dashscope/dashscope-sdk-java Official GitHub Repository",
        "license_status": "open-source-sdk-apache-2.0-verify-repository",
        "permissions": "SDK 源码许可证以官方仓库 LICENSE 为准（仓库页面标注 Apache-2.0）；仓库制品不等同于 DashScope / Model Studio 商业 API 服务条款，API Key、计费与服务条款以阿里云官方文档为准。",
        "summary": "DashScope Java 官方客户端（Maven 构件 com.alibaba:dashscope-sdk-java）的上游 GitHub 仓库，承载 Generation、MultiModalConversation、MultiModalDialog 等文本与实时多模态对话 SDK 源码；Java 常规聊天调用亦可用 OpenAI 兼容 SDK，本条目仅建模 DashScope 原生 Java SDK。",
        "sources": [
            "https://github.com/dashscope/dashscope-sdk-java",
            "https://help.aliyun.com/zh/model-studio/install-sdk/",
            "https://help.aliyun.com/en/model-studio/multimodal-sdk-java/",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "dashscope",
            "repository": "dashscope-sdk-java",
            "language": "Java",
            "maven_artifact": "com.alibaba:dashscope-sdk-java",
        },
    },
]

new_relations = [
    ("vendor_alibaba", "offers", "repo_qwen_modelscope"),
    ("repo_qwen_modelscope", "integrates_with", "model_qwen3_open_weights"),
    ("repo_qwen_modelscope", "integrates_with", "model_qwen3_coder_open_weights"),
    ("repo_qwen_modelscope", "integrates_with", "model_qwen_vl_family"),
    ("vendor_alibaba", "offers", "repo_dashscope_sdk_java_github"),
    ("client_sdk_dashscope_java", "bundles", "repo_dashscope_sdk_java_github"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing:
        continue
    ont["instances"].append(inst)
    existing.add(inst["id"])
    added_inst += 1

added_rel = 0
for src, rel, tgt in new_relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    ont["relations"].append({"source_id": src, "relation": rel, "target_id": tgt})
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
