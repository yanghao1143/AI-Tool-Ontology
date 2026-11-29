#!/usr/bin/env python3
"""Round128 (30-min phase): increment Chrome official-doc concepts not yet in ontology.

Source: https://code.claude.com/docs/en/chrome (official public docs).
Dedupes by instance id, label and (source, relation, target) triple against disk JSON.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
JSON_PATH = BASE / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en/chrome"

NEW_INSTANCES = [
    {
        "id": "doc_chrome_tab_group_close_lifecycle",
        "class": "Capability",
        "label": "Chrome 标签组会话结束关闭生命周期（Tab group close lifecycle）",
        "license_status": "official-public-docs-derived",
        "summary": "本地会话中扩展把浏览器任务标签归入与会话绑定的标签组：执行 /clear 会关闭标签组及打开页面，除非仍有跨 clear 存活的任务在运行；/resume、退出会话，或有存活任务时执行 /clear，则仅关闭只剩空新标签页的组，用户仍在阅读的页面保留。",
        "sources": [DOC],
        "attributes": {"area": "chrome", "doc_key": "tab-group-close-lifecycle"},
    },
    {
        "id": "doc_chrome_install_prompt_choices",
        "class": "Capability",
        "label": "Chrome 扩展安装提示三选项（Install extension / Not now / Don't ask again）",
        "license_status": "official-public-docs-derived",
        "summary": "交互会话未检测到扩展时弹出 “Claude wants to use your browser” 提示，每会话至多一次：Install extension 打开扩展安装页并引导设置，连接后在同会话启用浏览器工具；Not now 不带浏览器工具继续，后续会话可再问；Don't ask again 停止提示，仍可经 /chrome 设置。组织经 deniedMcpServers 阻断 claude-in-chrome，或 managed-mcp.json 未放行 Chrome 时，提示不出现。",
        "sources": [DOC],
        "attributes": {"area": "chrome", "doc_key": "install-prompt-choices"},
    },
    {
        "id": "doc_chrome_file_upload_boundary",
        "class": "SecurityBoundary",
        "label": "Chrome 文件上传边界（大小 / 硬链接 / 凭证文件名）",
        "license_status": "official-public-docs-derived",
        "summary": "浏览器动作上传本地文件须会话允许读取该文件，拒绝 Read 的权限规则同时阻断上传；单次上传合计不超过 10 MB；拒绝含多个硬链接的文件（常见于 node_modules 等包管理器存储），需复制副本再上传；拒绝名称或目录属于凭证存放位置的文件（.env、.pem、.key、.ssh 等）；该凭证文件名拒绝规则需 Claude Code v2.1.293 或更高版本。",
        "sources": [DOC],
        "attributes": {"area": "chrome", "doc_key": "file-upload-boundary"},
    },
    {
        "id": "doc_chrome_native_messaging_host_config",
        "class": "IntegrationArtifact",
        "label": "Chrome 原生消息宿主配置文件（Native messaging host configuration）",
        "license_status": "official-public-docs-derived",
        "summary": "首次启用 Chrome 集成时安装原生消息宿主配置文件，浏览器启动时读取；首次未检测到扩展需重启 Chrome 加载配置。连接提示标签页仅首次安装打开，后续切换构建或配置目录重写配置不会重新打开；各浏览器与操作系统路径独立（macOS/Linux 配置目录、Windows 注册表项）。",
        "sources": [DOC],
        "attributes": {"area": "chrome", "doc_key": "native-messaging-host-config"},
    },
    {
        "id": "doc_chrome_project_settings_cfc_ignored",
        "class": "PermissionBoundary",
        "label": "项目设置内 CFC 开关被忽略边界（Project settings CFC ignored）",
        "license_status": "official-public-docs-derived",
        "summary": "项目目录 .claude/settings.json 或 settings.local.json 的 env 中 CLAUDE_CODE_ENABLE_CFC=1 不被应用：检出的仓库不得连接本机浏览器；要启用须在 shell 启动 claude --chrome，或在提示中经 /chrome 设为默认开启；移除该行可消除对应警告。",
        "sources": [DOC],
        "attributes": {"area": "chrome", "doc_key": "project-settings-cfc-ignored"},
    },
    {
        "id": "doc_chrome_browser_compatibility",
        "class": "Capability",
        "label": "Chrome 集成浏览器兼容范围（Chrome / Edge / 其他 Chromium）",
        "license_status": "official-public-docs-derived",
        "summary": "集成支持 Google Chrome 与 Microsoft Edge；也能检测扩展并在 Brave、Arc、Vivaldi、Opera 等其他 Chromium 系浏览器中建立连接；官方未列入兼容范围的浏览器不受支持。",
        "sources": [DOC],
        "attributes": {"area": "chrome", "doc_key": "browser-compatibility"},
    },
]

ANCHOR = "chrome_integration"
NEW_RELATIONS = [
    (inst["id"], "integrates_with", ANCHOR, "official docs: chrome")
    for inst in NEW_INSTANCES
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
        if triple in triples or src not in inst_by_id:
            continue
        data["relations"].append(
            {
                "source_id": src,
                "source_label": inst_by_id[src]["label"],
                "relation": rel,
                "relation_label": "集成",
                "target_id": tgt,
                "target_label": inst_by_id[tgt]["label"],
                "channel_or_note": note,
            }
        )
        triples.add(triple)
        added_rel += 1

    JSON_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"added instances={added_inst} relations={added_rel}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])}")


if __name__ == "__main__":
    main()
