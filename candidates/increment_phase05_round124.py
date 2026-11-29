#!/usr/bin/env python3
"""Phase 05 round124 increment: VS Code deep-link scheme handler; provider-default telemetry matrix."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
J = BASE / "claude_code_ontology.json"
data = json.loads(J.read_text(encoding="utf-8"))

insts = {i["id"]: i for i in data["instances"]}
rels = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"] if isinstance(r, dict)}

new_instances = [
    {
        "id": "doc_deep_link_vscode_editor_tab_handler",
        "class": "Surface",
        "label": "VS Code extension handler vscode://anthropic.claude-code/open opens an editor tab, not a terminal window",
        "license_status": "official-doc-derived",
        "summary": "官方深链文档：VS Code 扩展自行注册 `vscode://anthropic.claude-code/open` 自定义 URL 处理程序；点击链接打开 Claude Code 编辑器标签页，而不是终端窗口。它与终端形态的 `claude-cli://` 方案并存，是不同的接入表面；具体参数以 VS Code 标签页启动文档为准。",
        "sources": ["https://code.claude.com/docs/en/deep-links.md"],
        "attributes": {
            "scheme": "vscode://anthropic.claude-code/open",
            "opens": "editor_tab",
            "distinct_from": "claude-cli:// terminal scheme",
        },
    },
    {
        "id": "doc_data_provider_default_telemetry_matrix",
        "class": "SecurityBoundary",
        "label": "Provider-default telemetry matrix: metrics, error reports and /feedback on for Claude API; off for Vertex/Bedrock/Foundry/AWS; surveys and WebFetch preflight run on every provider",
        "license_status": "official-doc-derived",
        "summary": "官方数据使用文档的提供商默认口径：Claude API 默认开启用量指标；错误报告仅在 Pro/Max/Ultra 登录、v2.1.198+、直连 Claude API 且无 ZDR/HIPAA 协议时开启；/feedback 报告默认开启。Google Cloud Agent Platform、Amazon Bedrock、Microsoft Foundry 与 Claude Platform on AWS 默认关闭上述三项，需对应 USE_VERTEX / USE_BEDROCK / USE_FOUNDRY / USE_ANTHROPIC_AWS 开关。会话质量调查与 WebFetch 域名安全检查不受提供商影响，在各提供商下均运行；Claude apps 网关凭证在 Anthropic 侧关闭用量分析、错误报告与调查评分。",
        "sources": ["https://code.claude.com/docs/en/data-usage.md"],
        "attributes": {
            "metrics_default": "Claude API on; Vertex/Bedrock/Foundry/AWS off unless USE_* flag",
            "error_reporting_default": "Pro/Max/Ultra, v2.1.198+, direct API, no ZDR/HIPAA; other providers off",
            "feedback_report_default": "Claude API on; third-party providers off",
            "survey_and_preflight": "run regardless of provider",
        },
    },
]

anchor_params = "doc_deep_link_open_parameters_prompt_inert_until_enter"
anchor_metrics = "doc_data_metrics_exclude_code_prompts_paths"
anchor_retention = "doc_data_retention_consumer_commercial_local_transcript_boundary"

new_relations = [
    ("class:Surface", "class:Surface", "instance_of", "instance_of",
     "doc_deep_link_vscode_editor_tab_handler", new_instances[0]["label"], ""),
    ("doc_deep_link_vscode_editor_tab_handler", new_instances[0]["label"], "integrates_with", "集成",
     anchor_params, insts[anchor_params]["label"], "official-public-docs"),
    ("class:SecurityBoundary", "class:SecurityBoundary", "instance_of", "instance_of",
     "doc_data_provider_default_telemetry_matrix", new_instances[1]["label"], ""),
    ("doc_data_provider_default_telemetry_matrix", new_instances[1]["label"], "integrates_with", "集成",
     anchor_metrics, insts[anchor_metrics]["label"], "official-public-docs"),
    ("doc_data_provider_default_telemetry_matrix", new_instances[1]["label"], "constrained_by", "受边界约束",
     anchor_retention, insts[anchor_retention]["label"], "official-public-docs"),
]

added_i, added_r = 0, 0
for i in new_instances:
    if i["id"] in insts:
        continue
    if any(i["label"] == x["label"] for x in data["instances"]):
        continue
    insts[i["id"]] = i
    added_i += 1

for sid, slabel, rel, rlabel, tid, tlabel, note in new_relations:
    key = (sid, rel, tid)
    if key in rels:
        continue
    rels[key] = {
        "source_id": sid, "source_label": slabel, "relation": rel,
        "relation_label": rlabel, "target_id": tid, "target_label": tlabel,
        "channel_or_note": note,
    }
    added_r += 1

data["instances"] = list(insts.values())
data["relations"] = list(rels.values())
J.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_i} relations={added_r}; total instances={len(data['instances'])} relations={len(data['relations'])}")
