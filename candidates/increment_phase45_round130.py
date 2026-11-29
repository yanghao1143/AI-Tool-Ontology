#!/usr/bin/env python3
"""Round130 (45-min phase): increment official-doc concepts not yet in ontology.

Sources: github-enterprise-server.md, settings.md, claude-directory.md
(https://code.claude.com/docs/en). Dedupes by instance id, label and triple.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
JSON_PATH = BASE / "claude_code_ontology.json"

DOC_GHES = "https://code.claude.com/docs/en/github-enterprise-server.md"
DOC_SETTINGS = "https://code.claude.com/docs/en/settings.md"
DOC_DIR = "https://code.claude.com/docs/en/claude-directory.md"

NEW_INSTANCES = [
    {
        "id": "doc_ghes_admin_owner_app_manifest_guided_or_manual_setup",
        "class": "CIIntegration",
        "label": "GHES 管理员接入：Owner 角色、引导式 GitHub App manifest 与被阻断跳转后的手动安装流程",
        "license_status": "official-public-docs-derived",
        "summary": "官方 GHES 接入流程：连接实例须为 Claude 组织 Owner 或 Primary Owner，并具备在 GHES 上创建 GitHub App 的权限。引导式安装从 Organization settings > Git providers 发起，填写至多 20 字符显示名与 GHES 主机名（可选私钥 CA 证书），浏览器跳转 GHES 按预填 manifest 一键创建 GitHub App，凭据自动保存；随后在 GHES App 页面把 App 安装到所需仓库或组织。网络阻断跳转流时改用手动安装：在 GHES 自建 GitHub App（沿用同一套权限与订阅事件），表单录入显示名、主机名与端口、App ID、client ID、client secret、webhook secret、私钥及可选 CA 证书与只读副本主机名；保存后 Claude 生成 webhook URL，复制回填到 GHES App 的 webhook 设置并使用同一 webhook secret。",
        "sources": [DOC_GHES],
        "attributes": {"area": "github-enterprise-server", "doc_key": "admin-owner-app-manifest-guided-or-manual-setup"},
    },
    {
        "id": "doc_ghes_marketplace_credential_surface_boundary",
        "class": "SecurityBoundary",
        "label": "GHES 托管插件市场凭据按接入面分流（CLI/本机 git 凭据、组织 GitHub App、用户个人连接、云沙箱不可靠）",
        "license_status": "official-public-docs-derived",
        "summary": "GHES 托管插件市场的凭据随接入面分流：Claude Code CLI/桌面端与托管设置 extraKnownMarketplaces 复用本机现有 git 凭据克隆仓库；claude.ai 组织插件设置由 Owner 选择 GHES 实例，后端用组织 GitHub App 拉取同步，用户侧无需各自连接（添加时 Owner 本人仍须已连接自己的 GHES 账号做访问检查，App 须已安装到市场仓库）；claude.ai 用户设置由提交用户本人的 GHES 账号连接拉取；云会话沙箱仅在会话仓库与市场处于同一实例时可达 GHES，不同主机不可达、同实例安装也可能失败，不建议用于 GHES 市场。组织管理员接入不替个人用户建立账号连接；用户设置添加的市场要求本人先连接 GHES。owner/repo 简写恒指向 github.com，GHES 市场必须使用完整 git URL，官方推荐 HTTPS。",
        "sources": [DOC_GHES],
        "attributes": {"area": "github-enterprise-server", "doc_key": "marketplace-credential-per-surface-boundary"},
    },
    {
        "id": "doc_settings_precedence_single_value_highest_lists_merge",
        "class": "Capability",
        "label": "设置优先级合并规则：单值键取最高层级取值，列表键跨文件合并（如 permissions.allow）",
        "license_status": "official-public-docs-derived",
        "summary": "官方设置文档区分两类键在优先级栈中的合并行为：单值键（例如 model）取优先级最高层级的取值；列表键（例如 permissions.allow）跨各设置文件合并而非相互覆盖。层级自高向低包含托管设置、--settings 命令行参数、.claude/settings.local.json、.claude/settings.json 与 ~/.claude/settings.json；多数编辑对运行中会话生效。边界上 CLAUDE.md 属于模型解读的项目指引，settings.json 中的权限规则与 hook 由宿主强制执行。",
        "sources": [DOC_SETTINGS, DOC_DIR],
        "attributes": {"area": "settings", "doc_key": "precedence-single-value-highest-lists-merge"},
    },
]

NEW_RELATIONS = [
    (
        "doc_ghes_admin_owner_app_manifest_guided_or_manual_setup",
        "integrates_with",
        "doc_ghes_feature_support_matrix",
        "official docs: GHES admin setup anchored to GHES feature support matrix",
    ),
    (
        "doc_ghes_admin_owner_app_manifest_guided_or_manual_setup",
        "integrates_with",
        "doc_ghes_github_app_permissions_events",
        "official docs: guided/manual setup reuses the documented GHES App permissions and events",
    ),
    (
        "doc_ghes_marketplace_credential_surface_boundary",
        "integrates_with",
        "doc_ghes_feature_support_matrix",
        "official docs: GHES marketplace boundary anchored to GHES feature support matrix",
    ),
    (
        "doc_ghes_marketplace_credential_surface_boundary",
        "integrates_with",
        "doc_marketplace_host_source_git_url_json_directory",
        "official docs: marketplace host source classification alongside GHES credential boundary",
    ),
    (
        "doc_settings_precedence_single_value_highest_lists_merge",
        "integrates_with",
        "settings_precedence",
        "official docs: precedence merge rules anchored to settings precedence grouping",
    ),
]


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    inst_by_id = {i["id"]: i for i in data["instances"]}
    labels = {i.get("label", "") for i in data["instances"]}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

    added_inst, added_rel = 0, 0
    for inst in NEW_INSTANCES:
        if inst["id"] in inst_by_id or inst["label"] in labels:
            continue
        data["instances"].append(inst)
        inst_by_id[inst["id"]] = inst
        labels.add(inst["label"])
        added_inst += 1

    for src, rel, tgt, note in NEW_RELATIONS:
        triple = (src, rel, tgt)
        if triple in triples or src not in inst_by_id or tgt not in inst_by_id:
            continue
        data["relations"].append(
            {
                "source_id": src,
                "source_label": inst_by_id[src]["label"],
                "relation": rel,
                "relation_label": rel,
                "target_id": tgt,
                "target_label": inst_by_id[tgt]["label"],
                "channel_or_note": note,
            }
        )
        triples.add(triple)
        added_rel += 1

    JSON_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_inst} relations={added_rel}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])}")


if __name__ == "__main__":
    main()
