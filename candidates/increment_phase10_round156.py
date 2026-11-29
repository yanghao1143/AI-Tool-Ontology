#!/usr/bin/env python3
"""Phase 10 round 156: add verified legal/compliance boundary entries after disk dedupe."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en/legal-and-compliance"
COMMERCIAL_TERMS = "https://www.anthropic.com/legal/commercial-terms"
TRADEMARK_GUIDELINES = "https://www.anthropic.com/legal/trademark-guidelines"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = data["relations"]
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_instances = [
    {
        "id": "doc_legal_commercial_agreement_baseline_boundary",
        "class": "SecurityBoundary",
        "label": "Claude Code 商业协议适用基线：直接 API、Bedrock 与 Vertex 通道沿用既有协议",
        "license_status": "official-public-docs-derived",
        "summary": "官方 legal-and-compliance 文档：直接使用 Claude API（1P），或经 Amazon Bedrock、Google Cloud Agent Platform（3P）访问时，既有商业协议均适用于 Claude Code 使用；除双方另有约定外，不另设默认商业条款。Claude Code 无论通过何种平台访问，仍受 Anthropic 标准条款约束。本条目只记录协议适用基线与接入通道，不收录费率、订阅承诺或合同条文。",
        "sources": [DOC, COMMERCIAL_TERMS],
        "attributes": {
            "area": "commercial-agreement",
            "covered_contract_paths": [
                "direct Claude API (1P)",
                "Amazon Bedrock",
                "Google Cloud Agent Platform (3P)",
            ],
            "boundary_note": "Records agreement applicability and access paths only; pricing, subscription commitments and contract text are not modeled.",
        },
    },
    {
        "id": "doc_legal_claude_code_name_logo_trademark_boundary",
        "class": "SecurityBoundary",
        "label": "Claude Code / Anthropic 名称与商标使用边界：纯文本说明可用，标识与暗示背书受限",
        "license_status": "official-public-docs-derived",
        "summary": "官方 legal-and-compliance 文档：集成商可以准确地用纯文本说明自己的产品预装或运行 Claude Code；不得将 Claude Code 或 Anthropic 的名称、标志用于自有产品、功能或公司名称，不得用于自有 logo，也不得以暗示 Anthropic 开发、背书或与产品合作的方式使用。其他名称或标志使用须遵循 Anthropic Trademark Guidelines 并取得书面许可。本条目只记录公开品牌使用边界，不收录商标执法内部规则。",
        "sources": [DOC, TRADEMARK_GUIDELINES],
        "attributes": {
            "area": "trademark-brand",
            "allowed_plain_text_statement": True,
            "restricted_uses": [
                "Claude Code or Anthropic name/logo in own product, feature, or company name",
                "Claude Code or Anthropic logo in integrator's own logo",
                "Use implying Anthropic built, endorses, or partners with the product",
            ],
            "permission": "Other name/logo use follows Anthropic Trademark Guidelines and requires written permission.",
        },
    },
]

anchor_relations = [
    (
        "claude_code_cli",
        "constrained_by",
        "doc_legal_commercial_agreement_baseline_boundary",
        "Official legal-and-compliance documentation: CLI usage follows the applicable existing commercial agreement.",
    ),
    (
        "doc_legal_commercial_agreement_baseline_boundary",
        "integrates_with",
        "claude_code_cli",
        "Commercial agreement baseline applies to the Claude Code CLI surface.",
    ),
    (
        "doc_legal_customer_offering_unmodified_binary_enduser_credential_boundary",
        "constrained_by",
        "doc_legal_commercial_agreement_baseline_boundary",
        "Product-offering conditions sit under the applicable existing commercial agreement baseline.",
    ),
    (
        "claude_code_cli",
        "constrained_by",
        "doc_legal_claude_code_name_logo_trademark_boundary",
        "Official legal-and-compliance documentation: CLI-related product branding follows the trademark boundary.",
    ),
    (
        "doc_legal_claude_code_name_logo_trademark_boundary",
        "integrates_with",
        "claude_code_cli",
        "Trademark boundary applies alongside the Claude Code CLI surface.",
    ),
]

added_instances = 0
added_relations = 0

for inst in new_instances:
    if inst["id"] in instances:
        continue
    instances[inst["id"]] = inst
    data["instances"].append(inst)
    added_instances += 1
    class_source = f"class:{inst['class']}"
    triple = (class_source, "instance_of", inst["id"])
    if triple not in existing_triples:
        relations.append(
            {
                "source_id": class_source,
                "source_label": class_source,
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": inst["id"],
                "target_label": inst["label"],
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

ONTOLOGY.write_text(
    json.dumps(data, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

print(f"added_instances={added_instances} added_relations={added_relations}")
print(f"instances={len(data['instances'])} relations={len(relations)}")
