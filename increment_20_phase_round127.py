#!/usr/bin/env python3
"""Round127 (20 phase): Desktop Linux beta uncovered eligibility, package
lifecycle, keyring persistence and excluded-feature boundaries.
Deduped by instance id, label and relation triple against disk latest JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}
labels_by_id = {i["id"]: i["label"] for i in ont["instances"]}

DOC_LINUX = "https://code.claude.com/docs/en/desktop-linux"

# id, class, label, summary, license, anchors[(relation, target)], source, note
entries = [
    (
        "doc_desktop_linux_supported_distro_arch_boundary",
        "SecurityBoundary",
        "Desktop Linux beta 支持范围：Debian 系 Ubuntu 22.04+/Debian 12+，x86_64 或 arm64；非 Debian 发行版改用 CLI",
        "官方 Desktop Linux beta 要求 Debian 系发行版：Ubuntu 22.04 或更高，或 Debian 12 或更高；架构为 x86_64 或 arm64。满足要求的其他 Debian 系发行版可能运行但未经官方测试；Fedora、Arch 等非 Debian 发行版不在支持范围，应改用 CLI。Windows WSL2 场景安装 Windows 桌面应用，在发行版内部运行会话。该边界只记录官方支持面与不支持面，不代表发行版许可条款等价。",
        "official-public-docs-derived",
        [
            ("integrates_with", "doc_desktop_platform_installers"),
            ("constrained_by", "surface_desktop"),
        ],
        DOC_LINUX,
        "supported distro/arch eligibility; non-Debian falls back to CLI; WSL2 uses Windows app",
    ),
    (
        "doc_desktop_linux_apt_repo_package_lifecycle",
        "IntegrationArtifact",
        "Linux 桌面应用 apt 仓库安装、更新与卸载生命周期；应用在 Linux 上不自更新，更新走系统包管理",
        "通过 Anthropic apt 仓库安装：curl 下载 OpenPGP 签名密钥并以 gpg 校验（官方文档给出的公开指纹 31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE），注册 downloads.claude.ai/claude-desktop/apt/stable 仓库后 apt install claude-desktop。Linux 上桌面应用不自行更新，版本随 sudo apt update && sudo apt upgrade 或发行版图形更新器到达；apt remove claude-desktop 卸载并清理已注册的仓库条目与密钥，手动添加的仓库条目需另行删除。离线 .deb 安装可在 /etc/default/claude-desktop 置 CLAUDE_DESKTOP_ADD_REPO=\"false\" 跳过仓库注册；无仓库后 apt 不再交付新版本。",
        "official-public-docs-derived",
        [
            ("integrates_with", "doc_desktop_platform_installers"),
            ("integrates_with", "install_linux_pkg_manager"),
        ],
        DOC_LINUX,
        "apt repo + keyring, package claude-desktop, system-managed updates, uninstall cleanup, offline deb flag",
    ),
    (
        "doc_desktop_linux_keyring_signin_persistence_boundary",
        "SecurityBoundary",
        "Linux 桌面登录态保存在解锁的桌面密钥环；密钥环缺失、锁定或冲突时每次启动需重新登录",
        "Linux 桌面应用把登录态存入桌面密钥环（GNOME Keyring 或 KDE Wallet），密钥环须处于解锁状态。非 KDE Plasma 且未安装密钥环（--no-install-recommends 或精简镜像）时需安装 gnome-keyring；KDE Plasma 与 GNOME Keyring 同时安装会造成两套密钥环冲突，应移除多余的 GNOME Keyring；密钥环已安装但处于锁定状态时先解锁。不满足条件时登录态不持久保存，每次启动应用都要重新登录。",
        "official-public-docs-derived",
        [
            ("constrained_by", "surface_desktop"),
            ("integrates_with", "doc_desktop_platform_installers"),
        ],
        DOC_LINUX,
        "sign-in stored in unlocked desktop keyring; missing/locked/conflict causes re-sign-in each launch",
    ),
    (
        "doc_desktop_linux_beta_excluded_features_boundary",
        "SecurityBoundary",
        "Linux beta 暂缺功能边界：无 Computer Use、无语音 Dictation；原生 Wayland 全局快捷键依赖 GlobalShortcuts 门户；Fedora/RHEL 不支持",
        "官方列出的 Linux beta 尚未提供范围：Computer Use 应用与屏幕控制不可用；语音输入 Dictation 不在 Linux 桌面应用提供，应改用 CLI 语音听写；Quick Entry 全局快捷键在 X11 可用，原生 Wayland 上需要桌面环境的 GlobalShortcuts 门户；Fedora 与 RHEL 不在支持范围内，当前仅支持 Debian 系。未覆盖场景由 CLI 承担：CLI 运行同一 Claude Code 引擎并支持更广泛的 Linux 发行版。",
        "official-public-docs-derived",
        [
            ("constrained_by", "surface_desktop"),
            ("integrates_with", "doc_desktop_linux_cowork_kvm_qemu_requirement"),
        ],
        DOC_LINUX,
        "excluded: computer use, dictation, wayland hotkey portal; Fedora/RHEL unsupported; CLI covers wider distros",
    ),
]

# Validate anchors exist before writing.
batch_ids = {e[0] for e in entries}
anchor_ids = set(labels_by_id)
missing = sorted({t for _, _, _, _, _, anchors, _, _ in entries for _, t in anchors} - anchor_ids - batch_ids)
if missing:
    raise SystemExit(f"missing anchors: {missing}")

added_inst = 0
added_rel = 0
for iid, cls, label, summary, license_status, anchors, source, note in entries:
    if iid in existing or label in labels:
        continue
    inst = {
        "id": iid,
        "class": cls,
        "label": label,
        "license_status": license_status,
        "summary": summary,
        "sources": [source],
        "attributes": {"concept": label, "area": "desktop-linux-beta"},
    }
    ont["instances"].append(inst)
    existing[iid] = inst
    added_inst += 1
    for rel, target in anchors:
        triple = (iid, rel, target)
        if triple in triples:
            continue
        ont["relations"].append({
            "source_id": iid,
            "source_label": label,
            "relation": rel,
            "relation_label": "集成" if rel == "integrates_with" else "受边界约束",
            "target_id": target,
            "target_label": labels_by_id[target],
            "channel_or_note": note,
        })
        triples.add(triple)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont.get('boundaries', []))}")
