#!/usr/bin/env python3
"""30-minute phase round 2: add verified official scheduled-task, Remote Control, Desktop, SDK deployment and checkpoint boundary concepts."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
p = BASE / "claude_code_ontology.json"
d = json.loads(p.read_text(encoding="utf-8"))
inst = d["instances"]
rel = d["relations"]
by_id = {i["id"]: i for i in inst}
ids = set(by_id)
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}

routines = "https://code.claude.com/docs/en/routines"
remote = "https://code.claude.com/docs/en/remote-control"
desktop = "https://code.claude.com/docs/en/desktop"
sdk = "https://code.claude.com/docs/en/agent-sdk"
checkpoint = "https://code.claude.com/docs/en/checkpointing"

new = [
    {
        "id": "doc_routine_api_trigger",
        "class": "CIIntegration",
        "label": "定时任务 API trigger：外部程序调用触发运行",
        "license_status": "official-public-docs-derived",
        "summary": "官方 scheduled tasks 文档的 API trigger 配置：外部程序可通过 API 触发定时任务运行；触发方式与 schedule、GitHub trigger 分开建模。",
        "sources": [routines],
        "attributes": {"trigger_type": "api", "surface": "cloud scheduled task"},
    },
    {
        "id": "doc_routine_github_trigger",
        "class": "CIIntegration",
        "label": "定时任务 GitHub trigger：仓库事件触发运行",
        "license_status": "official-public-docs-derived",
        "summary": "官方 scheduled tasks 文档的 GitHub trigger：按支持的仓库事件与 PR 过滤条件触发任务；区别于 API 调用和定时 schedule。",
        "sources": [routines],
        "attributes": {"trigger_type": "github", "filters": ["supported events", "pull request filters"]},
    },
    {
        "id": "doc_routine_repo_branch_permission_boundary",
        "class": "PermissionBoundary",
        "label": "定时任务仓库与分支权限边界",
        "license_status": "official-public-docs-derived",
        "summary": "定时任务运行受连接仓库与分支权限约束；GitHub 连接规则作用于 GitHub 访问，自托管运行提供的 Git 凭证按对应权限检查。",
        "sources": [routines],
        "attributes": {"scope": "repository and branch access"},
    },
    {
        "id": "doc_routine_connected_connectors",
        "class": "Protocol",
        "label": "定时任务使用的已连接 claude.ai 连接器",
        "license_status": "official-public-docs-derived",
        "summary": "任务运行时可调用纳入配置的已连接 MCP/连接器，从外部服务读取或写入数据；本地 CLI 添加的 MCP 服务器与账号连接器需区分。",
        "sources": [routines],
        "attributes": {"connector_scope": "connected claude.ai integrations"},
    },
    {
        "id": "doc_remote_trusted_devices",
        "class": "SecurityBoundary",
        "label": "Remote Control Trusted Devices 受信设备登记边界",
        "license_status": "official-public-docs-derived",
        "summary": "Remote Control 的 Trusted Devices 机制管理已登记设备；团队或组织可启用该策略，成员可见范围与设备登记管理按官方文档边界执行。",
        "sources": [remote],
        "attributes": {"mechanism": "trusted device enrollment", "applies_to": ["Team", "Enterprise organization"]},
    },
    {
        "id": "doc_desktop_code_tab_surface",
        "class": "Surface",
        "label": "Claude Desktop Code tab 会话界面",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Desktop 文档：Claude Code 在桌面应用中位于 Code tab；每个对话是独立会话，拥有独立聊天历史与项目文件夹，侧边栏可并行列出会话。",
        "sources": [desktop],
        "attributes": {"host_app": "Claude Desktop", "tab": "Code"},
    },
    {
        "id": "doc_desktop_platform_installers",
        "class": "Product",
        "label": "Claude Desktop 平台安装包：macOS / Windows / Linux beta",
        "license_status": "proprietary-all-rights-reserved",
        "summary": "官方 Desktop 下载条目覆盖 macOS Universal（Intel 与 Apple Silicon）、Windows x64、Windows ARM64 安装器，以及 Linux beta 的 apt/.deb 包；安装包分发条款不等同于开源许可。",
        "sources": [desktop],
        "attributes": {"platforms": ["macOS Universal", "Windows x64", "Windows ARM64", "Linux beta apt/deb"]},
    },
    {
        "id": "doc_sdk_hosting_deployment",
        "class": "AgentSDK",
        "label": "Agent SDK Hosting：宿主应用部署位置",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Agent SDK Deployment 分组下的 Hosting 条目：描述把 SDK 代理应用部署到宿主环境的位置与部署主题；SDK 库许可边界不覆盖模型服务与 Claude Code 二进制。",
        "sources": [sdk],
        "attributes": {"deployment_section": "Hosting the Agent SDK"},
    },
    {
        "id": "doc_sdk_secure_deployment",
        "class": "SecurityBoundary",
        "label": "Agent SDK Securely deploying AI agents 部署安全边界",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Agent SDK Deployment 分组下的安全部署条目：面向生产 AI 代理应用的部署安全约束；权限、Hook、会话与工具边界仍需在宿主应用内按 SDK 能力配置。",
        "sources": [sdk],
        "attributes": {"deployment_section": "Securely deploying AI agents"},
    },
    {
        "id": "doc_checkpoint_external_changes_not_tracked",
        "class": "Session",
        "label": "检查点边界：外部与并发会话改动不被跟踪",
        "license_status": "official-public-docs-derived",
        "summary": "官方 Checkpointing 限制：会话外部修改以及其他并发会话造成的改动不纳入 Claude 文件编辑检查点；恢复时不能依赖检查点还原这些外部改动。",
        "sources": [checkpoint],
        "attributes": {"boundary": "external and concurrent-session changes excluded"},
    },
]

links = [
    ("doc_routine_api_trigger", "depends_on", "sched_cloud", "API 触发作用于云端定时任务运行"),
    ("doc_routine_github_trigger", "depends_on", "sched_cloud", "GitHub 触发作用于云端定时任务运行"),
    ("doc_routine_github_trigger", "integrates_with", "tool_cron_remote", "仓库事件触发与远程任务触发工具口径衔接"),
    ("doc_routine_repo_branch_permission_boundary", "constrained_by", "doc_routine_github_trigger", "GitHub 触发运行先受仓库与分支权限边界约束"),
    ("doc_routine_connected_connectors", "integrates_with", "doc_routine_api_trigger", "任务运行可使用已连接连接器读取或写入外部服务"),
    ("doc_routine_connected_connectors", "integrates_with", "doc_routine_github_trigger", "GitHub 触发的任务同样受连接器配置范围约束"),
    ("doc_remote_trusted_devices", "constrained_by", "chan_remote_control", "受信设备登记是 Remote Control 连接安全边界的一部分"),
    ("doc_desktop_code_tab_surface", "integrates_with", "surface_desktop", "Code tab 是桌面应用内的 Claude Code 会话表面"),
    ("doc_desktop_platform_installers", "bundles", "surface_desktop", "平台安装包分发桌面应用表面；安装包本身为专有分发制品"),
    ("doc_sdk_hosting_deployment", "depends_on", "agent_sdk_python", "Hosting 部署主题挂靠 Python Agent SDK 锚点；TypeScript SDK 同理适用"),
    ("doc_sdk_secure_deployment", "constrained_by", "agent_sdk_python", "生产部署安全边界约束 SDK 代理宿主应用"),
    ("doc_checkpoint_external_changes_not_tracked", "constrained_by", "session_checkpoint", "外部改动排除在检查点跟踪与恢复范围之外"),
    ("doc_checkpoint_external_changes_not_tracked", "integrates_with", "checkpoint_limits", "补充既有检查点限制中外部改动不完整还原的口径"),
]

relation_labels = {
    "instance_of": "instance of",
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
    "bundles": "捆绑",
}

added_inst = 0
added_rel = 0
for item in new:
    if item["id"] in ids:
        continue
    inst.append(item)
    ids.add(item["id"])
    by_id[item["id"]] = item
    added_inst += 1
    triple = ("class:" + item["class"], "instance_of", item["id"])
    if triple not in triples:
        rel.append(
            {
                "source_id": "class:" + item["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": item["id"],
                "target_label": item["label"],
                "source_label": item["class"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            }
        )
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    if sid not in by_id or tid not in by_id:
        continue
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si, ti = by_id[sid], by_id[tid]
    rel.append(
        {
            "source_id": sid,
            "relation": prop,
            "relation_label": relation_labels.get(prop, prop),
            "target_id": tid,
            "target_label": ti["label"],
            "source_label": si["label"],
            "channel_or_note": note,
        }
    )
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel} total_instances={len(inst)} total_relations={len(rel)}")
