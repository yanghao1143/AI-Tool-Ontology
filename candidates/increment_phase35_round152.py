#!/usr/bin/env python3
"""Phase 35 round 152: add traceable cloud-session lifecycle and queue-message facts."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/claude-code-on-the-web.md"

ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in ontology.get("instances", [])}
relations = {
    (r["source_id"], r["relation"], r["target_id"]): r
    for r in ontology.get("relations", [])
}

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

new_instances = [
    {
        "id": "doc_cloud_session_archive_unarchive",
        "class": "Session",
        "label": "Cloud session archive and unarchive: remove sidebar entry, restore from Archived tab",
        "license_status": "official-public-documentation",
        "permissions": "公开文档描述的会话列表操作；归档/恢复不改变会话权限模式、模型选择或后台运行状态。",
        "summary": "Archive removes a cloud session from the sidebar session list. Archived sessions appear under the Archived tab at claude.ai/code/sessions; Unarchive returns the session to the sidebar list. This entry models list lifecycle only, not transcript deletion or backup recovery.",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_page": SOURCE,
            "documentation_status": "official public documentation",
            "topic": "cloud session archive and unarchive UI lifecycle",
        },
    },
    {
        "id": "doc_cloud_session_delete_permanent_data_boundary",
        "class": "SecurityBoundary",
        "label": "Cloud session delete boundary: permanent session/data removal with confirmation; irreversible",
        "license_status": "official-public-documentation",
        "permissions": "Delete is a session-data lifecycle action; official documentation states confirmation is requested before deletion. Backup copies, server-side retention and third-party copies are outside this documented boundary.",
        "summary": "Deleting a session permanently removes the session and its data and cannot be undone. The action is available from the sidebar, session menu, or Archived tab after archiving. The boundary distinguishes permanent deletion from archiving; it does not describe recovery, backups, or retained audit copies.",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_page": SOURCE,
            "documentation_status": "official public documentation",
            "topic": "cloud session permanent deletion boundary",
        },
    },
    {
        "id": "doc_queued_message_take_back_before_read",
        "class": "Session",
        "label": "Queued message recall before read: ✕ returns text to composer; once read it stays",
        "license_status": "official-public-documentation",
        "permissions": "公开文档描述的待发消息撤回交互；消息被 Claude 读取后保留在对话中，不再属于可撤回队列状态。",
        "summary": "A message sent while Claude is working queues until Claude reads it. Clicking ✕ recalls the queued message and returns its text to the message box for editing or resending. If Claude has already read the message, it remains in the conversation.",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_page": SOURCE,
            "documentation_status": "official public documentation",
            "topic": "queued message recall before agent read",
        },
    },
    {
        "id": "doc_cli_cloud_session_handoff_one_way_boundary",
        "class": "SecurityBoundary",
        "label": "CLI cloud session handoff boundary: --teleport pulls cloud session to terminal; existing terminal session cannot be pushed to cloud",
        "license_status": "official-public-documentation",
        "permissions": "CLI handoff requires the same signed-in claude.ai account. This entry records the documented CLI direction restriction; Desktop session-menu Continue in cloud is a separate surface flow.",
        "summary": "From the CLI, session handoff is one-way: --teleport pulls a cloud session into the terminal, while an existing terminal session cannot be pushed to the cloud. The --cloud flag with a task description creates a new cloud session for the current repository. The boundary does not model model access, approval rules, or runner isolation.",
        "sources": [SOURCE],
        "attributes": {
            "provenance_timestamp": now,
            "source_page": SOURCE,
            "documentation_status": "official public documentation",
            "topic": "CLI to cloud session migration direction boundary",
        },
    },
]

new_relations = [
    ("class:Session", "instance_of", "doc_cloud_session_archive_unarchive", "归类边：云会话归档/恢复会话列表操作"),
    ("doc_cloud_session_archive_unarchive", "integrates_with", "glossary_cloud_session", "归档/恢复操作挂载到既有云会话锚点"),
    ("class:SecurityBoundary", "instance_of", "doc_cloud_session_delete_permanent_data_boundary", "归类边：云会话删除永久数据边界"),
    ("doc_cloud_session_per_task_session_and_branch", "constrained_by", "doc_cloud_session_delete_permanent_data_boundary", "云任务会话受永久删除与确认边界约束"),
    ("class:Session", "instance_of", "doc_queued_message_take_back_before_read", "归类边：待读队列消息撤回交互"),
    ("doc_queued_message_take_back_before_read", "integrates_with", "doc_queue_message_send_now_key_behavior", "队列消息撤回挂载到既有队列消息行为锚点"),
    ("class:SecurityBoundary", "instance_of", "doc_cli_cloud_session_handoff_one_way_boundary", "归类边：CLI 云会话移交方向边界"),
    ("cli_flag_cloud_session", "constrained_by", "doc_cli_cloud_session_handoff_one_way_boundary", "--cloud 派发标志受 CLI 单向移交方向边界约束"),
]

added_instances = 0
for inst in new_instances:
    if inst["id"] in instances:
        continue
    instances[inst["id"]] = inst
    added_instances += 1

added_relations = 0
for source, rel, target, note in new_relations:
    key = (source, rel, target)
    if key in relations:
        continue
    source_label = instances[source]["label"] if source in instances else source
    target_label = instances[target]["label"] if target in instances else target
    relations[key] = {
        "source_id": source,
        "source_label": source_label,
        "relation": rel,
        "relation_label": rel.replace("_", " "),
        "target_id": target,
        "target_label": target_label,
        "channel_or_note": note,
    }
    added_relations += 1

ontology["instances"] = list(instances.values())
ontology["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(ontology, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(ontology['instances'])} relations={len(ontology['relations'])} boundaries={len(ontology['boundaries'])}")
