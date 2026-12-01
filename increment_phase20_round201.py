#!/usr/bin/env python3
"""Phase 20 round 201: cloud web prefill parameters, channel token storage,
Code Mode REPL hook output record, poll-event hook compatibility boundary and
background code duration boundary."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
WEB_DOC = "https://code.claude.com/docs/en/web-quickstart"
CHANNELS_DOC = "https://code.claude.com/docs/en/channels"
CODE_MODE_DOC = "https://code.claude.com/docs/en/code-mode"

anchors = [
    "doc_cloud_web_quickstart_session",
    "doc_cloud_session_per_task_session_and_branch",
    "chan_discord",
    "chan_telegram",
    "doc_channel_security_boundary",
    "tool_repl",
    "hook_post_tool_use",
    "hook_user_prompt",
    "code_mode_limits",
]
by_id = {i["id"]: i for i in instances}
missing = [a for a in anchors if a not in by_id]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

REL_LABELS = {
    "instance_of": "是实例",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

new_instances = [
    {
        "id": "doc_web_cloud_prefill_query_parameters",
        "class": "Surface",
        "label": "Cloud web session prefill URL parameters: prompt/q, prompt_url fetched prompt, repositories/repo slugs and environment preselect",
        "license_status": "official-public-document",
        "summary": "官方 web-quickstart 文档的云端会话链接参数：prompt 为预填到输入框的提示文本，别名 q；prompt_url 指向跨站点可访问的 URL，用于承载过长、无法嵌入查询串的提示文本，且在 prompt 同时存在时被忽略；repositories 为逗号分隔的 owner/repo 仓库 slug，别名 repo；environment 为预选环境的名称或 ID。条目记录公开链接参数及其别名与忽略条件，不记录会话凭证或内部路由。",
        "sources": [WEB_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "cloud-web-session-prefill-query-parameters",
            "provenance_timestamp": now,
        },
    },
    {
        "id": "doc_channel_bot_token_local_env_storage_boundary",
        "class": "SecurityBoundary",
        "label": "Discord/Telegram channel bot tokens are saved per channel to local ~/.claude/channels/<name>/.env or supplied through shell environment; token stays outside plugin manifest and transcript",
        "license_status": "official-public-document",
        "summary": "官方 Channels 文档：Discord 与 Telegram 频道插件通过各自 configure 命令配置机器人令牌，令牌保存到本地 ~/.claude/channels/<channel>/.env；也可在启动 Claude Code 前把对应令牌放入 shell 环境变量。条目记录令牌的本地配置位置与替代入口；令牌值不写入插件清单、会话记录或本体摘要，频道入站仍受发送者身份与会话边界约束。",
        "sources": [CHANNELS_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "channel-bot-token-local-env-storage",
            "provenance_timestamp": now,
        },
    },
    {
        "id": "doc_code_mode_repl_posttooluse_output_record",
        "class": "HookEvent",
        "label": "Code Mode PostToolUse REPL hook reads tool_response output record (code, result, stdout, stderr, toolsUsed); redaction returns a changed updatedToolOutput copy",
        "license_status": "official-public-document",
        "summary": "官方 Code Mode 文档：检查或脱敏代码返回内容时，编写匹配 REPL 工具的 PostToolUse Hook；同一 Hook 在后台代码结束或代码抛出错误时同样运行。Hook 从 tool_response 读取输出记录，公开字段包含 code、result、stdout、stderr 与 toolsUsed；脱敏时返回 tool_response 的修改副本作为 updatedToolOutput。条目只记录 Hook 输入输出记录结构与返回通道，不收录示例机密值或内部脚本。",
        "sources": [CODE_MODE_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "code-mode-repl-posttooluse-output-record",
            "provenance_timestamp": now,
        },
    },
    {
        "id": "doc_code_mode_poll_event_hook_source_boundary",
        "class": "HookEvent",
        "label": "poll_event source in hook input: earlier-version hooks should not block on background poll events; v2.1.328+ UserPromptSubmit hooks no longer receive Code Mode output",
        "license_status": "official-public-document",
        "summary": "官方 Code Mode 兼容边界：旧版本依赖 Hook 检查代码输出时，应先把检查迁移到 PostToolUse Hook，再升级到 v2.1.328 或更新版本；若停留在旧版本，Hook 不应在输入 source 为 poll_event 的后台轮询事件上阻断。v2.1.328 及之后 UserPromptSubmit Hook 不再接收代码输出。条目记录公开版本兼容条件与 Hook 事件来源边界，不推断未公开的后台事件调度算法。",
        "sources": [CODE_MODE_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "code-mode-poll-event-hook-source-boundary",
            "provenance_timestamp": now,
        },
    },
    {
        "id": "doc_code_mode_background_code_duration_boundary",
        "class": "Capability",
        "label": "Code Mode background code continues up to two hours; foreground waiting code stops after ten minutes and permission-prompt wait time is excluded in Manual/acceptEdits",
        "license_status": "official-public-document",
        "summary": "官方 Code Mode 运行时长边界：长时间构建或测试代码可由 Claude 等待或转入后台运行；后台代码最多可持续两小时。前台等待的代码十分钟后停止；在 Manual 与 acceptEdits 模式下，停留在工具权限提示上的时间不计入这十分钟上限（v2.1.328 之前会计入）。条目区分前台等待与后台代码的时长约束，并挂接到既有 Code Mode 限制与 REPL 工具节点。",
        "sources": [CODE_MODE_DOC],
        "attributes": {
            "origin": "official-public-docs",
            "topic": "code-mode-background-code-duration-boundary",
            "provenance_timestamp": now,
        },
    },
]

planned = [
    ("class:Surface", "instance_of", "doc_web_cloud_prefill_query_parameters"),
    ("doc_web_cloud_prefill_query_parameters", "integrates_with", "doc_cloud_web_quickstart_session"),
    ("doc_web_cloud_prefill_query_parameters", "integrates_with", "doc_cloud_session_per_task_session_and_branch"),

    ("class:SecurityBoundary", "instance_of", "doc_channel_bot_token_local_env_storage_boundary"),
    ("doc_channel_bot_token_local_env_storage_boundary", "integrates_with", "chan_discord"),
    ("doc_channel_bot_token_local_env_storage_boundary", "integrates_with", "chan_telegram"),
    ("doc_channel_bot_token_local_env_storage_boundary", "constrained_by", "doc_channel_security_boundary"),

    ("class:HookEvent", "instance_of", "doc_code_mode_repl_posttooluse_output_record"),
    ("doc_code_mode_repl_posttooluse_output_record", "integrates_with", "tool_repl"),
    ("doc_code_mode_repl_posttooluse_output_record", "integrates_with", "hook_post_tool_use"),

    ("class:HookEvent", "instance_of", "doc_code_mode_poll_event_hook_source_boundary"),
    ("doc_code_mode_poll_event_hook_source_boundary", "integrates_with", "tool_repl"),
    ("doc_code_mode_poll_event_hook_source_boundary", "integrates_with", "hook_user_prompt"),

    ("class:Capability", "instance_of", "doc_code_mode_background_code_duration_boundary"),
    ("doc_code_mode_background_code_duration_boundary", "integrates_with", "code_mode_limits"),
    ("doc_code_mode_background_code_duration_boundary", "integrates_with", "tool_repl"),
]

added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    by_id[inst["id"]] = inst
    added_inst += 1

added_rel = 0
for src, rel, tgt in planned:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if not src.startswith("class:") and src not in by_id:
        raise SystemExit(f"dangling source endpoint in {triple}")
    if tgt not in by_id:
        raise SystemExit(f"dangling target endpoint in {triple}")
    relations.append(
        {
            "source_id": src,
            "source_label": src if src.startswith("class:") else by_id[src]["label"],
            "relation": rel,
            "relation_label": REL_LABELS[rel],
            "target_id": tgt,
            "target_label": by_id[tgt]["label"],
            "channel_or_note": "official Claude Code public documentation: web quickstart, channels and Code Mode",
        }
    )
    added_rel += 1

ONTOLOGY.write_text(
    json.dumps(
        {
            "ontology": data["ontology"],
            "instances": instances,
            "relations": relations,
            "boundaries": data["boundaries"],
        },
        ensure_ascii=False,
        indent=2,
    ),
    encoding="utf-8",
)
print(f"added instances={added_inst} relations={added_rel} total instances={len(instances)} relations={len(relations)}")
