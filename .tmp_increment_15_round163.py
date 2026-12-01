#!/usr/bin/env python3
"""Phase-15 round 163: deduplicated ABox increment from official changelog."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
tbox = json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))
allowed_classes = {c["id"] for c in tbox["classes"]}
instances = {i["id"]: i for i in ontology["instances"]}
relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in ontology["relations"]}

new_instances = [
    {
        "id": "fix_hook_tool_nontext_scalar_output_api400",
        "class": "Capability",
        "label": "工具/Hook 标量非文本结果触发 API 400 的会话恢复修复",
        "license_status": "official-public-docs-derived",
        "summary": "工具或 Hook 返回对象、数字、布尔值而非文本时，原先会导致 API 400；修复覆盖 resumed sessions，避免恢复会话沿旧路径再次把非文本结果变成请求错误。边界：只记录公开 changelog 的输出类型契约与修复范围，不推断内部序列化实现。",
        "sources": [CHANGELOG],
        "attributes": {
            "area": "tool-hook-output-contract",
            "payload_types": ["object", "number", "boolean"],
            "session_scope": "resumed sessions",
            "changelog_version": "2.1.287",
        },
    },
    {
        "id": "fix_cloud_large_history_transcript_container_stop_wake",
        "class": "Session",
        "label": "大历史云会话转录加载期容器停止后无法唤醒修复",
        "license_status": "official-public-docs-derived",
        "summary": "历史记录很大的云会话在 transcript 仍加载时容器被停止，原先之后无法唤醒；修复覆盖该加载阶段容器停止场景。边界：只记录会话生命周期现象与修复范围，不记录内部容器调度或持久化算法。",
        "sources": [CHANGELOG],
        "attributes": {
            "area": "cloud-session-lifecycle",
            "trigger": "large transcript history",
            "phase": "transcript loading",
            "changelog_version": "2.1.287",
        },
    },
    {
        "id": "fix_macos_leftover_credentials_json_stale_login_state",
        "class": "SecurityBoundary",
        "label": "macOS 遗留 credentials.json 造成跨窗口登录过期误报修复",
        "license_status": "official-public-docs-derived",
        "summary": "macOS 会话在另一个窗口 /login 成功后，若存在遗留 ~/.claude/.credentials.json，仍可能显示未登录或登录过期；修复排除该残留文件导致的陈旧登录状态判断。边界：文件路径为公开 changelog 事实；不记录凭证内容、密钥或刷新算法。",
        "sources": [CHANGELOG],
        "attributes": {
            "area": "auth-login-state",
            "platform": "macOS",
            "stale_file": ".claude/.credentials.json",
            "changelog_version": "2.1.287",
        },
    },
]

REL_LABELS = {
    "instance_of": "instance_of",
    "integrates_with": "集成",
    "depends_on": "依赖",
    "constrained_by": "受边界约束",
}

new_relations = [
    ("class:Capability", "instance_of", "fix_hook_tool_nontext_scalar_output_api400", "归类到 Capability"),
    ("fix_hook_tool_nontext_scalar_output_api400", "integrates_with", "doc_hook_io_exit_code_contract", "Hook 输出类型契约与工具结果契约相连"),
    ("fix_hook_tool_nontext_scalar_output_api400", "integrates_with", "doc_sdk_custom_tool_content_block_types", "工具结果内容块类型边界相连"),
    ("fix_hook_tool_nontext_scalar_output_api400", "depends_on", "session_resume", "修复范围覆盖恢复后的会话"),
    ("class:Session", "instance_of", "fix_cloud_large_history_transcript_container_stop_wake", "归类到 Session"),
    ("fix_cloud_large_history_transcript_container_stop_wake", "integrates_with", "glossary_cloud_session", "云会话生命周期概念相连"),
    ("fix_cloud_large_history_transcript_container_stop_wake", "integrates_with", "doc_remote_control_local_vs_cloud_session_runtime_boundary", "云端运行位置边界相连"),
    ("fix_cloud_large_history_transcript_container_stop_wake", "depends_on", "session_resume", "大历史会话唤醒与恢复路径相连"),
    ("class:SecurityBoundary", "instance_of", "fix_macos_leftover_credentials_json_stale_login_state", "归类到 SecurityBoundary"),
    ("fix_macos_leftover_credentials_json_stale_login_state", "integrates_with", "cli_cmd_auth_login", "登录命令与残留凭证状态判断相连"),
    ("fix_macos_leftover_credentials_json_stale_login_state", "integrates_with", "doc_auth_credential_resolution_order", "凭证解析顺序边界相连"),
    ("fix_macos_leftover_credentials_json_stale_login_state", "constrained_by", "doc_sandbox_mask_credentials", "凭证遮蔽与敏感凭证处理边界约束"),
]

anchor = {i["id"]: i for i in ontology["instances"]}
added_instances = 0
added_relations = 0

for inst in new_instances:
    if inst["id"] in instances:
        continue
    if inst["class"] not in allowed_classes:
        raise SystemExit(f"unknown class {inst['class']}")
    instances[inst["id"]] = inst
    anchor[inst["id"]] = inst
    added_instances += 1

for source, rel, target, note in new_relations:
    key = (source, rel, target)
    if key in relations:
        continue
    if rel != "instance_of" and source not in anchor:
        raise SystemExit(f"missing source {source}")
    if target not in anchor:
        raise SystemExit(f"missing target {target}")
    source_label = "class:" + source.removeprefix("class:") if rel == "instance_of" else anchor[source]["label"]
    relations[key] = {
        "source_id": source,
        "source_label": source_label,
        "relation": rel,
        "relation_label": REL_LABELS[rel],
        "target_id": target,
        "target_label": anchor[target]["label"],
        "channel_or_note": note,
    }
    added_relations += 1

ontology["instances"] = list(instances.values())
ontology["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_instances} added_relations={added_relations} total_instances={len(instances)} total_relations={len(relations)}")
