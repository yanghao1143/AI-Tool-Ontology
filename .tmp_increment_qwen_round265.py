#!/usr/bin/env python3
"""Round 265: add verified DashScope AgenticX, ReMe, DashScope cookbook, and AgentScope skills."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

data = json.loads(DATA.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
instance_ids = {i["id"] for i in instances}
instance_labels = {i["label"] for i in instances}
relation_keys = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
relation_labels = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}

vendor = "vendor_alibaba"
agentscope = "agent_sdk_agentscope"
dashscope_python = "client_sdk_dashscope_python"

entries = [
    {
        "instance_id": "agent_sdk_dashscope_agenticx",
        "repo_id": "repo_dashscope_agenticx_github",
        "instance_class": "AgentSDK",
        "label": "DashScope AgenticX Python Agent Runtime (`dashscope-agenticx`)",
        "repo_label": "dashscope/dashscope-agenticx Official GitHub Repository",
        "license_status": "mit-verify-repository-license",
        "summary": "AgenticX 1.0 是 DashScope 官方 Python 代理运行时，用于构建和运行领域专家代理；统一连接模型、工具、Skill、权限与持久会话，提供 CLI、TUI、Python SDK、嵌入式入口和本地令牌认证服务。运行时是本地/嵌入组件，不是托管工作流平台，也不是经过加固的操作系统沙箱。",
        "repo_summary": "dashscope/dashscope-agenticx 是 AgenticX 官方源码仓库；pyproject.toml 声明 MIT 许可证，承载运行时、事件模型、应用清单、CLI/嵌入接口和官方模板。源码许可证不等同于 DashScope / Model Studio 云端 API 的计费、权限与服务条款。",
        "sources": [
            "https://help.aliyun.com/zh/model-studio/dashscope-sdk-expert",
            "https://help.aliyun.com/en/model-studio/dashscope-sdk-expert",
            "https://github.com/dashscope/dashscope-agenticx",
            "https://raw.githubusercontent.com/dashscope/dashscope-agenticx/main/README.md",
            "https://raw.githubusercontent.com/dashscope/dashscope-agenticx/main/pyproject.toml",
            "https://pypi.org/project/dashscope-agenticx/",
        ],
        "attributes": {
            "framework": "DashScope AgenticX",
            "language": "Python",
            "package": "dashscope-agenticx",
            "import_namespace": "dashscope_agenticx",
            "command": "agenticx",
            "runtime": "Python >=3.10",
            "license": "MIT",
            "deployment_boundary": "Local or embedded agent runtime; DashScope cloud API terms, billing and permissions remain separate.",
        },
        "relations": [
            ("offer_instance", "Alibaba Model Studio / DashScope offers the official AgenticX agent runtime."),
            ("offer_repo", "Alibaba / DashScope official AgenticX source repository."),
            ("bundle", "AgenticX runtime references its official source repository."),
            ("document_repo", "Runtime CLI, APIs, configuration and boundary notes are documented in the official repository."),
            ("integrates_with", dashscope_python, "AgenticX accesses DashScope / Model Studio through the DashScope provider path; SDK and runtime remain separate packages."),
        ],
    },
    {
        "instance_id": "memctx_agentscope_reme",
        "repo_id": "repo_agentscope_reme_github",
        "instance_class": "MemoryContext",
        "label": "AgentScope ReMe File-Native Agent Memory Workspace",
        "repo_label": "agentscope-ai/ReMe Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "summary": "ReMe 是 AgentScope 生态的本地优先代理记忆系统，把对话与资源整理为可读、可编辑、可搜索并通过 wikilink 互联的 Markdown 记忆；提供 BM25、可选嵌入与链接扩展检索，并通过 CLI、HTTP、MCP 或 Python API 供多个代理共享同一记忆工作区。",
        "repo_summary": "agentscope-ai/ReMe 是 ReMe 官方源码仓库；根目录 LICENSE 为 Apache-2.0，承载文件原生记忆模型、记忆索引、主动运行时、Studio 与代理集成代码。索引和派生缓存可由用户持有的 Markdown 源文件重建。",
        "sources": [
            "https://github.com/agentscope-ai/ReMe",
            "https://raw.githubusercontent.com/agentscope-ai/ReMe/main/README.md",
            "https://raw.githubusercontent.com/agentscope-ai/ReMe/main/LICENSE",
            "https://pypi.org/project/reme-ai/",
            "https://reme.agentscope.io",
        ],
        "attributes": {
            "framework": "AgentScope",
            "memory_scope": "local-first-file-native-long-term-memory",
            "package": "reme-ai",
            "runtime": "Python >=3.11",
            "license": "Apache-2.0",
            "memory_boundary": "Conversation source records and durable Markdown memory are user-owned files; indexes, graphs and caches are rebuildable derived state.",
        },
        "relations": [
            ("offer_repo", "Alibaba / AgentScope offers the official ReMe memory source repository."),
            ("document_repo", "ReMe memory model, integrations and workspace boundary are documented in the official repository."),
            ("integrates_with", agentscope, "ReMe file-native memory workspace integrates with the AgentScope ecosystem."),
        ],
    },
    {
        "instance_id": "repo_dashscope_cookbook_github",
        "repo_id": "repo_dashscope_cookbook_github",
        "instance_class": "RepositoryArtifact",
        "label": "dashscope/dash-cookbook Official DashScope Examples Repository",
        "repo_label": "dashscope/dash-cookbook Official DashScope Examples Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "summary": "dashscope/dash-cookbook 是 DashScope / Model Studio 官方示例与 Notebook 仓库，覆盖基础 LLM 调用、Embedding 与向量检索、RAG、Assistant API、多代理应用和 DashVector 示例；示例仅为开发指南，不构成模型权重许可证或云端 API 服务条款。",
        "repo_summary": "dashscope/dash-cookbook 仓库根目录 LICENSE 为 Apache-2.0，承载 DashScope API、Model Studio 应用调用与向量数据库示例；示例运行所需的 API Key、计费与模型权限以阿里云官方文档为准。",
        "sources": [
            "https://github.com/dashscope/dash-cookbook",
            "https://raw.githubusercontent.com/dashscope/dash-cookbook/main/README.md",
            "https://raw.githubusercontent.com/dashscope/dash-cookbook/main/LICENSE",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "dashscope",
            "repository": "dash-cookbook",
            "artifact_type": "official examples and notebooks",
            "license": "Apache-2.0",
            "region": "international",
        },
        "relations": [
            ("offer_repo", "Alibaba / DashScope offers the official cookbook examples repository."),
            ("integrates_with", dashscope_python, "Cookbook notebooks call DashScope APIs and reference the official DashScope SDK."),
        ],
    },
    {
        "instance_id": "skill_agentscope_skills",
        "repo_id": "repo_agentscope_skills_github",
        "instance_class": "Skill",
        "label": "AgentScope Skills Official Skill Pack Collection",
        "repo_label": "agentscope-ai/agentscope-skills Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "summary": "agentscope-skills 是 AgentScope 生态与 QwenPaw 应用的官方 Skill 包集合，可安装到 Claude Code、Cursor 等兼容编码助手；现有 AgentScope 库 Skill 与 nano-memory 持久记忆工作流，为代理提供 API、设计模式、示例和最佳实践上下文。",
        "repo_summary": "agentscope-ai/agentscope-skills 是官方 Skill 源码仓库；根目录 LICENSE 为 Apache-2.0，承载可复制到代理技能目录的独立知识包。Skill 包只提供上下文指引，不改变底层模型或 AgentScope 框架的服务条款。",
        "sources": [
            "https://github.com/agentscope-ai/agentscope-skills",
            "https://raw.githubusercontent.com/agentscope-ai/agentscope-skills/main/README.md",
            "https://raw.githubusercontent.com/agentscope-ai/agentscope-skills/main/LICENSE",
        ],
        "attributes": {
            "framework": "AgentScope",
            "artifact_type": "official skill pack collection",
            "license": "Apache-2.0",
            "target_assistants": ["Claude Code", "Cursor", "compatible AI coding assistants"],
        },
        "relations": [
            ("offer_repo", "Alibaba / AgentScope offers the official skills source repository."),
            ("document_repo", "Skill installation, contents and usage are documented in the official repository."),
            ("integrates_with", agentscope, "Skill pack targets the AgentScope ecosystem and QwenPaw applications."),
        ],
    },
]

for e in entries:
    if e["instance_id"] != e["repo_id"]:
        assert e["instance_id"] not in instance_ids, f"duplicate instance id {e['instance_id']}"
    assert e["repo_id"] not in instance_ids, f"duplicate repository id {e['repo_id']}"
    assert e["label"] not in instance_labels, f"duplicate instance label {e['label']}"
    assert e["repo_label"] not in instance_labels, f"duplicate repository label {e['repo_label']}"

    instance = {
        "id": e["instance_id"],
        "class": e["instance_class"],
        "label": e["label"],
        "license_status": e["license_status"],
        "permissions": "源码许可证以官方仓库 LICENSE 或包元数据为准；代理运行、记忆文件、模型 API Key、计费与商业服务条款分别受对应官方文档约束。",
        "summary": e["summary"],
        "sources": e["sources"],
        "attributes": e["attributes"],
    }
    instances.append(instance)
    instance_ids.add(instance["id"])
    instance_labels.add(instance["label"])

    if e["instance_id"] != e["repo_id"]:
        repo = {
            "id": e["repo_id"],
            "class": "RepositoryArtifact",
            "label": e["repo_label"],
            "license_status": e["license_status"],
            "permissions": "仓库源码许可证以官方 LICENSE 或包元数据为准；开源制品不等同于 DashScope / Model Studio 商业 API 服务条款。",
            "summary": e["repo_summary"],
            "sources": e["sources"],
            "attributes": {**e["attributes"], "host": "GitHub", "repository": e["repo_id"].removeprefix("repo_").replace("_github", "")},
        }
        instances.append(repo)
        instance_ids.add(repo["id"])
        instance_labels.add(repo["label"])

    new_relations = [
        (f"class:{e['instance_class']}", "instance_of", e["instance_id"], "TBox classification edge; official public Alibaba / AgentScope repository."),
    ]
    if e["instance_id"] != e["repo_id"]:
        new_relations.append(("class:RepositoryArtifact", "instance_of", e["repo_id"], "TBox classification edge; official public source repository."))

    for rel in e["relations"]:
        directive = rel[0]
        if directive == "offer_instance":
            new_relations.append((vendor, "offers", e["instance_id"], rel[1]))
        elif directive == "offer_repo":
            new_relations.append((vendor, "offers", e["repo_id"], rel[1]))
        elif directive == "bundle":
            new_relations.append((e["instance_id"], "bundles", e["repo_id"], rel[1]))
        elif directive == "document_repo":
            new_relations.append((e["instance_id"], "documented_by", e["repo_id"], rel[1]))
        elif directive == "integrates_with":
            source_id = e["repo_id"] if e["instance_id"] != e["repo_id"] else e["instance_id"]
            new_relations.append((source_id, "integrates_with", rel[1], rel[2]))
        else:
            raise ValueError(f"unknown relation directive {directive}")

    for source_id, rel, target_id, note in new_relations:
        rkey = (source_id, rel, target_id)
        assert rkey not in relation_keys, f"duplicate relation {rkey}"
        source_label = source_id if source_id.startswith("class:") else next(i["label"] for i in instances if i["id"] == source_id)
        target_label = next(i["label"] for i in instances if i["id"] == target_id)
        relations.append({
            "source_id": source_id,
            "source_label": source_label,
            "relation": rel,
            "relation_label": relation_labels[rel],
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        })
        relation_keys.add(rkey)

DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"instances={len(instances)} relations={len(relations)} added_entries={len(entries)}")
