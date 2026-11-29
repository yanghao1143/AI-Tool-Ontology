#!/usr/bin/env python3
"""Round147 phase00: merge verified changelog-derived ABox entries into ontology JSON."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(ROOT, "claude_code_ontology.json")
CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW_INSTANCES = [
    {
        "id": "entry_2_1_332_default_1m_context_window_providers",
        "class": "Capability",
        "label": "Opus 4.7+ 与 Fable 在 Bedrock/Vertex/Foundry/网关默认 1M 上下文窗口；CLAUDE_CODE_DISABLE_1M_CONTEXT=1 保留 200K",
        "license_status": "official-document-derived-entry",
        "summary": "Opus 4.7+ 及 Fable 在 Bedrock、Vertex、Foundry 与 Claude 应用网关默认使用 1M 上下文窗口，不带 [1m] 后缀；设置 CLAUDE_CODE_DISABLE_1M_CONTEXT=1 可保留 200K。仅记录窗口默认值与开关边界，不推断模型服务内部配额。",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "topic": "changelog entry", "env_var": "CLAUDE_CODE_DISABLE_1M_CONTEXT"},
    },
    {
        "id": "entry_2_1_332_bedrock_vertex_unavailable_model_remembered_day",
        "class": "Capability",
        "label": "Bedrock/Vertex 启动模型检查：账号不可用模型记忆约一天，不再每次启动复查",
        "license_status": "official-document-derived-entry",
        "summary": "Bedrock 与 Vertex 启动时检查到账号不可用的模型会被记住约一天，避免每次启动重复检查；仅记录缓存行为与时效边界，不收录凭据或内部模型目录。",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "topic": "changelog entry"},
    },
    {
        "id": "entry_2_1_332_ultrareview_post_direct_pr_comment",
        "class": "CIIntegration",
        "label": "/ultrareview --post 评审结果到达后直接发布 PR 评论并打印评论链接，不再另起云会话",
        "license_status": "official-document-derived-entry",
        "summary": "UltraReview --post 在发现结果到达时直接发布拉取请求评论并输出评论链接，不再启动第二个云会话执行发帖；记录命令行为边界，不推断云端任务内部实现。",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "topic": "changelog entry"},
    },
    {
        "id": "entry_2_1_332_ultrareview_symbolic_ref_excluded_local_checkout",
        "class": "SecurityBoundary",
        "label": "UltraReview 上传本地 checkout 排除符号引用；当前分支为符号引用时拒绝并说明",
        "license_status": "official-document-derived-entry",
        "summary": "macOS 与 Linux 上 UltraReview 上传本地 checkout 时不带符号引用；当前分支为符号引用的 checkout 会被拒绝并给出说明。仅记录上传范围与拒绝条件，不收录 Git 内部对象结构。",
        "sources": [CHANGELOG],
        "attributes": {"version": "2.1.332", "topic": "changelog entry"},
    },
]

NEW_RELATIONS = [
    ("entry_2_1_332_default_1m_context_window_providers", "instance_of", "Capability", ""),
    ("entry_2_1_332_default_1m_context_window_providers", "integrates_with", "model_service_claude", "官方 changelog：默认 1M 窗口覆盖托管 Claude 模型通道"),
    ("entry_2_1_332_default_1m_context_window_providers", "integrates_with", "feat_third_party_provider", "官方 changelog：Bedrock / Vertex / Foundry 第三方提供商"),
    ("entry_2_1_332_bedrock_vertex_unavailable_model_remembered_day", "instance_of", "Capability", ""),
    ("entry_2_1_332_bedrock_vertex_unavailable_model_remembered_day", "integrates_with", "improve_bedrock_vertex_switch_older_available_model_same_tier", "官方 changelog：Bedrock/Vertex 启动模型可用性检查与回退同属提供商模型选择链路"),
    ("entry_2_1_332_ultrareview_post_direct_pr_comment", "instance_of", "CIIntegration", ""),
    ("entry_2_1_332_ultrareview_post_direct_pr_comment", "exposes", "ci_code_review_service", "官方 changelog：--post 直接发布 PR 评论"),
    ("entry_2_1_332_ultrareview_post_direct_pr_comment", "integrates_with", "cli_cmd_ultrareview", "官方 changelog：/ultrareview --post 命令行为"),
    ("entry_2_1_332_ultrareview_symbolic_ref_excluded_local_checkout", "instance_of", "SecurityBoundary", ""),
    ("entry_2_1_332_ultrareview_symbolic_ref_excluded_local_checkout", "integrates_with", "cli_cmd_ultrareview", "官方 changelog：本地 checkout 上传范围与符号引用拒绝条件"),
]


def main():
    with open(JSON_PATH, encoding="utf-8") as f:
        ont = json.load(f)

    existing_ids = {i["id"] for i in ont["instances"]}
    existing_labels = {i["label"] for i in ont["instances"]}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}
    instance_by_id = {i["id"]: i for i in ont["instances"]}

    added_inst = 0
    for inst in NEW_INSTANCES:
        if inst["id"] in existing_ids or inst["label"] in existing_labels:
            print(f"skip duplicate instance: {inst['id']}")
            continue
        missing = [k for k in ("id", "class", "label", "license_status", "summary") if not inst.get(k)]
        if missing:
            print(f"drop incomplete {inst['id']}: {missing}")
            continue
        ont["instances"].append(inst)
        instance_by_id[inst["id"]] = inst
        existing_ids.add(inst["id"])
        existing_labels.add(inst["label"])
        added_inst += 1

    added_rel = 0
    for src, rel, tgt, note in NEW_RELATIONS:
        if src not in existing_ids or tgt not in existing_ids and tgt not in {c["id"] for c in []}:
            # instance_of targets the TBox class; verify other targets exist
            if rel != "instance_of" and tgt not in instance_by_id:
                print(f"drop dangling relation: {src} {rel} {tgt}")
                continue
        if (src, rel, tgt) in existing_rel:
            print(f"skip duplicate relation: {src} {rel} {tgt}")
            continue
        src_inst = instance_by_id.get(src)
        tgt_inst = instance_by_id.get(tgt)
        ont["relations"].append({
            "source_id": src,
            "source_label": src_inst["label"] if src_inst else src,
            "relation": rel,
            "relation_label": rel,
            "target_id": tgt,
            "target_label": tgt_inst["label"] if tgt_inst else tgt,
            "channel_or_note": note,
        })
        existing_rel.add((src, rel, tgt))
        added_rel += 1

    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(ont, f, ensure_ascii=False, indent=2)

    print(f"added instances={added_inst} relations={added_rel}")
    print(f"total instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont['boundaries'])}")


if __name__ == "__main__":
    main()
