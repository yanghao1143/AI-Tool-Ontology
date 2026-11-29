#!/usr/bin/env python3
"""05-minute phase: add verified official documentation concepts not yet on disk."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"

NEW = [
    {
        "id": "doc_gitlab_agent_platform_workload_identity",
        "class": "CIIntegration",
        "label": "GitLab CI/CD Google Cloud Agent Platform 使用 Workload Identity Federation",
        "summary": "GitLab CI/CD 作业可对接 Google Cloud Agent Platform；该配置示例采用 Workload Identity Federation 身份联邦方式认证。条目只记录公开部署身份边界，不推断内部令牌流程。",
        "sources": [f"{DOC}/gitlab-ci-cd"],
        "anchor": "ci_gitlab_pipeline",
        "relation": "integrates_with",
        "note": "云身份联邦认证挂靠既有 GitLab CI/CD 流水线集成。",
        "attributes": {"area": "gitlab-ci-auth", "cloud_provider": "Google Cloud", "identity_mode": "Workload Identity Federation"},
    },
    {
        "id": "doc_gitlab_mr_issue_project_aware_behavior",
        "class": "CIIntegration",
        "label": "GitLab MR 创建、Issue 转代码与项目感知行为",
        "summary": "GitLab 集成可在描述需求后生成完整 MR 及变更说明；通过命令或提及把 Issue 转为工作代码；项目感知使 Claude 遵循 CLAUDE.md 规范和既有代码模式。",
        "sources": [f"{DOC}/gitlab-ci-cd"],
        "anchor": "ci_gitlab_pipeline",
        "relation": "integrates_with",
        "note": "GitLab 作业能力边界挂靠既有流水线集成。",
        "attributes": {"area": "gitlab-ci-workflow", "supports": ["instant-mr-creation", "issue-to-code", "project-aware"]},
    },
    {
        "id": "doc_jetbrains_diff_viewer_setting",
        "class": "Surface",
        "label": "JetBrains IDE diff viewer 代码变更查看与 Diff 工具设置",
        "summary": "JetBrains 插件把代码变更打开在 IDE diff viewer 而非终端；该查看方式可通过 /config 中的 Diff 工具设置调整。",
        "sources": [f"{DOC}/jetbrains"],
        "anchor": "surface_jetbrains_plugin",
        "relation": "integrates_with",
        "note": "IDE 差异查看能力挂靠 JetBrains 插件接入面。",
        "attributes": {"area": "jetbrains-diff-viewer", "config_command": "/config"},
    },
    {
        "id": "doc_jetbrains_selection_context_sharing",
        "class": "Surface",
        "label": "JetBrains 当前选择或标签页上下文自动共享给 Claude Code",
        "summary": "IDE 当前选择或标签页会自动作为选择上下文共享给 Claude Code；匹配 Read deny 规则的文件会阻止该共享。",
        "sources": [f"{DOC}/jetbrains"],
        "anchor": "surface_jetbrains_plugin",
        "relation": "integrates_with",
        "note": "选择上下文共享边界挂靠 JetBrains 插件接入面。",
        "attributes": {"area": "jetbrains-selection-context", "blocked_by": "Read deny rules"},
    },
    {
        "id": "doc_jetbrains_diagnostic_sharing_get_diagnostics",
        "class": "Tool",
        "label": "JetBrains 通过 getDiagnostics 读取 IDE lint 与语法检查诊断",
        "summary": "诊断共享机制下，Claude 调用 getDiagnostics 工具读取 IDE 检查结果，例如 lint 和语法错误；Claude Code 不会在编辑后自行持续向插件请求诊断。",
        "sources": [f"{DOC}/jetbrains"],
        "anchor": "surface_jetbrains_plugin",
        "relation": "integrates_with",
        "note": "诊断读取工具边界挂靠 JetBrains 插件接入面。",
        "attributes": {"area": "jetbrains-diagnostics", "tool_name": "getDiagnostics"},
    },
    {
        "id": "doc_jetbrains_file_reference_keyboard_shortcut",
        "class": "Tool",
        "label": "JetBrains 文件引用快捷键插入 @file:line 范围引用",
        "summary": "macOS 使用 Cmd+Option+K，Linux/Windows 使用 Alt+Ctrl+K，可插入如 @src/auth.ts#L1-99 的文件引用；快捷键把当前 IDE 选择转换为可传递给会话的文件路径引用。",
        "sources": [f"{DOC}/jetbrains"],
        "anchor": "surface_jetbrains_plugin",
        "relation": "integrates_with",
        "note": "文件引用快捷键挂靠 JetBrains 插件接入面。",
        "attributes": {"area": "jetbrains-file-reference", "shortcut_mac": "Cmd+Option+K", "shortcut_linux_windows": "Alt+Ctrl+K"},
    },
    {
        "id": "doc_mobile_qr_entry_commands",
        "class": "Surface",
        "label": "/mobile、/ios、/android 显示 QR 码并打开对应应用商店",
        "summary": "在 Claude Code 会话中运行 /mobile 会显示 claude.ai/mobile 的 QR 码，打开手机对应应用商店；/ios 与 /android 命令执行相同入口。iPad 安装同一 iOS 应用。",
        "sources": [f"{DOC}/mobile"],
        "anchor": "mobile_app_surface",
        "relation": "integrates_with",
        "note": "移动入口命令挂靠既有移动端会话形态。",
        "attributes": {"area": "mobile-entry", "commands": ["/mobile", "/ios", "/android"]},
    },
    {
        "id": "doc_mobile_dispatch_message_task_boundary",
        "class": "Channel",
        "label": "移动端 Dispatch 是在应用内发送消息的任务通道",
        "summary": "Claude Code 没有独立移动应用；云会话和 Remote Control 都位于 Claude 应用的 Code 标签页，Dispatch 是在应用内以消息方式触达的任务。",
        "sources": [f"{DOC}/mobile"],
        "anchor": "chan_dispatch",
        "relation": "integrates_with",
        "note": "Dispatch 任务形态边界挂靠既有派发通道。",
        "attributes": {"area": "mobile-dispatch", "entry_surface": "Claude app Code tab"},
    },
    {
        "id": "doc_setup_system_requirements",
        "class": "Capability",
        "label": "Claude Code 操作系统、内存/处理器、网络与 Shell 系统要求",
        "summary": "公开安装要求覆盖 macOS 13.0+、Windows 10 1809+/Windows Server 2019+、Ubuntu 20.04+、Debian 10+、Alpine 3.19+；硬件为 4 GB+ RAM、x64 或 ARM64；需要网络连接，Shell 支持 Bash、Zsh、PowerShell 或 CMD。",
        "sources": [f"{DOC}/setup"],
        "anchor": "cli_cmd_doctor",
        "relation": "integrates_with",
        "note": "系统安装要求挂靠 doctor 安装诊断能力。",
        "attributes": {"area": "system-requirements", "minimum_ram_gb": 4, "architectures": ["x64", "ARM64"]},
    },
    {
        "id": "doc_setup_uninstall_and_config_removal_paths",
        "class": "Capability",
        "label": "原生安装、包管理器与 npm 卸载及配置文件移除路径",
        "summary": "卸载覆盖原生安装、Homebrew、WinGet、apt/dnf/apk 与 npm 路径；文档另列移除配置文件步骤。条目只记录公开安装卸载渠道，不记录内部文件权限实现。",
        "sources": [f"{DOC}/setup"],
        "anchor": "cli_cmd_doctor",
        "relation": "integrates_with",
        "note": "卸载与配置移除边界挂靠安装诊断能力。",
        "attributes": {"area": "uninstall", "package_managers": ["Homebrew", "WinGet", "apt", "dnf", "apk", "npm"]},
    },
    {
        "id": "doc_troubleshooting_disk_full_error_class",
        "class": "Capability",
        "label": "磁盘满、配额耗尽、inode 不足与命令未启动错误类别",
        "summary": "排障参考列出 Disk full、Disk quota used up、Nearly out of inodes、命令未启动、磁盘配额已满、ENOSPC 或命令输出丢失等命令执行失败情形；这些是环境资源错误提示，不等同于本体关系错误。",
        "sources": [f"{DOC}/troubleshooting"],
        "anchor": "guide_troubleshooting",
        "relation": "integrates_with",
        "note": "磁盘资源错误类别挂靠既有排障指南。",
        "attributes": {"area": "disk-error-reference"},
    },
    {
        "id": "doc_troubleshooting_compact_too_few_messages",
        "class": "Session",
        "label": "Not enough messages to compact：会话轮次过少导致无法压缩",
        "summary": "性能排障中，/compact 返回 Not enough messages to compact 表示会话轮次太少无法摘要；即使上下文已满，单次大段粘贴占满上下文时也可能出现该情形。",
        "sources": [f"{DOC}/troubleshooting"],
        "anchor": "ctx_compact_clear",
        "relation": "integrates_with",
        "note": "压缩失败边界挂靠既有上下文清理机制。",
        "attributes": {"area": "compact-error", "message": "Not enough messages to compact"},
    },
    {
        "id": "doc_context_window_timeline_simulation",
        "class": "Session",
        "label": "Context window 交互时间线模拟：自动加载内容、读取成本与规则/钩子触发",
        "summary": "官方上下文窗口页面提供会话从启动到压缩的交互模拟，展示哪些内容自动加载、每次文件读取消耗多少上下文，以及规则和钩子何时触发；模拟用于理解上下文占用，不提供后端常驻查询服务。",
        "sources": [f"{DOC}/context-window"],
        "anchor": "ctx_session_transcript",
        "relation": "integrates_with",
        "note": "上下文时间线模拟挂靠会话记录与上下文衔接。",
        "attributes": {"area": "context-window-simulation"},
    },
    {
        "id": "doc_context_window_subagent_isolates_large_reads",
        "class": "CodingAgent",
        "label": "子代理把大型读取隔离在主会话上下文之外",
        "summary": "上下文时间线说明子代理可把大文件或批量读取留在其隔离上下文中，避免大量读取内容直接进入主会话上下文；主会话只接收子代理回传的结果。",
        "sources": [f"{DOC}/context-window"],
        "anchor": "cap_subagents",
        "relation": "integrates_with",
        "note": "子代理上下文隔离边界挂靠既有子代理编排锚点。",
        "attributes": {"area": "subagent-context-isolation"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-doc-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels[entry["relation"]],
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
