#!/usr/bin/env python3
"""Phase 30 round77: add three verified official-doc boundary/scope entries with wiring.

Sources fetched from public Claude Code docs (changelog already fully deduplicated).
Each entry is attached to an existing anchor; no TBox classes, relation signatures or
boundary records are added in this round.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"

o = json.loads(ONTO.read_text(encoding="utf-8"))
inst = {i["id"]: i for i in o["instances"]}
rels = {(r["source_id"], r["relation"], r["target_id"]): r for r in o["relations"]}

DOC_SELF_HOSTED = "https://code.claude.com/docs/en/self-hosted-environments"
DOC_SECURITY = "https://code.claude.com/docs/en/security"
DOC_TAG = "https://code.claude.com/docs/en/claude-tag"

new_entries = [
    {
        "id": "doc_self_hosted_environment_beta_plan_enterprise_scope",
        "class": "PermissionBoundary",
        "label": "自托管环境公开 Beta 仅限 Team/Enterprise 计划且默认关闭；在组织自有基础设施上执行云会话",
        "license_status": "official-public-docs-derived",
        "permissions": "边界以官方公开文档为准；仅记录计划可用性、默认关闭状态与归属基础设施，不收录 runner 内部实现、控制面协议或凭证细节。",
        "summary": "官方文档：Self-hosted environments 处于公开 Beta，仅 Team 与 Enterprise 计划可用且默认关闭；环境把 Claude Code 云会话执行在组织自行运营的基础设施上，而 Anthropic 托管云会话默认运行在 Anthropic 基础设施。本地终端/IDE/Desktop 会话仍使用开发者本机。",
        "sources": [DOC_SELF_HOSTED],
        "attributes": {"topic": "self-hosted-environment", "availability": "public-beta", "plans": ["Team", "Enterprise"]},
        "anchor": "doc_self_hosted_environments_quickstart",
        "wire_relation": "constrained_by",
    },
    {
        "id": "doc_security_trust_center_compliance_reports",
        "class": "SecurityBoundary",
        "label": "安全基础与 Anthropic Trust Center：SOC 2 Type 2 报告、ISO 27001 证书等合规材料入口",
        "license_status": "official-public-docs-derived",
        "permissions": "仅记录公开文档声明的安全项目与合规报告入口；不推断内部安全架构、密钥管理或未公开审计细节。",
        "summary": "官方安全文档：Claude Code 在 Anthropic 综合安全项目下按安全优先原则构建；SOC 2 Type 2 报告、ISO 27001 证书等合规材料经 Anthropic Trust Center 获取。条目只标注公开材料入口与边界，不替代合规承诺条款。",
        "sources": [DOC_SECURITY],
        "attributes": {"topic": "security", "compliance_reports": ["SOC 2 Type 2", "ISO 27001"]},
        "anchor": "doc_pr_steward_security_boundary",
        "wire_relation": "integrates_with",
    },
    {
        "id": "doc_claude_tag_plan_firstparty_service_scope_boundary",
        "class": "PermissionBoundary",
        "label": "Claude Tag 仅限 Team/Enterprise 计划与 Anthropic 一方服务；个人计划与第三方部署不可用",
        "license_status": "official-public-docs-derived",
        "permissions": "仅记录官方计划、服务形态与部署范围边界；不收录组织内部 ACL、Slack 授权流程细节。",
        "summary": "官方文档：Claude Tag 在 Team 与 Enterprise 计划、Anthropic 一方服务上提供；个人计划（Free、Pro、Max、Ultra）与第三方部署不可用。组织将 Slack 工作区与 Claude 组织配对后使用；频道内工作按组织用量余额记账并受 Owner 设置的花费限额约束。",
        "sources": [DOC_TAG],
        "attributes": {"topic": "claude-tag", "plans": ["Team", "Enterprise"], "deployment_scope": "first-party-only"},
        "anchor": "chan_claude_slack",
        "wire_relation": "constrained_by",
    },
]

added_inst = 0
added_rel = 0
for e in new_entries:
    anchor = e.pop("anchor")
    wire = e.pop("wire_relation")
    if e["id"] in inst:
        continue
    if anchor not in inst:
        raise SystemExit(f"missing anchor: {anchor}")
    o["instances"].append(e)
    inst[e["id"]] = e
    added_inst += 1

    key = (f"class:{e['class']}", "instance_of", e["id"])
    if key not in rels:
        rels[key] = {
            "source_id": f"class:{e['class']}",
            "source_label": e["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": e["id"],
            "target_label": e["label"],
            "channel_or_note": None,
        }
        added_rel += 1

    key2 = (e["id"], wire, anchor)
    if key2 not in rels:
        rels[key2] = {
            "source_id": e["id"],
            "source_label": e["label"],
            "relation": wire,
            "relation_label": wire.replace("_", " "),
            "target_id": anchor,
            "target_label": inst[anchor]["label"],
            "channel_or_note": "Official public documentation entry wired to existing anchor",
        }
        added_rel += 1

o["relations"] = list(rels.values())
ONTO.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel}")
print(f"total_instances={len(o['instances'])} total_relations={len(o['relations'])}")
