#!/usr/bin/env python3
"""Phase 20 round 209: missing plugin marketplace troubleshooting boundaries."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"
TROUBLE = "https://code.claude.com/docs/en/plugins/troubleshooting.md"
CREATE = "https://code.claude.com/docs/en/plugins/create.md"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
by_id = {i["id"]: i for i in instances}
existing_ids = set(by_id)
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
anchors = [
    "plugin_marketplace",
    "fix_plugin_marketplace_ssh_git_ssh_command",
    "doc_plugin_manifest_userconfig_channels_env_root_variable",
    "doc_marketplace_host_source_git_url_json_directory",
    "env_plugin_seed_dir_container",
]
missing = [a for a in anchors if a not in by_id]
if missing:
    raise SystemExit(f"missing anchors: {missing}")

REL_LABELS = {
    "instance_of": "归类为实例",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

new_instances = [
    {
        "id": "doc_plugin_marketplace_missing_manifest_file",
        "class": "SecurityBoundary",
        "label": "Marketplace clone/download missing `.claude-plugin/marketplace.json`; add fails until owner places the manifest or publisher exposes the exact source",
        "license_status": "official-public-document",
        "summary": "官方插件市场排障文档：Claude Code 克隆或下载市场后，若预期路径内没有 `.claude-plugin/marketplace.json`，添加命令会报告 Marketplace file not found。默认位置为仓库根目录 `.claude-plugin/marketplace.json`；市场所有者需把清单放到预期位置后重新添加，外部使用者则应向发布者索取实际发布的来源。条目记录清单缺失位置与排障边界，不收录私有仓库内容。",
        "sources": [TROUBLE],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-marketplace-missing-manifest", "provenance_timestamp": now},
    },
    {
        "id": "doc_plugin_marketplace_ssh_host_key_unknown",
        "class": "SecurityBoundary",
        "label": "SSH marketplace clone uses StrictHostKeyChecking=yes: unknown host key is refused; changed key needs removal, or public repos can use an HTTPS URL",
        "license_status": "official-public-document",
        "summary": "官方插件市场排障文档：经 SSH 添加市场时，未连接过的主机因主机密钥未接受而克隆失败；主机密钥变更时错误指向需要移除旧密钥。Claude Code 以 StrictHostKeyChecking=yes 克隆，不会自动接受指纹；先在终端连接接受指纹后重试，公开仓库也可改用 HTTPS URL 避开 SSH。条目记录主机密钥确认边界，不记录私钥、已知主机文件内容或绕过主机校验的步骤。",
        "sources": [TROUBLE],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-marketplace-ssh-host-key", "provenance_timestamp": now},
    },
    {
        "id": "doc_plugin_root_windows_git_bash_path_separator",
        "class": "SecurityBoundary",
        "label": "Windows Git Bash plugin hooks receive `${CLAUDE_PLUGIN_ROOT}` with forward slashes; scripts needing backslashes must use exec form or PowerShell shell",
        "license_status": "official-public-document",
        "summary": "官方插件排障文档：Windows 上经 Git Bash 运行的 shell-form Hook 收到的 `${CLAUDE_PLUGIN_ROOT}` 为 `C:/Users/...` 形式，而不是反斜杠路径；这样传递是为了避免 Bash 把反斜杠识别为转义。Bash 内建命令、MSYS 工具和原生 Windows 二进制均可接受斜杠形式；需要反斜杠的脚本应改为直接传 args 数组的 exec-form Hook，或使用 PowerShell shell 配置。条目记录跨 Windows/Git Bash 路径分隔符边界，不修改插件路径本身。",
        "sources": [TROUBLE, CREATE],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-root-windows-gitbash-separator", "provenance_timestamp": now},
    },
    {
        "id": "doc_plugin_url_marketplace_relative_source_refused",
        "class": "SecurityBoundary",
        "label": "URL-based marketplace downloads only marketplace.json; plugin relative source paths are not fetched and are refused as outside the marketplace directory",
        "license_status": "official-public-document",
        "summary": "官方插件市场排障文档：用户通过 `https://example.com/marketplace.json` URL 添加市场时，Claude Code 只下载 marketplace.json，不会再从该服务器按相对路径拉取插件文件；`./plugins/my-plugin` 这类相对 source 会报市场条目路径未留在市场目录内，已安装插件也可能以 Plugin source path refused 无法加载。市场条目应提供可独立获取的来源，例如 GitHub 仓库；若使用相对路径，市场需托管在 Git 仓库并以仓库 URL 添加。条目记录来源获取边界，不推断未公开的服务器目录。",
        "sources": [TROUBLE],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-url-marketplace-relative-source", "provenance_timestamp": now},
    },
    {
        "id": "doc_plugin_marketplace_seed_managed_readonly",
        "class": "PermissionBoundary",
        "label": "Seed-managed marketplace from `CLAUDE_CODE_PLUGIN_SEED_DIR` is read-only; bulk update skips it and content changes require the seed-image maintainer",
        "license_status": "official-public-document",
        "summary": "官方插件市场排障文档：操作员通过 `CLAUDE_CODE_PLUGIN_SEED_DIR` 预置的市场属于种子管理市场，Claude Code 将其视为只读；批量 marketplace update 会跳过该市场并继续更新其他市场。要改变市场内容，需要维护种子镜像的人员更新预置镜像。条目记录组织种子市场的只读更新边界与责任归属，不记录容器内部目录结构以外的私有构建细节。",
        "sources": [TROUBLE],
        "attributes": {"origin": "official-public-docs", "topic": "plugin-marketplace-seed-managed-readonly", "provenance_timestamp": now},
    },
]

planned = [
    ("class:SecurityBoundary", "instance_of", "doc_plugin_marketplace_missing_manifest_file"),
    ("doc_plugin_marketplace_missing_manifest_file", "integrates_with", "plugin_marketplace"),
    ("plugin_marketplace", "constrained_by", "doc_plugin_marketplace_missing_manifest_file"),

    ("class:SecurityBoundary", "instance_of", "doc_plugin_marketplace_ssh_host_key_unknown"),
    ("doc_plugin_marketplace_ssh_host_key_unknown", "integrates_with", "plugin_marketplace"),
    ("doc_plugin_marketplace_ssh_host_key_unknown", "integrates_with", "fix_plugin_marketplace_ssh_git_ssh_command"),
    ("plugin_marketplace", "constrained_by", "doc_plugin_marketplace_ssh_host_key_unknown"),

    ("class:SecurityBoundary", "instance_of", "doc_plugin_root_windows_git_bash_path_separator"),
    ("doc_plugin_root_windows_git_bash_path_separator", "integrates_with", "plugin_marketplace"),
    ("doc_plugin_root_windows_git_bash_path_separator", "integrates_with", "doc_plugin_manifest_userconfig_channels_env_root_variable"),

    ("class:SecurityBoundary", "instance_of", "doc_plugin_url_marketplace_relative_source_refused"),
    ("doc_plugin_url_marketplace_relative_source_refused", "integrates_with", "plugin_marketplace"),
    ("doc_plugin_url_marketplace_relative_source_refused", "integrates_with", "doc_marketplace_host_source_git_url_json_directory"),
    ("plugin_marketplace", "constrained_by", "doc_plugin_url_marketplace_relative_source_refused"),

    ("class:PermissionBoundary", "instance_of", "doc_plugin_marketplace_seed_managed_readonly"),
    ("doc_plugin_marketplace_seed_managed_readonly", "integrates_with", "plugin_marketplace"),
    ("doc_plugin_marketplace_seed_managed_readonly", "integrates_with", "env_plugin_seed_dir_container"),
    ("plugin_marketplace", "constrained_by", "doc_plugin_marketplace_seed_managed_readonly"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    by_id[inst["id"]] = inst
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"])
    added_inst += 1

added_rel = 0
for src, rel, tgt in planned:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if not src.startswith("class:") and src not in by_id:
        raise SystemExit(f"dangling source: {triple}")
    if tgt not in by_id:
        raise SystemExit(f"dangling target: {triple}")
    relations.append({
        "source_id": src,
        "source_label": src if src.startswith("class:") else by_id[src]["label"],
        "relation": rel,
        "relation_label": REL_LABELS[rel],
        "target_id": tgt,
        "target_label": by_id[tgt]["label"],
        "channel_or_note": "official Claude Code plugin troubleshooting documentation",
    })
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps({
    "ontology": data["ontology"],
    "instances": instances,
    "relations": relations,
    "boundaries": data["boundaries"],
}, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel} total instances={len(instances)} relations={len(relations)}")
