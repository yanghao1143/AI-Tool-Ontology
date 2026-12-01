#!/usr/bin/env python3
"""Repair instance_of edge direction for round318 new entries."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
p = BASE / "claude_code_ontology.json"
o = json.loads(p.read_text(encoding="utf-8"))
inst = {i["id"]: i for i in o["instances"]}

new_ids = [
    "doc_mod_api_model_stream",
    "doc_mod_api_session_wait_until",
    "doc_mod_site_command_row",
    "doc_mod_site_placeholder",
    "feat_workflow_stop_single_running_agent",
    "doc_runner_resumed_subagent_unpushed_changes_notice",
    "doc_stream_json_keep_alive_line",
    "feat_artifact_upload_size_limit_32mib",
]

fixed = []
for r in o["relations"]:
    if r["relation"] == "instance_of" and r["source_id"] in new_ids:
        inst_id = r["source_id"]
        cls = inst[inst_id]["class"]
        r["source_id"] = f"class:{cls}"
        r["source_label"] = f"class:{cls}"
        r["target_id"] = inst_id
        r["target_label"] = inst[inst_id]["label"]
        fixed.append(inst_id)

p.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
print("fixed:", fixed)
