#!/usr/bin/env python3
"""Phase 30 round 179: add uncovered organization Mod guard boundary concepts."""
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
existing_targets = {i["id"] for i in instances}

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
ADMIN = "https://code.claude.com/docs/en/admin.md"

new_instances = [
    {
        "id": "doc_mod_guard_filtered_prompt_skill_session_hooks",
        "class": "HookEvent",
        "label": "Guard 跳过的用户 Mod 提示、技能、归因与会话钩子事件组（guard-filtered prompt, skill, attribution and session hook events）",
        "license_status": "official-doc-derived",
        "summary": "官方 Mod 组织管理文档：sec-default@builtin guard 加载时，用户安装 Mod 注册在 prompt.compose、prompt.section、prompt.context、prompt.attachment、skill.prompt、attribution.text、session.compact、settings.read 以及 session.append（door=attachment/hook-context/compaction）行上的钩子不会运行；v2.1.299 及以后 /plugin 的 Errors 标签页逐条列出这些被跳过的钩子。只有计入组织自有的 Mod 才能运行这些钩子；把 guard 从 prependPlugins 移除会恢复这些钩子，同时失去全部 guard 防护。classic.<Event> 设置钩子事件已单独建模；本条只归集其余被过滤事件与边界，不建模内部会话行存储或队列实现。",
        "sources": [ADMIN + "#know-which-hooks-of-a-users-mod-dont-run"],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "admin-mods",
            "topic": "guard-filtered user-mod prompt skill attribution session hook event set",
        },
    },
    {
        "id": "doc_mod_direct_api_call_approval_skip_and_guard_precedence",
        "class": "PermissionBoundary",
        "label": "Mod 直连 API 调用的审批跳过范围与 Guard 优先级（direct Mod API call approval skip and guard precedence）",
        "license_status": "official-doc-derived",
        "summary": "官方 Mod 组织管理文档：Mod 自身发出的 $.fs 与 $.process 调用可以越过权限规则和 PreToolUse 钩子；$.tool.call 与 $.mcp.call 可以越过权限规则、权限提示、钩子 ask 以及自动模式分类器。guard 加载时，deny 规则拒绝的调用仍被拒绝，ask 规则仍触发提示，PreToolUse 钩子阻断的调用仍被阻断；若调用被 Mod 改写，托管 PreToolUse 钩子会在改写后的调用上再次运行。条目只记录公开的审批优先级与绕过边界，不收录文件/进程内部实现或未公开的策略检查。",
        "sources": [ADMIN + "#know-what-happens-by-default"],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "admin-mods",
            "topic": "mod fs process tool mcp call bypass and guard rule hook precedence",
        },
    },
    {
        "id": "doc_mod_network_policy_fetch_and_process_gap",
        "class": "SecurityBoundary",
        "label": "Mod 网络策略覆盖缺口：$.http.fetch 与 $.process.run 出站通道（Mod network policy fetch and process gap）",
        "license_status": "official-doc-derived",
        "summary": "官方 Mod 组织管理文档：既有网络策略并不覆盖每条 Mod 通道：组织 WebFetch 策略、WebFetch deny 规则或 CLAUDE_CODE_DISABLE_WEB_FETCH 不会阻止 Mod 的 $.http.fetch；CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC 只停止内置 Mod 以及携带会话 Anthropic 凭证的 $.http.fetch 请求，不阻止用户安装 Mod 的其他请求；经 $.process.run 启动的程序以用户自身访问权限联网。要关闭这些通道，应阻止用户 Mod 加载，或在组织策略 Mod 中处理 $.http.fetch。条目仅记录公开策略覆盖边界，不建模沙箱隔离、凭证格式或进程网络栈细节。",
        "sources": [ADMIN + "#know-which-controls-still-apply"],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "admin-mods",
            "topic": "mod http.fetch and process.run outbound policy gap",
        },
    },
]

new_relations = [
    {
        "source_id": "doc_mod_guard_filtered_prompt_skill_session_hooks",
        "relation": "integrates_with",
        "target_id": "doc_admin_builtin_guard_sec_default",
        "channel_or_note": "被过滤事件组挂载到内置 guard 的跳过规则",
    },
    {
        "source_id": "doc_mod_guard_filtered_prompt_skill_session_hooks",
        "relation": "integrates_with",
        "target_id": "feat_mods",
        "channel_or_note": "事件组属于 Mod 钩子生命周期",
    },
    {
        "source_id": "doc_mod_guard_filtered_prompt_skill_session_hooks",
        "relation": "integrates_with",
        "target_id": "doc_mod_reference_files_hook_function_events_elements",
        "channel_or_note": "事件命名与 Mod 参考文档对齐",
    },
    {
        "source_id": "doc_mod_direct_api_call_approval_skip_and_guard_precedence",
        "relation": "constrained_by",
        "target_id": "doc_admin_builtin_guard_sec_default",
        "channel_or_note": "跳过范围受 guard 加载时的规则与钩子优先级约束",
    },
    {
        "source_id": "doc_mod_direct_api_call_approval_skip_and_guard_precedence",
        "relation": "integrates_with",
        "target_id": "feat_mods",
        "channel_or_note": "审批边界作用于 Mod API 调用链",
    },
    {
        "source_id": "doc_mod_direct_api_call_approval_skip_and_guard_precedence",
        "relation": "integrates_with",
        "target_id": "doc_mod_api_fs_namespace",
        "channel_or_note": "$.fs 调用可越过权限规则与 PreToolUse 钩子",
    },
    {
        "source_id": "doc_mod_direct_api_call_approval_skip_and_guard_precedence",
        "relation": "integrates_with",
        "target_id": "doc_mod_api_process_namespace",
        "channel_or_note": "$.process 调用可越过权限规则与 PreToolUse 钩子",
    },
    {
        "source_id": "doc_mod_direct_api_call_approval_skip_and_guard_precedence",
        "relation": "integrates_with",
        "target_id": "doc_mod_api_mcp_call_namespace",
        "channel_or_note": "$.mcp.call 与 $.tool.call 可越过规则、提示、钩子 ask 与分类器",
    },
    {
        "source_id": "doc_mod_network_policy_fetch_and_process_gap",
        "relation": "constrained_by",
        "target_id": "settings_managed",
        "channel_or_note": "出站缺口边界由托管策略与组织 Mod 策略收口",
    },
    {
        "source_id": "doc_mod_network_policy_fetch_and_process_gap",
        "relation": "integrates_with",
        "target_id": "doc_mod_api_http_fetch_namespace",
        "channel_or_note": "$.http.fetch 不被 WebFetch 策略与禁用开关直接覆盖",
    },
    {
        "source_id": "doc_mod_network_policy_fetch_and_process_gap",
        "relation": "integrates_with",
        "target_id": "doc_mod_api_process_namespace",
        "channel_or_note": "$.process.run 启动程序以用户权限联网",
    },
    {
        "source_id": "doc_mod_network_policy_fetch_and_process_gap",
        "relation": "integrates_with",
        "target_id": "feat_mods",
        "channel_or_note": "网络通道缺口属于 Mod 运行边界",
    },
]

for inst in new_instances:
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    if inst["label"] in existing_labels:
        raise SystemExit(f"duplicate instance label: {inst['label']}")
    missing = [t for t in {r["target_id"] for r in new_relations if r["source_id"] == inst["id"]} if t not in existing_targets]
    if missing:
        raise SystemExit(f"dangling target: {missing}")
    instances.append(inst)

anchor_label = {i["id"]: i["label"] for i in instances}
for rel in new_relations:
    triple = (rel["source_id"], rel["relation"], rel["target_id"])
    if triple in existing_triples:
        continue
    if rel["target_id"] not in existing_targets:
        raise SystemExit(f"dangling relation target: {rel['target_id']}")
    relations.append(
        {
            "source_id": rel["source_id"],
            "source_label": anchor_label[rel["source_id"]],
            "relation": rel["relation"],
            "relation_label": rel["relation"],
            "target_id": rel["target_id"],
            "target_label": anchor_label[rel["target_id"]],
            "channel_or_note": rel["channel_or_note"],
        }
    )

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added {len(new_instances)} instances, {len(new_relations)} relations; total {len(instances)} instances, {len(relations)} relations")
