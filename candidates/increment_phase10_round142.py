#!/usr/bin/env python3
"""Phase 10 round 142: add verified permission redirection rule and error-reporting env opt-out."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_PERMISSIONS = "https://code.claude.com/docs/en/permissions"
DOC_ENV_VARS = "https://code.claude.com/docs/en/env-vars"

instances = [
    {
        "id": "env_disable_error_reporting",
        "class": "Capability",
        "label": "DISABLE_ERROR_REPORTING 错误报告退出开关",
        "license_status": "official-doc-derived",
        "summary": "环境变量：任意非空值（包括 0 或 false）即退出错误报告；取消设置变量后才能恢复上报。该开关只控制错误报告，不等同于关闭 OpenTelemetry 导出；是否具备上报资格仍受订阅与提供方边界约束。",
        "sources": [DOC_ENV_VARS],
        "attributes": {
            "area": "error-reporting-opt-out",
            "doc_concept": "DISABLE_ERROR_REPORTING",
        },
    },
    {
        "id": "doc_perm_shell_redirection_target_file_rules",
        "class": "PermissionBoundary",
        "label": "Shell 重定向目标权限规则：输出对照 Edit、输入对照 Read",
        "license_status": "official-public-documentation-entry",
        "summary": "命令重定向输出或输入时，Claude Code 按直接读写文件检查目标：>、>>、2> 对照 Edit 允许/拒绝规则、受保护路径与工作目录；< 对照 Read 规则与工作目录；~ 开头、glob 模式、同命令 cd 后的相对路径需批准。/dev/null、文件描述符重定向、here-doc 与 here-string 不检查；输入目标检查始于 v2.1.257。",
        "sources": [DOC_PERMISSIONS],
        "attributes": {
            "area": "permission-shell-redirection",
            "doc_concept": "shell-redirection-target-file-rules",
        },
    },
]

relations = [
    {
        "source_id": "class:Capability",
        "relation": "instance_of",
        "target_id": "env_disable_error_reporting",
        "channel_or_note": "env-vars 官方文档",
    },
    {
        "source_id": "env_disable_error_reporting",
        "relation": "integrates_with",
        "target_id": "doc_data_error_reporting_eligibility_boundary",
        "channel_or_note": "错误报告资格边界：订阅、版本与提供方条件",
    },
    {
        "source_id": "class:PermissionBoundary",
        "relation": "instance_of",
        "target_id": "doc_perm_shell_redirection_target_file_rules",
        "channel_or_note": "permissions 官方文档",
    },
    {
        "source_id": "doc_perm_shell_redirection_target_file_rules",
        "relation": "constrained_by",
        "target_id": "tool_bash",
        "channel_or_note": "Bash 命令内的输入输出重定向",
    },
    {
        "source_id": "doc_perm_shell_redirection_target_file_rules",
        "relation": "integrates_with",
        "target_id": "doc_permission_rule_input_parameter_match",
        "channel_or_note": "权限规则按工具输入参数匹配",
    },
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_ids = {i["id"] for i in data["instances"]}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    label_by_id = {i["id"]: i["label"] for i in data["instances"]}

    added_instances = 0
    added_relations = 0

    for inst in instances:
        if inst["id"] in existing_ids:
            continue
        missing_targets = []
        data["instances"].append(inst)
        label_by_id[inst["id"]] = inst["label"]
        existing_ids.add(inst["id"])
        added_instances += 1

    for rel in relations:
        triple = (rel["source_id"], rel["relation"], rel["target_id"])
        if triple in existing_triples:
            continue
        if rel["target_id"] not in label_by_id and not rel["target_id"].startswith("class:"):
            missing_targets.append(rel["target_id"])
            continue
        rel_out = dict(rel)
        rel_out["source_label"] = label_by_id.get(rel["source_id"], rel["source_id"])
        rel_out["target_label"] = label_by_id.get(rel["target_id"], rel["target_id"])
        relation_labels = {
            "instance_of": "instance_of",
            "integrates_with": "集成",
            "constrained_by": "受边界约束",
        }
        rel_out["relation_label"] = relation_labels[rel_out["relation"]]
        data["relations"].append(rel_out)
        existing_triples.add(triple)
        added_relations += 1

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(data['instances'])} total_relations={len(data['relations'])}")


if __name__ == "__main__":
    main()
