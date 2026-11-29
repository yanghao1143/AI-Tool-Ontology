#!/usr/bin/env python3
"""Round120 (15 phase): add uncovered Remote Control, computer-use, WSL,
checkpointing and common-workflow documentation concepts. Deduped by id,
label and triple against disk latest JSON."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

DOC_RC = "https://code.claude.com/docs/en/remote-control"
DOC_CU = "https://code.claude.com/docs/en/computer-use"
DOC_WSL = "https://code.claude.com/docs/en/desktop-wsl"
DOC_CP = "https://code.claude.com/docs/en/checkpointing"
DOC_WF = "https://code.claude.com/docs/en/common-workflows"
DOC_CHROME = "https://code.claude.com/docs/en/chrome"

# (id, class, label, summary, license, anchor, relation, source, note)
entries = [
    # --- Remote Control operational workflow sections ---
    (
        "doc_rc_start_session",
        "Product",
        "Start a Remote Control session：CLI / 应用发起本地会话的遥控连接",
        "官方 Remote Control 文档启动小节：在 CLI 或 Claude 应用中发起 Remote Control，把本机运行的本地会话暴露给手机、平板或浏览器连接；会话本体仍运行在本机，连接通道与云会话分开。",
        "official-public-documentation-entry",
        "chan_remote_control",
        "exposes",
        DOC_RC,
        "remote-control start session workflow",
    ),
    (
        "doc_rc_connection_status",
        "Capability",
        "Check connection status：查看 Remote Control 会话连接状态",
        "官方 Remote Control 文档：提供连接状态查看入口，用于判断本机会话与已连接设备之间的链路是否在线；状态只反映遥控通道，不替代云会话运行状态。",
        "official-public-documentation-entry",
        "chan_remote_control",
        "integrates_with",
        DOC_RC,
        "remote-control connection status check",
    ),
    (
        "doc_rc_connected_device_view",
        "Session",
        "What connected devices see：已连接设备可见的会话内容范围",
        "官方 Remote Control 文档：连接到本机会话的其他设备可看到会话对话与操作内容；可见范围、附件与终端专用命令的限制另由 Mobile / Remote Control 边界条目记录。",
        "official-public-documentation-entry",
        "chan_remote_control",
        "integrates_with",
        DOC_RC,
        "connected device visibility scope",
    ),
    (
        "doc_rc_fork_session_from_browser",
        "Session",
        "Fork a session from your browser：浏览器端从会话分叉",
        "官方 Remote Control 文档：可在浏览器中对已连接会话执行分叉；分叉后的会话以后台会话在本机运行，分叉命名与后台运行边界由既有 fork 条目记录。",
        "official-public-documentation-entry",
        "chan_remote_control",
        "integrates_with",
        DOC_RC,
        "browser fork remote-control session",
    ),
    (
        "doc_rc_enable_for_all_sessions",
        "PermissionBoundary",
        "Enable Remote Control for all sessions：对全部会话启用遥控",
        "官方 Remote Control 文档：可配置为对所有会话启用 Remote Control，而不仅是单次会话；启用范围、组织策略禁用与受信设备要求另由对应边界条目记录。",
        "official-public-documentation-entry",
        "chan_remote_control",
        "constrained_by",
        DOC_RC,
        "enable remote control for all sessions",
    ),
    (
        "doc_rc_resume_after_server_stop",
        "Session",
        "Resume sessions after stopping the server：服务端停止后恢复遥控会话",
        "官方 Remote Control 文档：Remote Control 服务停止后，会话可在重新连接时恢复；恢复沿用既有会话与历史上下文，不同于新建云会话。",
        "official-public-documentation-entry",
        "chan_remote_control",
        "integrates_with",
        DOC_RC,
        "resume remote-control session after server stop",
    ),
    (
        "doc_rc_default_spawn_mode_project",
        "Capability",
        "Set the default spawn mode for a project：项目级默认派生模式",
        "官方 Remote Control 文档：可为项目设置默认会话派生（spawn）模式；该项目级默认与单会话选择、目录已保存模式及 fork 规则分开记录。",
        "official-public-documentation-entry",
        "chan_remote_control",
        "integrates_with",
        DOC_RC,
        "project default remote-control spawn mode",
    ),
    (
        "doc_rc_trusted_devices_team_enterprise",
        "SecurityBoundary",
        "Enable Trusted Devices for a Team or Enterprise organization：组织级受信设备启用",
        "官方 Remote Control 文档：Team / Enterprise 组织可在管理侧启用 Trusted Devices 受信设备登记；组织策略、成员可见内容与设备管理操作分别建模，凭据与设备标识本身不收录。",
        "official-public-documentation-entry",
        "doc_remote_trusted_devices",
        "constrained_by",
        DOC_RC,
        "team enterprise trusted devices enrollment boundary",
    ),
    (
        "doc_rc_trusted_devices_manage_enrolled",
        "SecurityBoundary",
        "Manage enrolled devices：受信设备登记管理",
        "官方 Remote Control 文档：组织或用户侧可查看与管理已登记的受信设备；该条目只记录管理操作边界，不收录设备令牌、设备指纹或登记清单明细。",
        "official-public-documentation-entry",
        "doc_remote_trusted_devices",
        "integrates_with",
        DOC_RC,
        "enrolled trusted device management",
    ),
    (
        "doc_rc_vs_cloud_session_runtime",
        "Session",
        "Remote Control vs cloud sessions：本机遥控会话与云端会话运行位置对比",
        "官方 Remote Control 文档对比：Remote Control 在本机运行本地会话，由手机/浏览器遥控；cloud session 运行在 Anthropic 托管云基础设施上。两者运行位置、断线行为与恢复方式不同，不互为同一部署形态。",
        "official-public-documentation-entry",
        "doc_remote_control_local_vs_cloud_session_runtime_boundary",
        "integrates_with",
        DOC_RC,
        "remote control local session versus cloud session runtime",
    ),
    # --- Computer-use workflow sections ---
    (
        "doc_computer_use_applies_scope",
        "Capability",
        "When computer use applies：computer-use 适用场景范围",
        "官方 computer-use 文档：描述该能力在 CLI 中开启后可让 Claude 打开应用、点击、输入并查看屏幕；适用范围以文档列出的 GUI 自动化与原生应用调试场景为准，不推断未列出的操作系统或应用支持。",
        "official-public-documentation-entry",
        "doc_computer_use_builtin_mcp_server_app_permission_scope",
        "integrates_with",
        DOC_CU,
        "computer-use applicable scope",
    ),
    (
        "doc_computer_use_screen_operation_flow",
        "Tool",
        "How Claude works on your screen：屏幕查看与操作工作流程",
        "官方 computer-use 文档：Claude 通过屏幕画面与界面元素定位并执行打开应用、点击、输入等操作；单会话约束、应用隐藏、截图降分辨率等边界由既有对应条目分别记录。",
        "official-public-documentation-entry",
        "doc_computer_use_builtin_mcp_server_app_permission_scope",
        "integrates_with",
        DOC_CU,
        "computer-use screen operation flow",
    ),
    (
        "doc_computer_use_stop_any_time",
        "SecurityBoundary",
        "Stop at any time：computer-use 可随时停止",
        "官方 computer-use 文档：computer-use 会话可在任意时刻停止；停止边界与 Esc 快捷键行为、权限审批边界分开记录。",
        "official-public-documentation-entry",
        "doc_computer_use_app_approval_session",
        "constrained_by",
        DOC_CU,
        "computer-use stop anytime boundary",
    ),
    (
        "doc_computer_use_safety_trust_boundary",
        "SecurityBoundary",
        "Safety and the trust boundary：computer-use 安全与信任边界",
        "官方 computer-use 文档安全小节：记录 computer-use 在应用控制、可见屏幕与权限审批上的信任边界；安全规则更新、应用分类控制级别与辅助功能/屏幕录制权限由既有条目分别覆盖。",
        "official-public-documentation-entry",
        "doc_computer_use_app_approval_session",
        "constrained_by",
        DOC_CU,
        "computer-use safety and trust boundary",
    ),
    (
        "doc_computer_use_desktop_app_difference",
        "Surface",
        "Differences from the Desktop app：computer-use 与桌面应用形态差异",
        "官方 computer-use 文档：区分 CLI 内 computer-use 能力与 Claude Code Desktop 应用；两者在运行形态、界面入口和可用功能上不同，具体差异以官方文档为准，不推断等价关系。",
        "official-public-documentation-entry",
        "doc_computer_use_builtin_mcp_server_app_permission_scope",
        "integrates_with",
        DOC_CU,
        "computer-use versus desktop app surface difference",
    ),
    # --- Desktop WSL sections ---
    (
        "doc_desktop_wsl_start_session",
        "PermissionBoundary",
        "Start a WSL session：在 WSL 2 发行版内启动 Code 会话",
        "官方 Desktop WSL 文档：Windows 上 Code 标签页可在某个 WSL 2 发行版内而非 Windows 本体运行会话；会话进程、工具与 git 在所选发行版内执行，路径为 Linux 路径。",
        "official-public-documentation-entry",
        "doc_desktop_wsl_distribution_session_boundary",
        "integrates_with",
        DOC_WSL,
        "start WSL session inside distribution",
    ),
    (
        "doc_desktop_wsl_available_features",
        "PermissionBoundary",
        "What works in a WSL session：WSL 会话内可用功能范围",
        "官方 Desktop WSL 文档：记录 WSL 会话内可正常工作的能力范围；不可用或受限的终端、连接器与插件能力由既有 trust/scope 边界条目覆盖。",
        "official-public-documentation-entry",
        "doc_desktop_wsl_trust_scope_plugins_limits",
        "integrates_with",
        DOC_WSL,
        "WSL session available feature scope",
    ),
    # --- Checkpointing process sections ---
    (
        "doc_checkpoint_how_it_works",
        "Session",
        "How checkpoints work：检查点追踪、回溯与摘要的工作机制",
        "官方 Checkpointing 文档：检查点用于追踪 Claude 的编辑与会话对话，支持回溯和摘要以管理会话状态；具体追踪对象、不还原项与版本控制替代边界由既有限制条目记录。",
        "official-public-documentation-entry",
        "session_checkpoint",
        "integrates_with",
        DOC_CP,
        "checkpointing mechanism overview",
    ),
    (
        "doc_checkpoint_automatic_tracking",
        "Session",
        "Automatic tracking：检查点自动追踪",
        "官方 Checkpointing 文档：会话编辑与对话由检查点机制自动追踪，无需手动触发；自动追踪覆盖范围与不被追踪的外部改动边界分开记录。",
        "official-public-documentation-entry",
        "session_checkpoint",
        "integrates_with",
        DOC_CP,
        "checkpoint automatic tracking",
    ),
    (
        "doc_checkpoint_rewind_and_summarize",
        "Session",
        "Rewind and summarize：回溯消息并生成摘要",
        "官方 Checkpointing 文档：回溯（rewind）可回到早前消息并对上下文生成摘要；回溯后若在下一条提示前退出，已回溯消息可能再次返回，该返回边界由既有条目记录。",
        "official-public-documentation-entry",
        "session_checkpoint",
        "integrates_with",
        DOC_CP,
        "checkpoint rewind and summarize flow",
    ),
    (
        "doc_checkpoint_common_use_cases",
        "Capability",
        "Common use cases：检查点回溯的典型使用场景",
        "官方 Checkpointing 文档：列出检查点回溯与摘要的常见使用场景；场景只作为公开文档用途分类，不代表对应能力在所有平台或权限模式下可用。",
        "official-public-documentation-entry",
        "checkpoint_limits",
        "integrates_with",
        DOC_CP,
        "checkpoint common use cases",
    ),
    # --- Common workflow recipe anchors ---
    (
        "wf_recipe_quick_codebase_overview",
        "Skill",
        "Get a quick codebase overview：快速代码库概览配方",
        "官方 Common workflows 配方：面向快速摸清代码库整体结构的提问组织方式；先高层概览再深入架构与数据模型，与既有宽到窄代码库概览工作流衔接。",
        "official-public-documentation-entry",
        "wf_codebase_overview",
        "integrates_with",
        DOC_WF,
        "quick codebase overview workflow recipe",
    ),
    (
        "wf_recipe_reference_files_directories",
        "Skill",
        "Reference files and directories：引用文件与目录的工作流",
        "官方 Common workflows 配方：在提示中引用文件与目录的方式与上下文边界；引用范围、文件 mention 预算与禁用文件 mention 规则由既有工具条目覆盖。",
        "official-public-documentation-entry",
        "wf_file_mention",
        "integrates_with",
        DOC_WF,
        "reference files and directories workflow recipe",
    ),
    (
        "wf_recipe_example_questions",
        "Skill",
        "Example questions：能力询问示例问题集",
        "官方 Common workflows 配方：示例问题用于询问 Claude 自身能力与可用操作；与既有能力自检问答工作流衔接，示例问题不等于工具调用清单。",
        "official-public-documentation-entry",
        "wf_self_capability_qa",
        "integrates_with",
        DOC_WF,
        "example capability questions workflow recipe",
    ),
]

added = 0
for (sid, cls, label, summary, lic, anchor, rel, src, note) in entries:
    if sid in existing:
        continue
    if label in labels:
        continue
    triple = (sid, rel, anchor)
    if triple in triples:
        continue
    rel_label = next((r["relation_label"] for r in ont["relations"] if r["relation"] == rel), rel)
    inst = {
        "id": sid,
        "class": cls,
        "label": label,
        "license_status": lic,
        "permissions": "仅记录官方公开文档描述的功能形态；具体工具授权、模型可用性与组织策略以官方文档与运行环境为准。",
        "summary": summary,
        "sources": [src],
        "attributes": {"area": "round120-doc", "note": note},
    }
    ont["instances"].append(inst)
    ont["relations"].append({
        "source_id": sid,
        "source_label": label,
        "relation": rel,
        "relation_label": rel_label,
        "target_id": anchor,
        "target_label": next((i["label"] for i in ont["instances"] if i["id"] == anchor), anchor),
        "channel_or_note": note,
    })
    existing[sid] = inst
    labels.add(label)
    triples.add(triple)
    added += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added} relations={added}")
print("total instances", len(ont["instances"]), "relations", len(ont["relations"]))
