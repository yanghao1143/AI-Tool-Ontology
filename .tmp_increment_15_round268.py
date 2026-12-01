#!/usr/bin/env python3
"""Phase 15 round 268: add verified tools-reference boundaries only."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOC_URL = "https://code.claude.com/docs/en/tools-reference"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {item["id"]: item for item in data["instances"]}
relations = data["relations"]
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_labels = {item["label"].lower() for item in instances.values()}

new_instances = [
    {
        "id": "doc_read_large_file_paging_size_boundary",
        "class": "Tool",
        "label": "Read 大文件分页读取与整文件 256 KB 拒绝边界",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开 Read 工具输出预算与分页边界；不授予或放宽文件系统访问审批。",
        "summary": "官方 tools-reference：Read 单次调用默认最多返回 25,000 token，或由 CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS 覆盖；整文件超过 256 KB 会被拒绝，更大的文本文件按 offset/limit 分页读取。v2.1.296 及以后，上下文窗口尚有空间时可通过 allow_large: true 一次读取整文件或长行范围；图片、PDF 与笔记本保留各自独立限制。",
        "sources": [DOC_URL],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "read-large-file-paging-size-boundary",
            "page": "tools-reference",
        },
    },
    {
        "id": "doc_powershell_benign_exit_code_result_semantics",
        "class": "Tool",
        "label": "PowerShell 工具良性退出码 1 与 robocopy 结果码语义边界",
        "license_status": "official-public-documentation-entry",
        "permissions": "公开 shell 退出码解释边界；不放宽权限规则，也不改变 Skill shell: powershell 的失败计数。",
        "summary": "官方 tools-reference：PowerShell 工具中，where.exe 无匹配、fc.exe/diff.exe 发现文件不同，以及 grep、rg、egrep、fgrep、findstr、git grep、git diff 的退出码 1 可能只表示无匹配或文件不同，不代表命令失败；robocopy 退出码 1–7 为结果状态，8 及以上才表示失败。边界：仅解释 shell 退出码语义；shell: powershell 的 Skill 仍按该命令失败计数。",
        "sources": [DOC_URL],
        "attributes": {
            "origin": "official-public-docs",
            "concept": "powershell-benign-exit-code-semantics",
            "page": "tools-reference",
        },
    },
]

new_relations = [
    {
        "source_id": "doc_read_large_file_paging_size_boundary",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "tool_read",
        "channel_or_note": "official-doc: Read large-file paging and size refusal boundary",
    },
    {
        "source_id": "doc_powershell_benign_exit_code_result_semantics",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "tool_powershell",
        "channel_or_note": "official-doc: PowerShell benign exit-code result semantics",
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

# Add explicit TBox instance-of edges matching the existing ABox pattern.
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
