#!/usr/bin/env python3
"""Phase 20 round 97: incremental changelog entries (2.1.329/330), deduped against disk JSON."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

CHANGELOG = "https://code.claude.com/docs/en/changelog"

new_instances = [
    {
        "id": "entry_2_1_330_runner_push_outcome_on_release",
        "class": "Capability",
        "label": "self-hosted-runner --push-outcome-on-release 发布时推送会话结果开关",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.329/330：runner 标志 --push-outcome-on-release 控制会话结束发布时推送结果；修复大仓库恢复会话丢失已推送工作，以及该标志误删 git 主机上会话分支的问题。边界：仅描述公开 CLI 标志行为，不收录内部推送实现。",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "topic": "entry_2_1_330_runner_push_outcome_on_release", "changelog_version": "2.1.330"},
    },
    {
        "id": "entry_2_1_330_runner_startup_timeout_min",
        "class": "Capability",
        "label": "self-hosted-runner --startup-timeout-min 启动挂起超时分钟数",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.330（另见 2.1.309）：runner 启动阶段挂起超时阈值标志 --startup-timeout-min；修复每次启动都挂起时会话仍显示工作中，以及子代理首条提示仍在运行时被超时停止的问题。",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "topic": "entry_2_1_330_runner_startup_timeout_min", "changelog_version": "2.1.330"},
    },
    {
        "id": "entry_2_1_330_runner_pkill_ignore_ancestors",
        "class": "Capability",
        "label": "runner Linux pkill --ignore-ancestors 进程树隔离边界",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.330：Linux 自托管 runner 会话内 pkill -f 曾以退出码 144 结束自身 shell 或 runner；需要带 --ignore-ancestors 的 pkill，避免命中祖先进程。属进程树隔离边界，不收录内部进程管理结构。",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "topic": "entry_2_1_330_runner_pkill_ignore_ancestors", "changelog_version": "2.1.330"},
    },
    {
        "id": "entry_2_1_330_runner_last_poll_age_seconds_metric",
        "class": "Capability",
        "label": "runner last_poll_age_seconds 轮询年龄遥测字段",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.330：runner 遥测字段 last_poll_age_seconds；修复从未成功轮询时误读为 0 的问题。仅记录公开指标字段名与口径，不收录内部上报实现。",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "topic": "entry_2_1_330_runner_last_poll_age_seconds_metric", "changelog_version": "2.1.330"},
    },
    {
        "id": "entry_2_1_329_mcp_octet_stream_attachment_bin_fix",
        "class": "Tool",
        "label": "MCP/网页 application/octet-stream 附件不再另存为 .bin",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.329：MCP 服务器或网站以 application/octet-stream 发送的 PDF、图片、.docx/.xlsx/.pptx 曾被保存为 .bin 导致无法读取；修复后按原类型保留。边界：附件类型识别与读取范围，不收录内部文件解析器结构。",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "topic": "entry_2_1_329_mcp_octet_stream_attachment_bin_fix", "changelog_version": "2.1.329"},
    },
    {
        "id": "entry_2_1_329_code_review_gh_pr_diff_target",
        "class": "Capability",
        "label": "/code-review 按 PR 编号经 gh pr diff 评审目标拉取请求",
        "license_status": "changelog-derived",
        "summary": "官方 changelog 2.1.329：/code-review <pr number> 改用 gh pr diff 读取目标 PR，避免误评审检出分支；--fix 或传入 PR URL 时若 gh pr diff 被拒绝或失败则停止且不评审。",
        "sources": [CHANGELOG],
        "attributes": {"origin": "official-changelog", "topic": "entry_2_1_329_code_review_gh_pr_diff_target", "changelog_version": "2.1.329"},
    },
]

# relation mounts: (new_id, anchor_id, relation)
mounts = [
    ("entry_2_1_330_runner_push_outcome_on_release", "cli_cmd_self_hosted_runner", "integrates_with"),
    ("entry_2_1_330_runner_startup_timeout_min", "cli_cmd_self_hosted_runner", "integrates_with"),
    ("entry_2_1_330_runner_pkill_ignore_ancestors", "cli_cmd_self_hosted_runner", "integrates_with"),
    ("entry_2_1_330_runner_last_poll_age_seconds_metric", "cli_cmd_self_hosted_runner", "integrates_with"),
    ("entry_2_1_329_mcp_octet_stream_attachment_bin_fix", "tool_send_user_file", "integrates_with"),
    ("entry_2_1_329_code_review_gh_pr_diff_target", "bp_code_review_subagent", "integrates_with"),
]

REL_LABELS = {
    "instance_of": "归类为",
    "implements": "实现",
    "depends_on": "依赖",
    "integrates_with": "集成",
    "exposes": "提供能力",
    "delegates_to": "委派",
    "connects_via": "经由协议连通",
    "constrained_by": "受边界约束",
    "bundles": "捆绑",
    "communicates_with": "通信",
    "offers": "提供",
    "serves_backend_for": "作为后端服务于",
    "exposes_surface": "暴露接入面",
    "documented_by": "由公开文档说明",
}

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ont["instances"]}
existing_labels = {i["label"].lower() for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}
anchor_labels = {i["id"]: i["label"] for i in ont["instances"]}

added_inst, added_rel = [], []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        print("skip duplicate instance:", inst["id"])
        continue
    ont["instances"].append(inst)
    existing_ids.add(inst["id"])
    existing_labels.add(inst["label"].lower())
    added_inst.append(inst["id"])

for src, tgt, rel in mounts:
    if src not in existing_ids:
        continue
    if tgt not in anchor_labels:
        raise SystemExit(f"missing anchor {tgt}")
    triple = (src, rel, tgt)
    if triple in existing_triples:
        print("skip duplicate relation:", triple)
        continue
    ont["relations"].append({
        "source_id": src,
        "source_label": anchor_labels.get(src, next(i["label"] for i in ont["instances"] if i["id"] == src)),
        "relation": rel,
        "relation_label": REL_LABELS[rel],
        "target_id": tgt,
        "target_label": anchor_labels[tgt],
        "channel_or_note": "",
    })
    existing_triples.add(triple)
    added_rel.append(triple)

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print("instances added:", added_inst)
print("relations added:", added_rel)
print("totals:", len(ont["instances"]), len(ont["relations"]), len(ont["boundaries"]))
