#!/usr/bin/env python3
"""Phase 20 round 177: add verified Dev Container and config-diagnostic records."""
from __future__ import annotations

import json
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

devcontainer_source = "https://code.claude.com/docs/en/devcontainer.md"
debug_source = "https://code.claude.com/docs/en/debug-your-config.md"

new_instances = [
    {
        "id": "doc_devcontainer_claude_code_feature_installer",
        "class": "IntegrationArtifact",
        "label": "Claude Code Dev Container Feature installer: ghcr.io/anthropics/devcontainer-features/claude-code feature",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开文档概念；容器内命令、文件与网络访问仍由 Claude Code 权限模式、审批策略与容器部署约束控制",
        "summary": "官方开发容器 Feature 通过 devcontainer.json 的 features 块安装 Claude Code；Feature 版本标签固定的是安装脚本而非 CLI 发布版本，默认安装最新 Claude Code；基础镜像缺少 Node.js 时由 Feature 安装，失败时可补充 Node 开发容器 Feature。VS Code、GitHub Codespaces、JetBrains IDE 等支持 Dev Containers 规范；普通 Vim 不参与该集成流程。",
        "sources": [devcontainer_source],
        "attributes": {
            "source_page": devcontainer_source,
            "documentation_status": "official public documentation",
            "feature_reference": "ghcr.io/anthropics/devcontainer-features/claude-code",
        },
    },
    {
        "id": "doc_devcontainer_config_named_volume_rebuild_persistence",
        "class": "IntegrationArtifact",
        "label": "Dev Container named-volume and CLAUDE_CONFIG_DIR persistence across rebuilds",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开文档配置机制；凭证、设置与会话历史的访问范围仍受容器挂载与权限策略约束",
        "summary": "重建容器会丢弃默认主目录；将命名卷挂载到 ~/.claude，并把 CLAUDE_CONFIG_DIR 指向同一卷路径，使 ~/.claude.json、认证、用户设置与会话历史在重建后保留；卷名可包含 ${devcontainerId} 按项目隔离。Codespaces 停止/启动时保留配置，但重建容器时仍会清除。",
        "sources": [devcontainer_source],
        "attributes": {
            "source_page": devcontainer_source,
            "documentation_status": "official public documentation",
            "configuration_variables": ["CLAUDE_CONFIG_DIR", "${devcontainerId}"],
        },
    },
    {
        "id": "doc_devcontainer_host_secret_skip_permissions_boundary",
        "class": "SecurityBoundary",
        "label": "Dev Container trusted-repository boundary: skip permissions does not seal mounted host secrets or in-container credentials",
        "license_status": "official-public-documentation-entry",
        "permissions": "容器隔离不能替代仓库信任；跳过权限审批不构成防止恶意项目读取容器内凭证的安全边界",
        "summary": "Dev Container 只能降低风险，不能消除全部攻击面；使用 --dangerously-skip-permissions 时，恶意项目可能访问容器内可触及的内容，包括 ~/.claude 中的凭证。只应在受信任仓库中使用；不要挂载主机 ~/.ssh 或云凭证，优先使用仓库作用域或短期凭证。",
        "sources": [devcontainer_source],
        "attributes": {
            "source_page": devcontainer_source,
            "documentation_status": "official public documentation",
            "boundary_kind": "container-trust-and-credential-mount",
        },
    },
    {
        "id": "doc_config_diagnostic_inspection_command_chain",
        "class": "Capability",
        "label": "Configuration diagnosis inspection chain: /context, /memory, /skills, /hooks, /mcp, /permissions, /doctor, /debug and /status",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开文档命令链；各命令展示的内容受当前会话权限、设置作用域与托管策略限制",
        "summary": "调试配置加载问题的官方检查链：/context 展示已进入上下文的分类；/memory、/skills、/hooks、/mcp、/permissions 分别检查记忆文件、技能来源、活动 Hook、MCP 服务器状态与生效规则；/doctor 检查安装和设置健康度；/debug [issue] 启用会话调试日志；/status 报告当前生效的设置来源，包括托管策略是否生效。",
        "sources": [debug_source],
        "attributes": {
            "source_page": debug_source,
            "documentation_status": "official public documentation",
            "commands": ["/context", "/memory", "/skills", "/hooks", "/mcp", "/permissions", "/doctor", "/debug", "/status"],
        },
    },
]

new_relations = [
    ("doc_devcontainer_claude_code_feature_installer", "integrates_with", "claude_code_cli", "开发容器 Feature 在容器内安装并运行 Claude Code CLI"),
    ("doc_devcontainer_claude_code_feature_installer", "integrates_with", "doc_devcontainer_auth_settings_policy_network_egress_permission", "Feature 条目挂接到既有开发容器文档分组"),
    ("doc_devcontainer_claude_code_feature_installer", "constrained_by", "doc_devcontainer_host_secret_skip_permissions_boundary", "容器信任与凭证挂载边界同样约束 Feature 安装形态"),
    ("doc_devcontainer_config_named_volume_rebuild_persistence", "integrates_with", "settings_config_dir", "持久化机制通过 CLAUDE_CONFIG_DIR 定位配置目录"),
    ("doc_devcontainer_config_named_volume_rebuild_persistence", "integrates_with", "doc_devcontainer_auth_settings_policy_network_egress_permission", "卷持久化条目挂接到既有开发容器文档分组"),
    ("doc_devcontainer_config_named_volume_rebuild_persistence", "constrained_by", "doc_devcontainer_host_secret_skip_permissions_boundary", "持久化卷内凭证仍受主机秘密不挂载与仓库信任边界约束"),
    ("doc_devcontainer_host_secret_skip_permissions_boundary", "integrates_with", "doc_devcontainer_auth_settings_policy_network_egress_permission", "边界属于开发容器部署文档分组"),
    ("doc_devcontainer_host_secret_skip_permissions_boundary", "constrained_by", "doc_sandbox_filesystem_isolation", "容器文件系统隔离不能扩展为主机秘密隔离保证"),
    ("doc_config_diagnostic_inspection_command_chain", "integrates_with", "cli_safe_mode", "排障命令链与安全模式对照定位自定义配置来源"),
    ("doc_config_diagnostic_inspection_command_chain", "integrates_with", "mcp_protocol", "命令链检查 MCP 服务器配置与连接状态"),
    ("doc_config_diagnostic_inspection_command_chain", "integrates_with", "hook_lifecycle", "命令链检查当前会话已加载的 Hook 配置"),
    ("doc_config_diagnostic_inspection_command_chain", "integrates_with", "doc_settings_managed_source_status", "/status 与既有托管设置来源可见性锚点对齐"),
]

relation_labels = {
    "instance_of": "归类为",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology.get("instances", [])}
    relation_keys = {
        (rel["source_id"], rel["relation"], rel["target_id"])
        for rel in ontology.get("relations", [])
    }
    added_instances = 0
    added_relations = 0

    for instance in new_instances:
        if instance["id"] in instances:
            continue
        instances[instance["id"]] = instance
        added_instances += 1

    relations = list(ontology.get("relations", []))
    for source_id, relation, target_id, note in new_relations:
        if source_id not in instances or target_id not in instances:
            raise RuntimeError(f"missing anchor for relation {source_id} -> {relation} -> {target_id}")
        key = (source_id, relation, target_id)
        if key in relation_keys:
            continue
        source_label = instances[source_id]["label"]
        target_label = instances[target_id]["label"]
        relations.append(
            {
                "source_id": source_id,
                "source_label": source_label,
                "relation": relation,
                "relation_label": relation_labels[relation],
                "target_id": target_id,
                "target_label": target_label,
                "channel_or_note": note,
            }
        )
        relation_keys.add(key)
        added_relations += 1

    # instance_of edges are added explicitly after ordinary business relations.
    for instance in new_instances:
        source_id = f"class:{instance['class']}"
        target_id = instance["id"]
        key = (source_id, "instance_of", target_id)
        if key in relation_keys:
            continue
        relations.append(
            {
                "source_id": source_id,
                "source_label": source_id,
                "relation": "instance_of",
                "relation_label": relation_labels["instance_of"],
                "target_id": target_id,
                "target_label": instance["label"],
                "channel_or_note": "",
            }
        )
        relation_keys.add(key)
        added_relations += 1

    ontology["instances"] = list(instances.values())
    ontology["relations"] = relations
    ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
    os.chmod(ONTOLOGY, 0o600)
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(instances)} total_relations={len(relations)}")


if __name__ == "__main__":
    main()
