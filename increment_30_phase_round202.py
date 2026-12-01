#!/usr/bin/env python3
"""Phase 30 round 202: incremental Linux desktop install/diagnosis entries.

Re-reads the on-disk ontology, dedupes by instance id and relation triple,
appends only official-public-docs-derived entries with closed relations.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
INSTALLERS = "doc_desktop_platform_installers"
SOURCE = "https://code.claude.com/docs/en/desktop-linux"

NEW_INSTANCES = [
    {
        "id": "doc_desktop_linux_manual_deb_package_install_fallback",
        "class": "IntegrationArtifact",
        "label": "Linux 桌面应用离线 .deb 包池直装回退路径；apt 仓库不可用时按架构从 Packages 索引取最新包",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Desktop Linux 文档：无法通过 apt 仓库安装时，可直接从仓库 package pool 下载 .deb；命令先在仓库 Packages 索引中按当前架构查找最新 claude-desktop 包文件名并下载到当前目录。若报 “Remote file name has no length”，说明索引未返回包路径：可能网络阻断 downloads.claude.ai，或该架构无对应包；需确认网络可达与架构匹配。本条目只记录官方安装回退路径与失败诊断边界，不收录内部打包结构。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "Linux 桌面应用离线 .deb 包池直装回退路径；apt 仓库不可用时按架构从 Packages 索引取最新包",
            "area": "desktop-linux-beta",
        },
    },
    {
        "id": "doc_desktop_linux_apt_missing_package_diagnosis",
        "class": "SecurityBoundary",
        "label": "apt 报 Unable to locate package claude-desktop 的仓库注册、更新、架构与网络诊断边界",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Desktop Linux 文档：E: Unable to locate package claude-desktop 表示 apt 未找到已添加仓库。诊断顺序：添加仓库后须先 sudo apt update；检查 /etc/apt/sources.list.d/claude-desktop.list 是否写入 deb 行；dpkg --print-architecture 须为 amd64 或 arm64，仓库不为其他架构发布包；再次 apt update 查看 downloads.claude.ai 相关网络或密钥错误。本边界只列官方诊断顺序，不绕过签名校验或私有仓库配置。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "apt 报 Unable to locate package claude-desktop 的仓库注册、更新、架构与网络诊断边界",
            "area": "desktop-linux-beta",
        },
    },
    {
        "id": "doc_desktop_linux_unmet_dependencies_diagnosis",
        "class": "SecurityBoundary",
        "label": "apt 未满足依赖诊断：libc6 版本过旧对应发行版过旧；架构后缀不符对应错架构 .deb",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Desktop Linux 文档：报 unmet dependencies / unsatisfied dependencies 时按命名依赖判断：libc6 (>=2.34) 表示发行版旧于包支持范围（Ubuntu 20.04 为 libc6 2.31），应升级到 Ubuntu 22.04+ 或 Debian 12+；缺失依赖以 :amd64 / :arm64 后缀显示不可安装，说明下载了与本机架构不符的 .deb，应按 dpkg --print-architecture 取匹配包，或改用 apt 仓库由其选择架构。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "apt 未满足依赖诊断：libc6 版本过旧对应发行版过旧；架构后缀不符对应错架构 .deb",
            "area": "desktop-linux-beta",
        },
    },
    {
        "id": "doc_desktop_linux_root_launch_sandbox_boundary",
        "class": "SecurityBoundary",
        "label": "Linux 桌面应用禁止 root 启动：无 --no-sandbox 时退出，须以普通用户运行",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Desktop Linux 文档：若 claude-desktop 以 root 启动并退出 “Running as root without --no-sandbox is not supported”，应改用普通用户登录后启动应用；官方路径不支持以 root 运行桌面应用。本边界记录运行身份要求，不提供关闭沙箱或以 root 绕过的步骤。",
        "sources": [SOURCE],
        "attributes": {
            "concept": "Linux 桌面应用禁止 root 启动：无 --no-sandbox 时退出，须以普通用户运行",
            "area": "desktop-linux-beta",
        },
    },
]

RELATION_NOTES = {
    "doc_desktop_linux_manual_deb_package_install_fallback": "manual .deb fallback from package pool; Packages-index lookup by architecture; no-length failure means unreachable index or no package for arch",
    "doc_desktop_linux_apt_missing_package_diagnosis": "Unable-to-locate-package diagnosis: apt update after repo add, sources.list.d entry, amd64/arm64 arch, downloads.claude.ai network/key errors",
    "doc_desktop_linux_unmet_dependencies_diagnosis": "unmet-dependencies diagnosis: libc6 >=2.34 means OS too old; :arch suffix mismatch means wrong-architecture .deb",
    "doc_desktop_linux_root_launch_sandbox_boundary": "desktop app must launch as a regular user; root launch exits with no-sandbox message; no sandbox-disable bypass recorded",
}


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_inst = {i["id"]: i for i in ontology["instances"]}
    existing_triples = {
        (r["source_id"], r["relation"], r["target_id"]) for r in ontology["relations"]
    }

    installer = next(
        i for i in ontology["instances"] if i["id"] == INSTALLERS
    )
    installer_label = installer["label"]

    added_inst = 0
    added_rel = 0
    for inst in NEW_INSTANCES:
        if inst["id"] in existing_inst:
            continue
        ontology["instances"].append(inst)
        existing_inst[inst["id"]] = inst
        added_inst += 1
        triple = (inst["id"], "integrates_with", INSTALLERS)
        if triple not in existing_triples:
            ontology["relations"].append(
                {
                    "source_id": inst["id"],
                    "source_label": inst["label"],
                    "relation": "integrates_with",
                    "relation_label": "集成",
                    "target_id": INSTALLERS,
                    "target_label": installer_label,
                    "channel_or_note": RELATION_NOTES[inst["id"]],
                }
            )
            existing_triples.add(triple)
            added_rel += 1

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"added instances={added_inst} relations={added_rel}")
    print(
        "totals:",
        len(ontology["instances"]),
        len(ontology["relations"]),
        len(ontology["boundaries"]),
    )


if __name__ == "__main__":
    main()
