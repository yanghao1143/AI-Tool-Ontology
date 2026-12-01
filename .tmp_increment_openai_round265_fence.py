#!/usr/bin/env python3
"""Round 265 OpenAI Fence GitHub Action boundary and source repository ABox increment."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

RELATION_LABELS = {
    "instance_of": "归类为",
    "documented_by": "由公开文档说明",
}

NEW_INSTANCES = [
    {
        "id": "boundary_openai_fence",
        "class": "SecurityBoundary",
        "label": "OpenAI Fence GitHub Actions Runner 出站过滤与锁定边界",
        "license_status": "mit-verify-repository-license",
        "permissions": "源码许可证以官方仓库 LICENSE 为准；GitHub Actions 密钥、工作流网络白名单、runner 镜像安全策略与组织权限配置不在开源源码许可证覆盖范围内。",
        "summary": "openai/fence 是官方 GitHub Action，作为 GitHub 托管 Linux x64 作业的第一步执行 runner 出站过滤与锁定：默认阻断非必要出站连接，仅放行 runner 必需连接与工作流 allowlist；关闭免密 sudo 与 Docker 访问，并在作业摘要和日志中报告网络活动。Audit 模式只报告预计阻断项而不改变网络、sudo 与 Docker 访问。README 明确 Fence 不是完整沙箱；仓库同时记录威胁模型、兼容性与 runner 服务检查边界。",
        "sources": [
            "https://github.com/openai/fence",
            "https://github.com/openai/fence/blob/main/README.md",
            "https://raw.githubusercontent.com/openai/fence/main/LICENSE",
            "https://github.com/openai/fence/blob/main/docs/security.md",
        ],
        "attributes": {
            "action": "openai/fence",
            "runtime": "GitHub Actions hosted x64 Ubuntu runner",
            "license": "MIT",
            "boundary_scope": ["outbound egress allowlist", "passwordless sudo", "Docker/container access", "runner service and socket checks"],
            "limitation": "Runner lockdown helper; README states it is not a full sandbox.",
        },
    },
    {
        "id": "repo_openai_fence",
        "class": "RepositoryArtifact",
        "label": "openai/fence 官方 GitHub Action 源码仓库",
        "license_status": "mit-verify-repository-license",
        "permissions": "源码、测试、文档与许可证以官方仓库 LICENSE 和 README 为准；仓库不替代 Actions Secret 管理、runner 镜像基线、组织权限策略或 GitHub 平台安全条款。",
        "summary": "openai/fence 仓库承载 Fence GitHub Action 的源码、实现文档、配置示例、威胁模型、安全指南与测试资产；仓库源码在 MIT 许可证下公开。该仓库节点与运行时安全规则分开建模：开源许可证不覆盖工作流凭证、网络放行策略或 runner 宿主安全责任。",
        "sources": [
            "https://github.com/openai/fence",
            "https://github.com/openai/fence/blob/main/README.md",
            "https://raw.githubusercontent.com/openai/fence/main/LICENSE",
        ],
        "attributes": {
            "language": "Shell / TypeScript / Go",
            "license": "MIT",
            "artifact_role": "github-action-source-repository",
        },
    },
]

NEW_RELATIONS = [
    ("class:SecurityBoundary", "instance_of", "boundary_openai_fence"),
    ("class:RepositoryArtifact", "instance_of", "repo_openai_fence"),
    ("boundary_openai_fence", "documented_by", "repo_openai_fence", "Fence 运行时边界由官方源码仓库 README、安全指南与 LICENSE 记录。"),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    by_id = {item["id"]: item for item in instances}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

    for item in NEW_INSTANCES:
        if item["id"] in by_id:
            raise SystemExit(f"duplicate instance id: {item['id']}")
        if any(old["label"] == item["label"] for old in instances):
            raise SystemExit(f"duplicate instance label: {item['label']}")
        instances.append(item)
        by_id[item["id"]] = item

    added = 0
    for source, relation, target, *note in NEW_RELATIONS:
        triple = (source, relation, target)
        if triple in existing_triples:
            continue
        if source.startswith("class:"):
            source_label = source
        else:
            source_label = by_id[source]["label"]
        target_label = by_id[target]["label"]
        relations.append(
            {
                "source_id": source,
                "source_label": source_label,
                "relation": relation,
                "relation_label": RELATION_LABELS[relation],
                "target_id": target,
                "target_label": target_label,
                "channel_or_note": note[0] if note else "",
            }
        )
        existing_triples.add(triple)
        added += 1

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={len(NEW_INSTANCES)} added_relations={added}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
