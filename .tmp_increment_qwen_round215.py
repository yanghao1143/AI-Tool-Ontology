#!/usr/bin/env python3
"""Qwen round215: add official Qwen Code channel, pairing boundary, session scope."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOCS = "https://qwenlm.github.io/qwen-code-docs/zh/users/features/channels/overview/"
REPO = "https://github.com/QwenLM/qwen-code"
CLI = "product_qwen_code_cli"
REPO_NODE = "repo_qwen_code_github"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing = {i["id"] for i in data["instances"]}
existing_rels = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

new_instances = [
    {
        "id": "chan_qwen_code_im_repo_channels",
        "class": "Channel",
        "label": "Qwen Code 消息与代码托管频道",
        "license_status": "open-source-cli-agent-project-verify-repository",
        "summary": "Qwen Code channels 将 Telegram、微信、QQ、钉钉、钉钉工作区、企业微信、飞书以及 GitHub/GitLab 仓库消息路由到同一 agent 进程；各频道维护独立会话、工作目录与配置，在 settings.json 的 channels 段声明，并通过 qwen channel start 启动。",
        "sources": [DOCS, REPO],
        "attributes": {
            "configuration_key": "channels",
            "start_command": "qwen channel start",
            "supported_platforms": [
                "Telegram",
                "WeChat",
                "QQ Bot",
                "DingTalk",
                "DingTalk Workspace",
                "WeCom",
                "Feishu",
                "GitHub",
                "GitLab",
            ],
        },
    },
    {
        "id": "boundary_qwen_code_channel_pairing",
        "class": "SecurityBoundary",
        "label": "Qwen Code 频道配对与白名单边界",
        "license_status": "boundary-or-capability-derived",
        "summary": "senderPolicy 为 pairing 时，未知发送者收到 8 位大写配对码；管理员通过 CLI 批准后，用户 ID 写入按工作区作用域保存的白名单。配对码使用排除 0/O/1/I 的无歧义字母表，1 小时过期；每个频道最多 3 个待处理请求，每个发送者最多 1 个；私聊与群组配对共享同一队列。白名单用户跳过配对，白名单文件按工作区存储并视为敏感文件。",
        "sources": [DOCS, REPO],
        "attributes": {
            "pairing_code_length": 8,
            "expiry_minutes": 60,
            "pending_requests_per_channel": 3,
            "pending_requests_per_sender": 1,
            "excluded_code_characters": ["0", "O", "1", "I"],
            "allowlist_scope": "workspace",
        },
    },
    {
        "id": "cap_qwen_code_channel_session_scope",
        "class": "Capability",
        "label": "Qwen Code 频道会话作用域",
        "license_status": "official-documentation-capability",
        "summary": "sessionScope 控制频道会话边界：user 为每个用户一个会话，chat_thread 为每个聊天话题或线程共享会话，single 为所有用户共享一个会话；旧版 thread 仅兼容既有配置。该作用域与频道独立工作目录、模型、指令和多会话命名任务配置分开。",
        "sources": [DOCS, REPO],
        "attributes": {
            "session_scopes": ["user", "chat_thread", "thread", "single"],
            "legacy_scope": "thread",
        },
    },
]

new_relations = [
    ("class:Channel", "instance_of", "chan_qwen_code_im_repo_channels"),
    ("class:SecurityBoundary", "instance_of", "boundary_qwen_code_channel_pairing"),
    ("class:Capability", "instance_of", "cap_qwen_code_channel_session_scope"),
    (CLI, "connects_via", "chan_qwen_code_im_repo_channels"),
    (CLI, "constrained_by", "boundary_qwen_code_channel_pairing"),
    (CLI, "exposes", "cap_qwen_code_channel_session_scope"),
    ("chan_qwen_code_im_repo_channels", "documented_by", REPO_NODE),
    ("boundary_qwen_code_channel_pairing", "documented_by", REPO_NODE),
    ("cap_qwen_code_channel_session_scope", "documented_by", REPO_NODE),
]

for inst in new_instances:
    if inst["id"] not in existing:
        data["instances"].append(inst)

relation_labels = {
    "connects_via": "经由协议连通",
    "constrained_by": "受边界约束",
    "exposes": "暴露能力",
    "documented_by": "documented by",
}

for source, rel, target in new_relations:
    key = (source, rel, target)
    if key not in existing_rels:
        source_label = source if source.startswith("class:") else next(i["label"] for i in data["instances"] if i["id"] == source)
        data["relations"].append({
            "source_id": source,
            "source_label": source_label,
            "relation": rel,
            "relation_label": "instance_of" if rel == "instance_of" else relation_labels[rel],
            "target_id": target,
            "target_label": next(i["label"] for i in data["instances"] if i["id"] == target),
            "channel_or_note": "",
        })

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"instances={len(data['instances'])} relations={len(data['relations'])}")
