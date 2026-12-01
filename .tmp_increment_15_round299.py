#!/usr/bin/env python3
"""Phase 15 round 299: add verified Remote Control CLI flag and deprecated alias boundary."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOC_URL = "https://code.claude.com/docs/en/cli-reference"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {item["id"]: item for item in data["instances"]}
relations = data["relations"]
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_labels = {item["label"].lower() for item in instances.values()}

new_instances = [
    {
        "id": "cli_flag_remote_control",
        "class": "Session",
        "label": "`--remote-control` / `--rc`：交互式会话启用 Remote Control 标志",
        "license_status": "proprietary-cli-flag-documented-publicly",
        "permissions": "公开 CLI 标志说明；Remote Control 仍受登录态、受信设备登记与权限审批边界约束。",
        "summary": "官方 CLI reference：`claude --remote-control \"My Project\"` 启动一个交互式会话并启用 Remote Control，使其也可从 claude.ai 或 Claude 应用远程控制；可附带会话名。该标志区别于 `claude remote-control` 服务器模式子命令，也区别于 `--remote-control-session-name-prefix` 会话名前缀标志。",
        "sources": [DOC_URL],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "cli-remote-control-interactive-flag",
            "flag": "--remote-control",
            "alias": "--rc",
            "mode": "interactive-session",
        },
    },
    {
        "id": "cli_flag_remote_deprecated_alias",
        "class": "Session",
        "label": "`--remote`：`--cloud` 的已弃用命令行别名（含既有会话排队形式）",
        "license_status": "proprietary-cli-flag-documented-publicly",
        "permissions": "仅记录弃用别名边界；不新增独立派发开关，会话派发、登录态与审批仍由 --cloud 云会话边界承载。",
        "summary": "官方 CLI reference：`--remote` 是 `--cloud` 的已弃用别名，包含向既有云会话排队消息的形式；条目记录别名与后继标志边界，后继为 `--cloud`，不保留独立的远程派发开关。",
        "sources": [DOC_URL],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "cli-remote-deprecated-cloud-alias",
            "flag": "--remote",
            "deprecated": True,
            "successor": "--cloud",
        },
    },
]

new_relations = [
    {
        "source_id": "cli_flag_remote_control",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "claude_code_cli",
        "channel_or_note": "official-doc: Remote Control interactive-session flag mounted to CLI",
    },
    {
        "source_id": "cli_flag_remote_control",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "chan_remote_control",
        "channel_or_note": "official-doc: flag enables Remote Control on the interactive session",
    },
    {
        "source_id": "cli_flag_remote_control",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_remote_control_local_vs_cloud_session_runtime_boundary",
        "channel_or_note": "official-doc: Remote Control runs the local machine session; cloud session boundary stays separate",
    },
    {
        "source_id": "cli_flag_remote_deprecated_alias",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "claude_code_cli",
        "channel_or_note": "official-doc: deprecated --remote alias mounted to CLI",
    },
    {
        "source_id": "cli_flag_remote_deprecated_alias",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "cli_flag_cloud_session",
        "channel_or_note": "official-doc: --remote deprecated alias resolves to --cloud dispatch flag",
    },
]

added_instances = []
for item in new_instances:
    if item["id"] in instances:
        raise SystemExit(f"duplicate instance id: {item['id']}")
    if item["label"].lower() in existing_labels:
        raise SystemExit(f"duplicate instance label: {item['label']}")
    instances[item["id"]] = item
    added_instances.append(item)

for rel in new_relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_triples:
        raise SystemExit(f"duplicate relation: {key}")
    source = instances[rel["source_id"]]
    target = instances[rel["target_id"]]
    relations.append({
        "source_id": rel["source_id"],
        "source_label": source["label"],
        "relation": rel["relation"],
        "relation_label": rel["relation_label"],
        "target_id": rel["target_id"],
        "target_label": target["label"],
        "channel_or_note": rel["channel_or_note"],
    })
    existing_triples.add(key)

for item in added_instances:
    key = ("class:" + item["class"], "instance_of", item["id"])
    if key not in existing_triples:
        relations.append({
            "source_id": "class:" + item["class"],
            "source_label": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": item["id"],
            "target_label": item["label"],
            "channel_or_note": "",
        })

data["instances"] = list(instances.values())
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(added_instances)} relations={len(new_relations)}")
print(f"baseline after merge: instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
