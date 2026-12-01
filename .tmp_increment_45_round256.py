#!/usr/bin/env python3
"""Phase 45 round 256: add the verified VS Code logout revoke-warning surface."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ontology_path = BASE / "claude_code_ontology.json"
data = json.loads(ontology_path.read_text(encoding="utf-8"))

instance_id = "entry_2_1_331_vscode_logout_revoke_unconfirmed_warning"
source_url = "https://code.claude.com/docs/en/changelog"

existing_ids = {x["id"] for x in data["instances"]}
existing_rels = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

if instance_id in existing_ids:
    raise SystemExit(f"{instance_id} already exists")

instance = {
    "id": instance_id,
    "class": "Surface",
    "label": "VS Code 登出撤销请求未确认警告（logout revoke warning）",
    "license_status": "official-changelog-derived-entry",
    "summary": "2.1.331 VS Code 登出流程中，若 claude.ai 登录撤销请求未被确认，界面展示警告并链接到撤销页面；该条目只记录 UI 提示与边界：警告本身不完成本地凭证清除，也不代替服务端令牌撤销。",
    "sources": [source_url],
    "attributes": {
        "origin": "changelog",
        "changelog_version": "2.1.331",
        "surface": "VS Code",
        "topic": "unconfirmed logout revoke warning and revoke-page link",
    },
}

relations = [
    {
        "source_id": "class:Surface",
        "source_label": "class:Surface",
        "relation": "instance_of",
        "relation_label": "instance_of",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "TBox Surface 标准类挂载",
    },
    {
        "source_id": "surface_vscode",
        "source_label": "VS Code / Cursor 扩展",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": instance_id,
        "target_label": instance["label"],
        "channel_or_note": "VS Code 扩展暴露登出撤销未确认警告界面",
    },
    {
        "source_id": instance_id,
        "source_label": instance["label"],
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "cli_cmd_auth_logout",
        "target_label": "claude auth logout 登出命令",
        "channel_or_note": "警告面关联登出命令；提示不执行服务端撤销或本地凭证清理",
    },
]

for rel in relations:
    key = (rel["source_id"], rel["relation"], rel["target_id"])
    if key in existing_rels:
        raise SystemExit(f"relation already exists: {key}")
    data["relations"].append(rel)

data["instances"].append(instance)
ontology_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instance={instance_id} relations={len(relations)}")
print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")
