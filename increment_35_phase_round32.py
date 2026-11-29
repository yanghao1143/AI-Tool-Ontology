#!/usr/bin/env python3
"""35-minute phase round 32: add verified settings, changelog and gateway boundary entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"
DOC_CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "setting_denied_models",
        "class": "PermissionMode",
        "label": "deniedModels managed setting: block listed models even when availableModels permits them",
        "summary": "官方 settings-reference：deniedModels 为托管设置，用于阻断特定模型；即使 availableModels 允许该模型，deniedModels 仍可排除。该条目只记录模型允许/拒绝策略边界，不记录模型内部参数或未发布代号。",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_managed_model_lock",
        "relation": "integrates_with",
        "note": "模型拒绝清单挂在既有托管模型锁定锚点下；允许列表与拒绝清单的叠加关系来自官方设置页。",
        "attributes": {"scope": "Managed", "setting_key": "deniedModels"},
    },
    {
        "id": "setting_dialog_expiry",
        "class": "Capability",
        "label": "dialogExpiry: forwarded Remote Control, SDK-host and held cross-session dialog deadline",
        "summary": "官方 settings-reference：dialogExpiry 设置转发给远程客户端（Remote Control 或 SDK 宿主）的对话框，以及挂起跨会话消息审批对话框的等待截止时间；无人在终端时同样约束 Fable 用量额度同意提示。超时未答复则取消对话框并采用无动作默认值。取值 60s、5m、10m、never，默认 5m；CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS 单会话覆盖。权限提示与 AskUserQuestion 走各自流程，不受该截止时间约束。",
        "sources": [DOC_SETTINGS],
        "anchor": "chan_permission_relay",
        "relation": "integrates_with",
        "note": "远程/SDK 对话框超时挂在既有权限转发通道锚点下；适用对话框、默认值、覆盖变量与排除流程来自官方设置页。",
        "attributes": {"scope": "User or managed", "default": "5m", "values": ["60s", "5m", "10m", "never"], "session_override_env": "CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS"},
    },
    {
        "id": "setting_default_shell",
        "class": "Capability",
        "label": "defaultShell: choose Bash or PowerShell for !-prefixed inline shell commands",
        "summary": "官方 settings-reference：defaultShell 选择输入框 ! 前缀内联命令以及 Claude Code 直接运行并写入会话的命令使用 Bash 还是 PowerShell；powershell 仅在 PowerShell 工具可用时生效。不可用时另一个 shell 回退：PowerShell 工具关闭时 powershell 回退 Bash，Bash 未安装时 bash 回退 PowerShell。取值 bash、powershell，默认 bash；Windows 无 Bash 时默认 PowerShell。",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_shell",
        "relation": "integrates_with",
        "note": "内联 shell 选择挂在既有 Shell 能力锚点下；取值、回退条件与平台默认来自官方设置页。",
        "attributes": {"scope": "Any file", "default": "bash", "values": ["bash", "powershell"]},
    },
    {
        "id": "change_mcp_reserved_widgets_name",
        "class": "Capability",
        "label": "Cloud and self-hosted runner MCP server name widgets is reserved; close spellings do not load",
        "summary": "官方 changelog 2.1.285：MCP 服务器名 widgets 在云会话与自托管 runner 中保留；用户自定义同名服务器，或 widgets_ 等近似拼写，都不再加载，需改名。条目记录公开命名保留边界，不收录服务器内部实现。",
        "sources": [DOC_CHANGELOG],
        "anchor": "mcp_managed_config",
        "relation": "integrates_with",
        "note": "MCP 保留服务器名边界挂在既有托管 MCP 配置锚点下；保留范围、近似拼写不加载与改名要求来自 changelog。",
        "attributes": {"reserved_server_name": "widgets", "environments": ["cloud session", "self-hosted runner"]},
    },
    {
        "id": "change_gateway_prompt_id_header",
        "class": "Protocol",
        "label": "x-claude-code-prompt-id gateway hint header groups requests serving one user prompt",
        "summary": "官方 changelog 2.1.283：x-claude-code-prompt-id 是供 LLM 网关把同一用户提示服务的请求分组的提示标识头；需经 CLAUDE_CODE_GATEWAY_HINT_HEADERS=1 启用。条目只记录公开提示头名称、用途与启用开关，不记录内部请求签名或密钥。",
        "sources": [DOC_CHANGELOG],
        "anchor": "proto_openai_chat_completions",
        "relation": "connects_via",
        "note": "网关提示头协议边界挂在既有 API 接入面锚点下；头部用途与 opt-in 环境变量来自 changelog。",
        "attributes": {"header_name": "x-claude-code-prompt-id", "opt_in_env": "CLAUDE_CODE_GATEWAY_HINT_HEADERS=1"},
    },
    {
        "id": "change_mcp_bare_elicitation_capability",
        "class": "Capability",
        "label": "MCP URL elicitation on 2025-11-25 protocol: bareElicitationCapability compatibility flag for older servers",
        "summary": "官方 changelog 2.1.332 与 2.1.283：2025-11-25 协议下 MCP 服务器可提供 URL 提示（例如登录）；若更新后服务器不再连接，可在 MCP 配置条目加入 bareElicitationCapability: true。2026-07-28 连接还支持 URL 模式 elicitation 浏览器流程；服务器无完成确认方式时不保留等待对话框。条目只记录协议兼容配置项。",
        "sources": [DOC_CHANGELOG],
        "anchor": "mcp_managed_config",
        "relation": "integrates_with",
        "note": "MCP elicitation 兼容标记挂在既有 MCP 配置锚点下；协议日期、配置键与浏览器流程边界来自官方 changelog。",
        "attributes": {"config_key": "bareElicitationCapability", "related_protocols": ["2025-11-25", "2026-07-28"]},
    },
    {
        "id": "change_self_hosted_runner_session_state_removal",
        "class": "Session",
        "label": "self-hosted-runner --remove-session-state deletes per-session _sessions directories after session ends",
        "summary": "官方 changelog 2.1.273：claude self-hosted-runner --remove-session-state（默认关闭）在会话结束时删除 <base-dir>/_sessions/ 下每个会话的目录。该条目记录 runner 会话状态清理开关与目录位置边界；不记录内部状态文件格式。",
        "sources": [DOC_CHANGELOG],
        "anchor": "session_transcript",
        "relation": "integrates_with",
        "note": "Runner 会话状态清理挂在既有会话转录锚点下；命令参数、默认关闭与会话结束触发条件来自 changelog。",
        "attributes": {"command": "claude self-hosted-runner --remove-session-state", "default": False, "state_dir": "<base-dir>/_sessions/"},
    },
    {
        "id": "entry_gateway_store_postgres_connect_timeout",
        "class": "SecurityBoundary",
        "label": "Claude apps gateway store.connect_timeout_seconds bounds Postgres connection timeout; unreachable DB boot error points to configured URL and timeout",
        "summary": "官方 changelog 2.1.285：store.connect_timeout_seconds 用于延长网关配置中 Postgres 连接超时，默认 5 秒；数据库不可达时启动错误指向 store.postgres_url 与配置的超时时间。条目记录公开部署配置边界与排障提示，不收录数据库凭证、内部连接串密钥或表结构。",
        "sources": [DOC_CHANGELOG],
        "anchor": "boundary_network",
        "relation": "constrained_by",
        "note": "网关数据库连接超时边界挂在既有网络边界锚点下；配置键、默认值、启动错误指向字段来自 changelog。",
        "attributes": {"config_key": "store.connect_timeout_seconds", "default_seconds": 5, "error_reference_fields": ["store.postgres_url", "configured timeout"]},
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
                "relation_label": relation_labels.get(entry["relation"], entry["relation"]),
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
