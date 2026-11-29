#!/usr/bin/env python3
"""20-minute phase round 28: add verified uncovered official documentation entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_CHANNELS = "https://code.claude.com/docs/en/channels-reference"
DOC_ADVISOR = "https://code.claude.com/docs/en/advisor"
DOC_STATUSLINE = "https://code.claude.com/docs/en/statusline"
DOC_GOAL = "https://code.claude.com/docs/en/goal"
DOC_COMPUTER_USE = "https://code.claude.com/docs/en/computer-use"
DOC_REMOTE_CONTROL = "https://code.claude.com/docs/en/remote-control"
DOC_VOICE = "https://code.claude.com/docs/en/voice-dictation"
DOC_SDK_CUSTOM_TOOLS = "https://code.claude.com/docs/en/custom-tools"

NEW = [
    {
        "id": "doc_channel_two_way_reply_tool_capability",
        "class": "Tool",
        "label": "Channel two-way reply tool: tools capability, handler schema and reply instructions",
        "summary": "官方 Channels reference：双向聊天桥接在 Server 构造器声明空 tools 能力，通过工具处理器注册发送消息的 schema 与逻辑，并用 instructions 告知 Claude 何时、如何以及用哪个通道属性回复；单向告警转发省略该工具能力。",
        "sources": [DOC_CHANNELS],
        "anchor": "chan_channels",
        "relation": "integrates_with",
        "note": "双向回复工具挂在既有 Channels 锚点下；能力声明、处理器和指令三分法来自官方页面。",
        "attributes": {"direction": "two-way", "transport": "MCP stdio"},
    },
    {
        "id": "doc_channel_notification_meta_identifier_key_boundary",
        "class": "PermissionBoundary",
        "label": "Channel notification meta keys must be identifier-safe; non-identifier keys are dropped",
        "summary": "官方 Channels reference：通知 meta 每项成为 <channel> 标签路由属性；键名只能包含字母、数字和下划线，含连字符或其他字符的键被静默丢弃。该边界约束外部路由上下文，不改变 content 事件体。",
        "sources": [DOC_CHANNELS],
        "anchor": "chan_notification_payload",
        "relation": "constrained_by",
        "note": "meta 键名格式边界挂在既有频道通知载荷锚点下；静默丢弃行为来自官方文档。",
        "attributes": {"allowed_key_chars": "letters, digits, underscore", "invalid_key_behavior": "silently dropped"},
    },
    {
        "id": "doc_channel_inbound_sender_identity_gate",
        "class": "SecurityBoundary",
        "label": "Channel inbound message gating checks sender identity, not chat or room identity",
        "summary": "官方 Channels reference：未加门禁的频道是提示注入向量；发出 mcp.notification 前必须按发送者允许列表检查。群聊应使用 message.from.id，而不是 message.chat.id；允许房间身份不能让群内其他人注入消息。",
        "sources": [DOC_CHANNELS],
        "anchor": "chan_inbound_sender_gate",
        "relation": "constrained_by",
        "note": "发送者身份门禁边界复用既有 inbound sender gate 锚点；群组身份误配风险来自官方文档。",
        "attributes": {"gate_field": "sender identity", "rejected_field": "chat or room identity"},
    },
    {
        "id": "doc_advisor_advisor_model_source_precedence",
        "class": "Capability",
        "label": "Advisor model source precedence: --advisor flag, advisorModel setting, /advisor command",
        "summary": "官方 advisor 文档：启动旗标 --advisor 对单会话覆盖 advisorModel 设置；/advisor 命令可在会话中选择或修改顾问模型并持久化为用户设置，命令只在当前会话被可用模型、允许列表和配对规则接受时生效。",
        "sources": [DOC_ADVISOR],
        "anchor": "cli_advisor",
        "relation": "integrates_with",
        "note": "顾问模型来源与会话内命令挂在既有 --advisor 能力锚点下；持久化例外以官方 advisorModel 条目为准。",
        "attributes": {"sources": ["--advisor flag", "advisorModel setting", "/advisor command"]},
    },
    {
        "id": "doc_advisor_turn_guidance_reviewed_declined_unavailable",
        "class": "Capability",
        "label": "Advisor session transcript states: Reviewed guidance, Declined, or Unavailable error",
        "summary": "官方 advisor 文档：顾问调用进行中显示 Advising；返回后结果分为 Reviewed（顾问审阅了对话并可读取可读指导）、Declined（顾问拒绝并附可能原因）和 Unavailable（调用失败并报告错误码）。Claude 通常遵循指导，但与自身证据冲突时会暴露冲突而非无条件服从。",
        "sources": [DOC_ADVISOR],
        "anchor": "doc_advisor_model_pairing",
        "relation": "integrates_with",
        "note": "顾问结果状态挂在既有模型配对条目锚点下；只记录公开会话展示与证据冲突边界。",
        "attributes": {"states": ["Reviewed", "Declined", "Unavailable"]},
    },
    {
        "id": "doc_statusline_config_fields_padding_refresh_hide_vim",
        "class": "Surface",
        "label": "StatusLine configuration: command, padding, refreshInterval and hideVimModeIndicator",
        "summary": "官方 statusline 文档：statusLine 使用 type command 与 command 指向脚本或内联 Shell；padding 控制额外横向字符间距，refreshInterval 以秒为最小 1 的定时刷新补充事件驱动更新，hideVimModeIndicator 在脚本自行渲染 vim.mode 时抑制内置 INSERT 提示。",
        "sources": [DOC_STATUSLINE],
        "anchor": "doc_statusline_shell_script_stdin_json",
        "relation": "exposes_surface",
        "note": "状态行配置字段挂在既有状态行脚本/JSON 锚点下；刷新间隔与 Vim 指示边界来自官方页面。",
        "attributes": {"type": "command", "minimum_refresh_interval_seconds": 1},
    },
    {
        "id": "doc_statusline_local_script_no_api_tokens",
        "class": "SecurityBoundary",
        "label": "Status line runs locally with JSON on stdin and does not consume API tokens",
        "summary": "官方 statusline 文档：状态行脚本在本地运行，从 stdin 接收会话 JSON 并显示 stdout 输出；该本地展示环节不消耗 API 令牌。脚本在帮助菜单、权限提示等部分 UI 交互期间临时隐藏。",
        "sources": [DOC_STATUSLINE],
        "anchor": "doc_statusline_shell_script_stdin_json",
        "relation": "constrained_by",
        "note": "本地运行与零令牌边界挂在既有状态行锚点下；临时隐藏场景来自官方文档。",
        "attributes": {"runtime": "local", "api_tokens_consumed": False},
    },
    {
        "id": "doc_goal_single_active_per_session_condition_replaces_previous",
        "class": "Session",
        "label": "Goal: one active condition per session; a new /goal condition replaces the previous one",
        "summary": "官方 /goal 文档：每个会话最多一个活跃目标；再次运行 /goal 并给出条件会替换旧目标。设置目标立即以条件为指令启动回合，活跃期间显示运行时长；目标本身不改变权限模式。",
        "sources": [DOC_GOAL],
        "anchor": "bp_goal_condition",
        "relation": "integrates_with",
        "note": "单目标与会话内替换规则挂在既有 goal 条件检查锚点下；权限模式不变边界来自官方页面。",
        "attributes": {"active_goal_limit": 1, "permission_mode_changed": False},
    },
    {
        "id": "doc_computer_use_builtin_mcp_server_app_permission_scope",
        "class": "Tool",
        "label": "computer-use built-in MCP server enabled per project; app approvals last for the current session",
        "summary": "官方 computer-use 文档：computer-use 是默认关闭的内置 MCP 服务器，在 /mcp 中按项目启用；特定应用首次需要时按会话提示批准，批准范围仅限当前会话。终端、IDE、Finder 和系统设置等宽范围应用会显示额外风险警告。",
        "sources": [DOC_COMPUTER_USE],
        "anchor": "doc_computer_use_app_approval_session",
        "relation": "integrates_with",
        "note": "内置服务器与按会话审批边界挂在既有计算机使用审批锚点下；项目启用和宽范围警告来自官方文档。",
        "attributes": {"server_name": "computer-use", "approval_scope": "current session", "default_enabled": False},
    },
    {
        "id": "doc_remote_control_local_vs_cloud_session_runtime_boundary",
        "class": "SecurityBoundary",
        "label": "Remote Control runs the local machine session; cloud sessions run Anthropic-managed cloud infrastructure",
        "summary": "官方 Remote Control 文档：Remote Control 与云会话共享 claude.ai/code 界面，区别在运行位置：Remote Control 在用户机器上执行，本地 MCP 服务器、工具和项目配置保持可用；云会话在云基础设施执行，默认由 Anthropic 托管。本地机器须保持开机且 claude 进程持续运行。",
        "sources": [DOC_REMOTE_CONTROL],
        "anchor": "chan_remote_control",
        "relation": "constrained_by",
        "note": "本地执行与云托管运行边界挂在既有 Remote Control 锚点下；本地 MCP/工具/配置可用性差异来自官方页面。",
        "attributes": {"remote_control_runtime": "local machine", "cloud_session_runtime": "cloud infrastructure, Anthropic-managed by default"},
    },
    {
        "id": "doc_voice_dictation_push_to_talk_keybinding_binding",
        "class": "Skill",
        "label": "Voice dictation voice:pushToTalk Chat binding defaults to Space and can be rebound",
        "summary": "官方语音口述文档：口述按键在 Chat 上下文绑定为 voice:pushToTalk，默认 Space；同一绑定同时控制 hold 与 tap 模式。可在 keybindings.json 改为 meta+k 等修饰键组合并取消 Space 绑定。",
        "sources": [DOC_VOICE],
        "anchor": "cap_voice_dictation",
        "relation": "integrates_with",
        "note": "口述按键绑定挂在既有语音口述能力锚点下；hold/tap 共用绑定规则来自官方文档。",
        "attributes": {"context": "Chat", "binding": "voice:pushToTalk", "default_key": "Space"},
    },
    {
        "id": "doc_voice_dictation_language_setting_fallback_english",
        "class": "Capability",
        "label": "Dictation follows response language setting; unsupported or empty setting falls back to English",
        "summary": "官方语音口述文档：听写语言复用控制 Claude 回复语言的 language 设置；设置为空时默认为英语。VS Code 扩展在 language 为空时先读取 accessibility.voice.speechLanguage，再回退英语；不在支持列表的语言会在启用时告警并回退英语，文本回复不受该回退影响。",
        "sources": [DOC_VOICE],
        "anchor": "cap_voice_dictation",
        "relation": "integrates_with",
        "note": "语言设置与英语回退边界挂在既有语音口述锚点下；VS Code 次级设置顺序来自官方页面。",
        "attributes": {"fallback_language": "en", "vscode_secondary_setting": "accessibility.voice.speechLanguage"},
    },
    {
        "id": "doc_sdk_custom_tool_fully_qualified_mcp_server_tool_name",
        "class": "Tool",
        "label": "Custom SDK tool pre-approval uses fully qualified mcp__server__tool name",
        "summary": "官方 Agent SDK custom-tools 文档：自定义工具通过进程内 MCP 服务器注册后，allowedTools 使用 mcp__{server_name}__{tool_name} 完全限定名预先批准；服务器名中的点或空格在限定名中替换为下划线。",
        "sources": [DOC_SDK_CUSTOM_TOOLS],
        "anchor": "doc_sdk_custom_tool_definition_four_parts",
        "relation": "integrates_with",
        "note": "自定义工具完全限定命名挂在既有工具定义锚点下；名称规范化规则来自官方 SDK 文档。",
        "attributes": {"name_pattern": "mcp__{server_name}__{tool_name}"},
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
