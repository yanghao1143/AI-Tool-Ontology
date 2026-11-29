#!/usr/bin/env python3
"""Phase 10 round 162: add PR Steward hosted session environment boundary after disk dedupe."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en/pr-steward-security"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = data["relations"]
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instance = {
    "id": "doc_pr_steward_session_environment_boundary",
    "class": "SecurityBoundary",
    "label": "PR Steward 托管会话环境隔离：App token 在沙箱外、云端自动模式拒绝权限提示",
    "license_status": "official-public-docs-derived",
    "summary": "官方 PR Steward security 文档：Anthropic 托管 PR Steward 运行在云端会话；GitHub Enterprise Server 上使用组织自建应用，自托管环境另行说明。GitHub App 令牌保留在会话沙箱之外，会话内 gh 与 git 请求经 Anthropic 服务附加令牌后发出。会话以 auto mode 启动，遇到权限请求直接拒绝；收到的评论与评审来自 PR 作者、仓库写权限用户和机器人，会话直接读取时也可能看到其他人留言；指令文件从默认分支读取。本条目只记录公开环境隔离边界，不收录令牌内容、内部调用签名或仓库私密数据。",
    "sources": [DOC],
    "attributes": {
        "hosting": "Anthropic-hosted cloud session; GitHub Enterprise Server uses the organization-created app; self-hosted Steward is documented separately.",
        "token_placement": "GitHub App token stays outside the session sandbox; the Anthropic service adds it to the session's gh and git requests.",
        "permission_prompt": "Session starts in auto mode and a permission request is denied.",
        "comment_and_review_sources": "PR author, repository write-access users and bots; a direct session read may also see comments from other people.",
        "instruction_files": "Read from the default branch.",
    },
}

anchor_relations = [
    (
        "doc_pr_steward_agent",
        "constrained_by",
        "doc_pr_steward_session_environment_boundary",
        "PR Steward agent runs under the hosted session token and permission-prompt isolation boundary.",
    ),
    (
        "doc_pr_steward_session_environment_boundary",
        "integrates_with",
        "doc_pr_steward_security_boundary",
        "Session environment isolation sits alongside the no-approval/no-merge Steward boundary.",
    ),
    (
        "doc_pr_steward_session_environment_boundary",
        "integrates_with",
        "doc_pr_steward_refused_github_app_requests",
        "Hosted session boundary applies to the GitHub App requests the service refuses on Steward's behalf.",
    ),
]

added_instances = 0
added_relations = 0

if new_instance["id"] not in instances:
    instances[new_instance["id"]] = new_instance
    data["instances"].append(new_instance)
    added_instances += 1
    class_source = f"class:{new_instance['class']}"
    triple = (class_source, "instance_of", new_instance["id"])
    if triple not in existing_triples:
        relations.append(
            {
                "source_id": class_source,
                "source_label": class_source,
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": new_instance["id"],
                "target_label": new_instance["label"],
                "channel_or_note": "",
            }
        )
        existing_triples.add(triple)
        added_relations += 1

for source_id, rel, target_id, note in anchor_relations:
    if source_id not in instances or target_id not in instances:
        raise SystemExit(f"missing anchor: {source_id} -> {target_id}")
    triple = (source_id, rel, target_id)
    if triple in existing_triples:
        continue
    relations.append(
        {
            "source_id": source_id,
            "source_label": instances[source_id]["label"],
            "relation": rel,
            "relation_label": "受边界约束" if rel == "constrained_by" else "集成",
            "target_id": target_id,
            "target_label": instances[target_id]["label"],
            "channel_or_note": note,
        }
    )
    existing_triples.add(triple)
    added_relations += 1

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(data['instances'])} relations={len(relations)}")
