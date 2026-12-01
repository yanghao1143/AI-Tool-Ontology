#!/usr/bin/env python3
"""Phase 05 round 192: add SDK system-prompt cache/record options and sampling-parameter boundary."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
existing_targets = existing_ids

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
CONFIG_SRC = "https://code.claude.com/docs/en/agent-sdk/configuration"
PROMPT_SRC = "https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts"
TOOL_SEARCH_SRC = "https://code.claude.com/docs/en/agent-sdk/tool-search"

anchors = [
    "agent_sdk_python",
    "agent_sdk_typescript",
    "doc_sdk_config_options_object_session",
    "doc_sdk_python_system_prompt_preset",
    "doc_prompt_cache_layer_ordering",
    "feat_system_prompt_snapshot",
    "doc_cache_resume_session_prefix_unchanged_within_ttl",
    "doc_tool_search_auto_threshold_context_ratio",
    "doc_tool_search_registered_tool_scope_mcp_and_custom",
]
missing = [a for a in anchors if a not in existing_targets]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

REL_LABELS = {
    "instance_of": "是实例",
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
    "exposes": "暴露能力",
}

new_instances = [
    {
        "id": "boundary_sdk_messages_sampling_params_not_options_fields",
        "class": "SecurityBoundary",
        "label": "Messages API 的 temperature、top_p、max_tokens 不在 Agent SDK options 对象中暴露",
        "license_status": "official-doc-derived",
        "summary": "官方 Agent SDK 配置文档：Messages API 请求参数 temperature、top_p 与 max_tokens 在 TypeScript 与 Python 的 options 对象上都没有对应字段；SDK 侧应改用 effort level 或支出上限，需要这些采样参数时直接调用 Messages API。本条只记录公开选项缺失边界与替代入口，不推断 SDK 请求组装或参数内部传递。",
        "sources": [CONFIG_SRC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "configuration: limit turns and spend; Messages API sampling parameters",
            "absent_options": ["temperature", "top_p", "max_tokens"],
            "documented_alternatives": ["effort level", "spend cap", "direct Messages API call"],
        },
    },
    {
        "id": "doc_sdk_prompt_exclude_dynamic_sections_cache_option",
        "class": "AgentSDK",
        "label": "excludeDynamicSections / exclude_dynamic_sections：将动态记忆位置移出预设系统提示以复用提示缓存",
        "license_status": "official-doc-derived",
        "summary": "官方系统提示文档：在 claude_code 预设系统提示对象上，TypeScript 的 excludeDynamicSections 与 Python 的 exclude_dynamic_sections 会把按用户变化的动态上下文移入首条用户消息；系统提示只保留静态预设与 append 文本，使相同配置在不同用户、机器和检出目录之间复用提示缓存条目。该选项仅用于预设对象形式；传入自定义提示时 SDK 忽略它。版本下限：TypeScript @anthropic-ai/claude-agent-sdk v0.2.98，Python claude-agent-sdk v0.1.58。条目只记录公开选项与缓存边界，不收录预设文本、记忆路径内部结构或缓存算法。",
        "sources": [PROMPT_SRC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "modifying-system-prompts: cache the static part of a preset prompt",
            "typescript_option": "excludeDynamicSections",
            "python_option": "exclude_dynamic_sections",
            "applies_to": "preset system prompt object only",
            "ignored_when": "custom prompt is passed instead of the preset",
            "version_floor": {
                "typescript": "0.2.98",
                "python": "0.1.58",
            },
        },
    },
    {
        "id": "doc_sdk_prompt_snapshot_recorded_prompt_option",
        "class": "AgentSDK",
        "label": "systemPrompt snapshot=false：SDK 会话系统提示词每请求重建的调试选项",
        "license_status": "official-doc-derived",
        "summary": "官方系统提示文档：preset 或 custom systemPrompt 对象上的 snapshot 字段控制 Claude Code 是否记录会话首请求提示词并在压缩前复用。snapshot=false 会在每次请求重建提示词，用于迭代提示词措辞；生产环境应保持记录开启，关闭记录会使会话提示缓存无法复用，在 API 强制保留 thinking 的场景下也会丢失早期 thinking。bare mode 默认关闭记录，除非显式设置 snapshot=true。版本下限：TypeScript v0.3.257，Python v0.2.153；记录 append/custom 提示词的默认行为要求 Claude Code v2.1.265，v2.1.268 之前未拉取功能标志的平台每次请求都会重建提示词且 snapshot 不生效。",
        "sources": [PROMPT_SRC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "modifying-system-prompts: change the prompt of an existing session",
            "option": "snapshot",
            "debug_mode": "false rebuilds the recorded system prompt on every request",
            "production_boundary": "keep recording on to preserve prompt-cache reuse and earlier enforced thinking",
            "version_floor": {
                "typescript": "0.3.257",
                "python": "0.2.153",
                "claude_code_recording_default": "2.1.265",
            },
        },
    },
    {
        "id": "doc_sdk_tool_search_core_tools_exempt_threshold_count",
        "class": "Capability",
        "label": "工具搜索阈值不计入 Bash、Read、Edit 等前置加载核心内置工具；Mod 延迟或前置加载会改变计数",
        "license_status": "official-doc-derived",
        "summary": "官方工具搜索文档：Bash、Read、Edit 等核心内置工具前置加载，不计入可延迟工具定义的阈值计数；插件中的 mod 可以延迟某个工具或改为前置加载，从而改变被计数的定义集合。本条只记录阈值计数边界与工具来源范围，不推断工具发现评分、schema 加载顺序或内部排序。",
        "sources": [TOOL_SEARCH_SRC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "tool-search: configure tool search and deferral threshold counting",
            "exempt_core_builtin_tools": ["Bash", "Read", "Edit"],
            "mod_effect": "a mod may defer a tool or load it upfront, changing the counted definitions",
        },
    },
]

planned = [
    ("class:SecurityBoundary", "instance_of", "boundary_sdk_messages_sampling_params_not_options_fields"),
    ("doc_sdk_config_options_object_session", "constrained_by", "boundary_sdk_messages_sampling_params_not_options_fields"),
    ("boundary_sdk_messages_sampling_params_not_options_fields", "integrates_with", "agent_sdk_python"),
    ("boundary_sdk_messages_sampling_params_not_options_fields", "integrates_with", "agent_sdk_typescript"),

    ("class:AgentSDK", "instance_of", "doc_sdk_prompt_exclude_dynamic_sections_cache_option"),
    ("agent_sdk_typescript", "exposes", "doc_sdk_prompt_exclude_dynamic_sections_cache_option"),
    ("agent_sdk_python", "exposes", "doc_sdk_prompt_exclude_dynamic_sections_cache_option"),
    ("doc_sdk_prompt_exclude_dynamic_sections_cache_option", "integrates_with", "doc_prompt_cache_layer_ordering"),
    ("doc_sdk_prompt_exclude_dynamic_sections_cache_option", "integrates_with", "doc_sdk_python_system_prompt_preset"),
    ("doc_sdk_prompt_exclude_dynamic_sections_cache_option", "integrates_with", "doc_sdk_config_options_object_session"),

    ("class:AgentSDK", "instance_of", "doc_sdk_prompt_snapshot_recorded_prompt_option"),
    ("agent_sdk_typescript", "exposes", "doc_sdk_prompt_snapshot_recorded_prompt_option"),
    ("agent_sdk_python", "exposes", "doc_sdk_prompt_snapshot_recorded_prompt_option"),
    ("doc_sdk_prompt_snapshot_recorded_prompt_option", "integrates_with", "feat_system_prompt_snapshot"),
    ("doc_sdk_prompt_snapshot_recorded_prompt_option", "integrates_with", "doc_cache_resume_session_prefix_unchanged_within_ttl"),
    ("doc_sdk_prompt_snapshot_recorded_prompt_option", "integrates_with", "doc_sdk_config_options_object_session"),

    ("class:Capability", "instance_of", "doc_sdk_tool_search_core_tools_exempt_threshold_count"),
    ("doc_sdk_tool_search_core_tools_exempt_threshold_count", "integrates_with", "doc_tool_search_auto_threshold_context_ratio"),
    ("doc_sdk_tool_search_core_tools_exempt_threshold_count", "integrates_with", "doc_tool_search_registered_tool_scope_mcp_and_custom"),
]

by_id = {i["id"]: i for i in instances}
new_by_id = {inst["id"]: inst for inst in new_instances}
existing_targets.update(new_by_id)
label_by_id = {**by_id, **new_by_id}
added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        continue
    instances.append(inst)
    by_id[inst["id"]] = inst
    label_by_id[inst["id"]] = inst
    added_inst += 1

def label_of(endpoint: str) -> str:
    if endpoint.startswith("class:"):
        return endpoint
    return label_by_id[endpoint]["label"]

added_rel = 0
for src, rel, tgt in planned:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if not src.startswith("class:") and src not in existing_targets:
        raise SystemExit(f"dangling source endpoint in {triple}")
    if tgt not in existing_targets:
        raise SystemExit(f"dangling target endpoint in {triple}")
    relations.append({
        "source_id": src,
        "source_label": label_of(src),
        "relation": rel,
        "relation_label": REL_LABELS[rel],
        "target_id": tgt,
        "target_label": label_of(tgt),
        "channel_or_note": "official Claude Code Agent SDK public documentation",
    })
    added_rel += 1

ONTOLOGY.write_text(
    json.dumps(
        {
            "ontology": data["ontology"],
            "instances": instances,
            "relations": relations,
            "boundaries": data["boundaries"],
        },
        ensure_ascii=False,
        indent=2,
    ),
    encoding="utf-8",
)
print(f"added instances={added_inst} relations={added_rel} total instances={len(instances)} relations={len(relations)}")
