#!/usr/bin/env python3
"""Round 257: add verified AgentScope Go/Java/TypeScript SDK implementations and repos."""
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

framework = "agent_sdk_agentscope"
vendor = "vendor_alibaba"

entries = [
    {
        "sdk_id": "sdk_impl_agentscope_go",
        "repo_id": "repo_agentscope_go_github",
        "language": "Go",
        "package": "github.com/agentscope-ai/agentscope-go/v2",
        "sdk_label": "AgentScope Go SDK (`agentscope-go/v2`)",
        "repo_label": "agentscope-ai/agentscope-go Official GitHub Repository",
        "sdk_summary": "AgentScope Go 是官方 Go 语言实现，通过 `github.com/agentscope-ai/agentscope-go/v2` 模块引入；以 Go 接口、上下文与通道承载代理、工具、权限和多代理工作流抽象，可嵌入服务或命令行程序。",
        "repo_summary": "agentscope-ai/agentscope-go 是 AgentScope Go 实现官方源码仓库；README 徽章与仓库 LICENSE 标注 Apache-2.0，承载代理、工具、权限与多代理工作流的 Go 实现。",
        "repo_url": "https://github.com/agentscope-ai/agentscope-go",
        "readme_url": "https://raw.githubusercontent.com/agentscope-ai/agentscope-go/main/README.md",
        "license_url": "https://raw.githubusercontent.com/agentscope-ai/agentscope-go/main/LICENSE",
    },
    {
        "sdk_id": "sdk_impl_agentscope_java",
        "repo_id": "repo_agentscope_java_github",
        "language": "Java",
        "package": "io.agentscope:agentscope-harness",
        "sdk_label": "AgentScope Java SDK (`io.agentscope:agentscope-harness`)",
        "repo_label": "agentscope-ai/agentscope-java Official GitHub Repository",
        "sdk_summary": "AgentScope Java 2.0 是官方 Java 语言实现，要求 JDK 17+；Maven 构件 `io.agentscope:agentscope-harness` 提供分布式代理、事件流、权限门禁、中间件以及隔离沙箱执行等框架抽象。",
        "repo_summary": "agentscope-ai/agentscope-java 是 AgentScope Java 实现官方源码仓库；README 徽章与仓库 LICENSE 标注 Apache-2.0，承载 Java 代理运行时和模型扩展模块集成。",
        "repo_url": "https://github.com/agentscope-ai/agentscope-java",
        "readme_url": "https://raw.githubusercontent.com/agentscope-ai/agentscope-java/main/README.md",
        "license_url": "https://raw.githubusercontent.com/agentscope-ai/agentscope-java/main/LICENSE",
    },
    {
        "sdk_id": "sdk_impl_agentscope_typescript",
        "repo_id": "repo_agentscope_typescript_github",
        "language": "TypeScript / JavaScript",
        "package": "@agentscope-ai/agentscope",
        "sdk_label": "AgentScope TypeScript / JavaScript SDK (`@agentscope-ai/agentscope`)",
        "repo_label": "agentscope-ai/agentscope-typescript Official GitHub Repository",
        "sdk_summary": "AgentScope TypeScript/JavaScript 是官方 Node 与浏览器语言实现，包名 `@agentscope-ai/agentscope`；提供 ReAct 代理、工具、技能、人机协同、记忆、规划、实时语音与 MCP 接入等框架抽象。",
        "repo_summary": "agentscope-ai/agentscope-typescript 是 AgentScope TypeScript/JavaScript 实现官方源码仓库；README 徽章与仓库 LICENSE 标注 Apache-2.0，承载核心库和 TypeScript/JS 代理开发抽象。",
        "repo_url": "https://github.com/agentscope-ai/agentscope-typescript",
        "readme_url": "https://raw.githubusercontent.com/agentscope-ai/agentscope-typescript/main/README.md",
        "license_url": "https://raw.githubusercontent.com/agentscope-ai/agentscope-typescript/main/LICENSE",
    },
]

for e in entries:
    for key in (e["sdk_id"], e["repo_id"]):
        assert key not in instance_ids, f"duplicate instance id {key}"
    assert e["sdk_label"] not in instance_labels, f"duplicate SDK label {e['sdk_label']}"
    assert e["repo_label"] not in instance_labels, f"duplicate repo label {e['repo_label']}"

    sdk_sources = [e["repo_url"], e["readme_url"], e["license_url"]]
    repo_sources = [e["repo_url"], e["readme_url"], e["license_url"]]

    instances.append({
        "id": e["sdk_id"],
        "class": "SDKImplementation",
        "label": e["sdk_label"],
        "license_status": "open-source-agent-framework-apache-2.0-verify-repository",
        "permissions": [],
        "summary": e["sdk_summary"],
        "sources": sdk_sources,
        "attributes": {
            "framework": "AgentScope",
            "language": e["language"],
            "package": e["package"],
            "license": "Apache-2.0",
        },
    })
    instances.append({
        "id": e["repo_id"],
        "class": "RepositoryArtifact",
        "label": e["repo_label"],
        "license_status": "open-source-repository-verify-apache-2-0",
        "permissions": [],
        "summary": e["repo_summary"],
        "sources": repo_sources,
        "attributes": {
            "framework": "AgentScope",
            "language": e["language"],
            "repository": e["repo_url"],
            "license": "Apache-2.0",
        },
    })

    new_relations = [
        ("class:SDKImplementation", "instance_of", e["sdk_id"], "TBox class membership; official public AgentScope repository."),
        (framework, "implements", e["sdk_id"], "AgentScope framework implementation in this programming language."),
        (e["repo_id"], "implements", e["sdk_id"], "Repository source implements the AgentScope language SDK."),
        (e["repo_id"], "documented_by", framework, "AgentScope framework documentation anchors this language repository."),
        (vendor, "offers", e["repo_id"], "Alibaba / AgentScope official open-source repository."),
        (framework, "bundles", e["repo_id"], "AgentScope framework distributes or references this language implementation repository."),
    ]
    for source_id, rel, target_id, note in new_relations:
        rkey = (source_id, rel, target_id)
        assert rkey not in relation_keys, f"duplicate relation {rkey}"
        if source_id.startswith("class:"):
            source_label = source_id
        else:
            source_label = next(i["label"] for i in instances if i["id"] == source_id)
        target_label = next(i["label"] for i in instances if i["id"] == target_id)
        relations.append({
            "source_id": source_id,
            "source_label": source_label,
            "relation": rel,
            "relation_label": next(r["label"] for r in data["ontology"]["relation_types"] if r["id"] == rel),
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        })
        relation_keys.add(rkey)

DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={sum(1 for i in instances if i['id'].startswith(('sdk_impl_agentscope_', 'repo_agentscope_')))} relations={len(relations)}")
