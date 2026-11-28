#!/usr/bin/env python3
"""10-minute phase: add verified official PR workflow concepts after disk dedup."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"

NEW = [
    {
        "id": "doc_pr_steward_agent",
        "class": "CodingAgent",
        "label": "PR Steward 代理（GitHub PR 检查、冲突与评审反馈修复）",
        "license_status": "official-public-documentation-entry",
        "summary": "官方 PR Steward 代理在云端会话处理打开的 GitHub PR：针对失败检查、合并冲突、人工或 Code Review 评审反馈推送小修复并回复评论；公开文档明确其设计上不批准、不合并 PR。",
        "sources": [f"{DOC}/pr-steward.md"],
        "anchor": "ci_code_review_service",
        "relation": "integrates_with",
        "note": "PR Steward 与托管 Code Review 服务同属 PR 代理工作流；边界是不执行审批或合并。",
    },
    {
        "id": "doc_pr_steward_security_boundary",
        "class": "SecurityBoundary",
        "label": "PR Steward 不批准、不合并 PR 的权限边界",
        "license_status": "official-public-documentation-entry",
        "summary": "PR Steward 可在受关注 PR 上推送提交并回复评论；审批与合并必须由 GitHub 分支保护、人工审批和组织规则控制，不能由 Steward 代理代替完成。",
        "sources": [f"{DOC}/pr-steward.md"],
        "anchor": "doc_pr_steward_agent",
        "relation": "constrained_by",
        "note": "该边界限定 PR Steward 的动作范围，不扩展其代码仓库或模型服务权限。",
    },
    {
        "id": "doc_claude_approvals_check",
        "class": "CIIntegration",
        "label": "Claude Approvals PR 检查与审批策略评估",
        "license_status": "official-public-documentation-entry",
        "summary": "Claude Approvals 在 GitHub PR 上增加检查，读取默认分支策略、匹配适用路径规则并统计审批；观察模式只展示策略判断，要阻塞合并还须在 GitHub 将该检查设为必需检查。",
        "sources": [f"{DOC}/approvals.md"],
        "anchor": "ci_code_review_service",
        "relation": "integrates_with",
        "note": "Approvals 检查与 Code Review 集成相邻；策略条件不能读取 CI 结果，CI 仍应作为独立必需检查。",
    },
    {
        "id": "doc_claude_approvals_policy_file",
        "class": "RepositoryArtifact",
        "label": "`.claude/approvals.yml` 审批策略文件",
        "license_status": "official-public-documentation-entry",
        "summary": "仓库内 `.claude/approvals.yml` 按路径规则定义审批座位数、Claude 可否审批以及是否咨询 Code Review；策略文件是 Approvals 检查读取的可追溯配置制品。",
        "sources": [f"{DOC}/approvals-policy.md"],
        "anchor": "doc_claude_approvals_check",
        "relation": "depends_on",
        "note": "策略文件挂载到 Approvals 检查；只记录公开配置规则，不收录组织内部审批身份或密钥。",
    },
]


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor {entry['anchor']}")

        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": entry["license_status"],
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": {"origin": "official-public-docs", "topic": entry["id"]},
        }
        instances[entry["id"]] = inst
        added_i += 1

        key = (entry["id"], entry["relation"], entry["anchor"])
        if key not in relations:
            relations[key] = {
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": entry["relation"].replace("_", " "),
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            }
            added_r += 1

    data["instances"] = list(instances.values())
    data["relations"] = list(relations.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
