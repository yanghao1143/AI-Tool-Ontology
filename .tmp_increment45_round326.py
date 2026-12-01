#!/usr/bin/env python3
"""Phase45 round326: incremental ABox entries from official settings-reference / env-vars docs.

Dedupe by instance id, label and (source, relation, target) triple before write.
Only closed-evidence official documentation concepts are admitted; refinements of an
existing namespace parent stay in candidates/raw.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTO = BASE / "claude_code_ontology.json"

SETTINGS_REF = "https://code.claude.com/docs/en/settings-reference"
ENV_VARS = "https://code.claude.com/docs/en/env-vars"

data = json.loads(ONTO.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

tbox = json.loads((BASE / "tbox_definition.json").read_text(encoding="utf-8"))
rel_label = {r["id"]: r["label"] for r in tbox["relation_types"]}

anchor = {
    "env_sdk_enable_file_checkpointing": "session_checkpoint",
    "env_sdk_enable_file_checkpointing_rewind": "doc_sdk_file_checkpoint_rewind_method",
    "env_policy_helper_claude_code_version": "setting_policy_helper_executable",
}

new_instances = [
    {
        "id": "env_sdk_enable_file_checkpointing",
        "class": "Capability",
        "label": "CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING：Agent SDK 文件检查点开启开关（enableFileCheckpointing）",
        "license_status": "official-doc-derived",
        "summary": "Agent SDK 侧开启文件检查点的环境开关，对应 SDK 客户端的 enableFileCheckpointing 选项；与 CLI 侧 CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING 作用域不同。仅控制检查点文件快照开关，不改变会话权限、上下文隔离或模型能力。",
        "sources": [SETTINGS_REF, ENV_VARS],
        "attributes": {
            "variable": "CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING",
            "related_option": "enableFileCheckpointing",
            "area": "sdk-checkpointing",
            "kind": "environment_variable",
        },
    },
    {
        "id": "env_policy_helper_claude_code_version",
        "class": "Capability",
        "label": "policyHelper 进程环境注入 CLAUDE_CODE_VERSION：助手可见的 CLI 版本字符串",
        "license_status": "official-doc-derived",
        "summary": "托管设置助手（policyHelper）启动时，Claude Code 在其进程环境中注入 CLAUDE_CODE_VERSION 版本字符串；该值为 informational 版本标识，不属于凭证、密钥或令牌，助手输出仍以 stdout 的 JSON envelope 为准。",
        "sources": [SETTINGS_REF],
        "attributes": {
            "variable": "CLAUDE_CODE_VERSION",
            "area": "settings-helper-contract",
            "kind": "environment_variable",
        },
    },
]

new_relations = []
added_inst = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    added_inst.append(inst["id"])
    # instance_of classification edge
    tri_cls = ("class:Capability", "instance_of", inst["id"])
    if tri_cls not in existing_triples:
        relations.append({
            "source_id": "class:Capability",
            "source_label": "class:Capability",
            "relation": "instance_of",
            "relation_label": rel_label["instance_of"],
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "TBox 标准类归属",
        })
        existing_triples.add(tri_cls)
    # integrates_with anchor(s)
    targets = [anchor[inst["id"]]]
    if inst["id"] == "env_sdk_enable_file_checkpointing":
        targets.append(anchor["env_sdk_enable_file_checkpointing_rewind"])
    tgt_label = {i["id"]: i["label"] for i in instances}
    for tgt in targets:
        tri = (inst["id"], "integrates_with", tgt)
        if tri not in existing_triples:
            relations.append({
                "source_id": inst["id"],
                "source_label": inst["label"],
                "relation": "integrates_with",
                "relation_label": rel_label["integrates_with"],
                "target_id": tgt,
                "target_label": tgt_label[tgt],
                "channel_or_note": "官方文档配置锚点挂接",
            })
            existing_triples.add(tri)

# Re-read fresh immediately before write (rule 5), merge non-conflicting additions.
fresh = json.loads(ONTO.read_text(encoding="utf-8"))
fresh_ids = {i["id"] for i in fresh["instances"]}
fresh_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in fresh["relations"]}
for inst in new_instances:
    if inst["id"] not in fresh_ids:
        fresh["instances"].append(inst)
for r in relations:
    if (r["source_id"], r["relation"], r["target_id"]) not in fresh_triples:
        fresh["relations"].append(r)

ONTO.write_text(json.dumps(fresh, ensure_ascii=False, indent=2), encoding="utf-8")
print("instances:", len(fresh["instances"]), "relations:", len(fresh["relations"]))
print("added instances:", added_inst)
