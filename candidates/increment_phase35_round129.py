#!/usr/bin/env python3
"""Round129 (35-min phase): increment official-doc concepts not yet in ontology.

Sources: best-practices.md, channels.md, third-party-integrations.md, context-window.md
(https://code.claude.com/docs/en). Dedupes by instance id, label and triple.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
JSON_PATH = BASE / "claude_code_ontology.json"

DOC_BP = "https://code.claude.com/docs/en/best-practices.md"
DOC_CH = "https://code.claude.com/docs/en/channels.md"
DOC_DEP = "https://code.claude.com/docs/en/third-party-integrations.md"
DOC_CTX = "https://code.claude.com/docs/en/context-window.md"

NEW_INSTANCES = [
    {
        "id": "doc_best_practice_instruction_deterministic_enforcement_boundary",
        "class": "PermissionBoundary",
        "label": "指令确定性边界：模型解读的自由指令 vs 宿主强制规则（Deterministic vs non-deterministic instructions）",
        "license_status": "official-public-docs-derived",
        "summary": "官方最佳实践把指令分为两类：non-deterministic（提示词、CLAUDE.md、skill）由模型解读并自行决定如何执行，不保证逐条遵守；deterministic（hook、deny 权限规则、托管设置）由 Claude Code 宿主每次强制执行，与模型当轮决定无关。对照表覆盖做什么、可触碰范围、完成判定、花费上限与最终裁决；多数偏好与规则宜留给模型结合代码判断，只有必须永远发生或永远禁止的步骤才落到 hook、deny 规则或托管设置。",
        "sources": [DOC_BP],
        "attributes": {"area": "best-practices", "doc_key": "deterministic-vs-non-deterministic-instructions"},
    },
    {
        "id": "doc_channels_preview_provider_auth_runtime_boundary",
        "class": "SecurityBoundary",
        "label": "Channels 预览状态、提供方排除、认证与插件运行时边界（research preview availability boundary）",
        "license_status": "official-public-docs-derived",
        "summary": "Channels 处于 research preview：须经 claude.ai 登录或 Console API key 的 Anthropic 认证；Amazon Bedrock、Google Cloud Agent Platform、Microsoft Foundry 上不可用；Team 与 Enterprise 组织须管理员在组织层显式启用。每个频道以插件形式安装并自带凭证，预览内置 Telegram、Discord、iMessage，插件运行依赖 Bun。事件仅在会话打开期间到达；双向回复在终端只显示工具调用与发送确认，回复文本出现在对方平台。",
        "sources": [DOC_CH],
        "attributes": {"area": "channels", "doc_key": "preview-provider-auth-runtime-boundary"},
    },
    {
        "id": "doc_enterprise_deployment_option_comparison_overview",
        "class": "Product",
        "label": "企业部署选项概览比较（Teams/Enterprise、Console、Bedrock、AWS Marketplace、Agent Platform、Foundry）",
        "license_status": "official-public-docs-derived",
        "summary": "企业部署概览页按模型推理运行位置比较各选项：Claude for Teams/Enterprise 自服务订阅、Anthropic Console PAYG、Amazon Bedrock、Claude Platform on AWS（AWS Marketplace 计费）、Google Cloud Agent Platform、Microsoft Foundry；比较维度含计费方式、可用区域、默认开启的提示缓存、认证方式、成本追踪、是否附带 Web 端以及企业功能。在组织自有机架上运行云会话属于 self-hosted environments，是独立于推理提供方的另一轴线。",
        "sources": [DOC_DEP],
        "attributes": {"area": "deployment", "doc_key": "option-comparison-overview"},
    },
    {
        "id": "doc_compaction_large_file_reference_only_and_compact_hook_reinject",
        "class": "MemoryContext",
        "label": "压缩后大文件仅路径参考与 compact 来源 SessionStart hook 重注入边界",
        "license_status": "official-public-docs-derived",
        "summary": "长会话压缩后重读至多五个最近修改文件；超过 5,000 tokens 的文件仅以路径参考（Referenced file）形式返回，不回带文件内容。路径前置规则与子目录嵌套 CLAUDE.md 按需重载，压缩阶段随其余历史被摘要带走；匹配 compact 来源的 SessionStart hook 会再次运行，并把输出加入压缩后的上下文。",
        "sources": [DOC_CTX],
        "attributes": {"area": "context-window", "doc_key": "large-file-reference-only-compact-hook-reinject"},
    },
]

NEW_RELATIONS = [
    (
        "doc_best_practice_instruction_deterministic_enforcement_boundary",
        "integrates_with",
        "cap_skills_hooks_memory",
        "official docs: best-practices instruction enforcement grouping",
    ),
    (
        "doc_best_practice_instruction_deterministic_enforcement_boundary",
        "constrained_by",
        "doc_memory_files_context_not_enforced_config",
        "official docs: memory/CLAUDE.md are context, not enforced configuration",
    ),
    (
        "doc_channels_preview_provider_auth_runtime_boundary",
        "integrates_with",
        "chan_channels",
        "official docs: channels event surface",
    ),
    (
        "doc_channels_preview_provider_auth_runtime_boundary",
        "constrained_by",
        "doc_channel_enterprise_enable",
        "official docs: organization-level channel enablement gate",
    ),
    (
        "doc_enterprise_deployment_option_comparison_overview",
        "integrates_with",
        "doc_deployment_claude_for_teams",
        "official docs: deployment comparison anchored to Teams option",
    ),
    (
        "doc_compaction_large_file_reference_only_and_compact_hook_reinject",
        "integrates_with",
        "ctx_compact_clear",
        "official docs: compaction context grouping",
    ),
    (
        "doc_compaction_large_file_reference_only_and_compact_hook_reinject",
        "depends_on",
        "doc_context_compaction_reread_up_to_five_files_after_summary",
        "official docs: reread-up-to-five-files boundary precedes reference-only behavior",
    ),
]


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    inst_by_id = {i["id"]: i for i in data["instances"]}
    labels = {i.get("label", "") for i in data["instances"]}
    triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

    added_inst, added_rel = 0, 0
    for inst in NEW_INSTANCES:
        if inst["id"] in inst_by_id or inst["label"] in labels:
            continue
        data["instances"].append(inst)
        inst_by_id[inst["id"]] = inst
        labels.add(inst["label"])
        added_inst += 1

    for src, rel, tgt, note in NEW_RELATIONS:
        triple = (src, rel, tgt)
        if triple in triples or src not in inst_by_id or tgt not in inst_by_id:
            continue
        data["relations"].append(
            {
                "source_id": src,
                "source_label": inst_by_id[src]["label"],
                "relation": rel,
                "relation_label": rel,
                "target_id": tgt,
                "target_label": inst_by_id[tgt]["label"],
                "channel_or_note": note,
            }
        )
        triples.add(triple)
        added_rel += 1

    JSON_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_inst} relations={added_rel}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])}")


if __name__ == "__main__":
    main()
