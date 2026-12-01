#!/usr/bin/env python3
"""Phase-30 round 264: add the official MCP missing-skill troubleshooting checklist."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

anchor_id = "entry_2_1_332_mcp_server_skills_beta"
new_id = "doc_mcp_missing_server_skills_troubleshooting_checklist"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data.setdefault("instances", [])
relations = data.setdefault("relations", [])

if any(i["id"] == new_id for i in instances):
    raise SystemExit("instance already exists")

anchor = next((i for i in instances if i["id"] == anchor_id), None)
if anchor is None:
    raise SystemExit("anchor instance missing")

instance = {
    "id": new_id,
    "class": "Capability",
    "label": "MCP missing-server-skills troubleshooting checklist",
    "license_status": "official-public-documentation",
    "summary": (
        "官方 MCP 文档的服务器技能缺失排查清单：先核对受支持配置与审批状态，"
        "再查看 `claude --debug=mcp` 日志；随后分别处理 /status 功能变量、未知命令、"
        "组织连接器限制、技能扫描结果、连接器是否向 Claude 提供技能、已连接服务器协议行，"
        "以及启动过慢的 stdio 服务器。条目只记录公开排查流程与边界，不收录内部传输或连接器实现。"
    ),
    "sources": ["https://code.claude.com/docs/en/mcp"],
    "attributes": {
        "origin": "official-public-docs",
        "documentation_section": "Troubleshoot MCP skills",
        "diagnostic_log": "claude --debug=mcp",
        "protocol_revision": "2026-07-28",
        "stdio_startup_threshold_seconds": 3,
        "connector_beta_skill_restriction": "During beta, Anthropic keeps skills off for some connectors; no setting changes that.",
        "checks": [
            "Verify supported setup and approval before inspecting the debug log.",
            "Unset a /status feature-flag variable such as DISABLE_TELEMETRY and restart Claude Code.",
            "Resend an unknown command if Claude treats it as text.",
            "Restart Claude Code when a prompt reports the organization cannot read its connector limit.",
            "Retry a skill scan after one minute and contact the server owner if it still fails.",
            "Ask the connector provider whether it serves skills to Claude Code.",
            "Confirm a connected server exposes an MCP Protocol row and supports revision 2026-07-28 or later over HTTP or stdio.",
            "For a stdio server taking over three seconds to start, replace the npx command with the installed program and reconnect.",
        ],
    },
}

instances.append(instance)

triples = {
    ("class:Capability", "instance_of", new_id),
    (new_id, "integrates_with", anchor_id),
}

existing_triples = {
    (r["source_id"], r["relation"], r["target_id"])
    for r in relations
}
for triple in triples - existing_triples:
    source_id, relation, target_id = triple
    source_label = "class:Capability" if source_id.startswith("class:") else next(
        i["label"] for i in instances if i["id"] == source_id
    )
    target_label = next(i["label"] for i in instances if i["id"] == target_id)
    relations.append(
        {
            "source_id": source_id,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": "Official MCP missing-skill diagnostic checklist hung off the beta MCP server skills entry",
        }
    )

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {new_id}; instances={len(instances)} relations={len(relations)}")
