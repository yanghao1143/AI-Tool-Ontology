#!/usr/bin/env python3
"""20-minute phase round 2: add verified official settings, hook and cache concepts."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
p = BASE / "claude_code_ontology.json"
d = json.loads(p.read_text(encoding="utf-8"))
inst = d["instances"]
rel = d["relations"]
by_id = {i["id"]: i for i in inst}
ids = set(by_id)
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}

changelog = "https://code.claude.com/docs/en/changelog"
teams = "https://code.claude.com/docs/en/agent-teams"
settings = "https://code.claude.com/docs/en/settings"

new = [
    {
        "id": "doc_setting_prompt_cache_ttl",
        "class": "Capability",
        "label": "promptCacheTtl：主对话提示缓存保留时长设置",
        "license_status": "official-public-docs-derived",
        "summary": "promptCacheTtl 允许 API-key 与云提供商用户把主对话提示缓存保持在 1 小时；默认短 TTL 场景下主对话与子代理分别按配置口径统计缓存保留边界。",
        "sources": [changelog, settings],
        "attributes": {"setting_key": "promptCacheTtl", "example_value": "1h", "scope": "main-conversation-prompt-cache"},
    },
    {
        "id": "doc_setting_subagent_prompt_cache_ttl",
        "class": "Capability",
        "label": "subagentPromptCacheTtl：子代理提示缓存保留时长设置",
        "license_status": "official-public-docs-derived",
        "summary": "子代理提示缓存默认按较短时长保留；subagentPromptCacheTtl 可设为 1h 延长保留，1 小时缓存写入在 API 侧按更高费率计费，本体只记录设置边界不固化账单金额。",
        "sources": [changelog, teams, settings],
        "attributes": {"setting_key": "subagentPromptCacheTtl", "example_value": "1h", "scope": "subagent-prompt-cache"},
    },
    {
        "id": "doc_hook_updated_input_validation",
        "class": "HookEvent",
        "label": "Hook updatedInput 输入校验：未知键丢弃、工具拒绝时阻断调用",
        "license_status": "official-public-docs-derived",
        "summary": "PreToolUse 与 PermissionRequest Hook 返回的 updatedInput 按 Claude 自身输入规则校验；未知键被移除，工具拒绝的输入会导致调用被拒绝；该字段用于改写工具参数，不替代权限审批。",
        "sources": [changelog, settings],
        "attributes": {"field": "updatedInput", "validated_input_scope": ["PreToolUse", "PermissionRequest"]},
    },
    {
        "id": "doc_hook_disable_all_hooks_managed_hierarchy",
        "class": "SecurityBoundary",
        "label": "disableAllHooks 与托管 Hook 层级：用户设置不能关闭组织托管 Hook",
        "license_status": "official-public-docs-derived",
        "summary": "disableAllHooks 开关受托管设置层级约束；非托管用户设置不能禁用组织策略下发的托管 Hook。该边界区分个人 Hook 关闭权限与组织策略强制 Hook。",
        "sources": [changelog, settings],
        "attributes": {"setting_key": "disableAllHooks", "hierarchy": "managed-settings"},
    },
]

links = [
    ("doc_setting_prompt_cache_ttl", "depends_on", "doc_cache_ttl_request_lifetime", "主对话 TTL 设置挂靠既有缓存 TTL 与请求生命周期概念"),
    ("doc_setting_subagent_prompt_cache_ttl", "depends_on", "doc_cache_ttl_request_lifetime", "子代理 TTL 设置挂靠既有缓存 TTL 与请求生命周期概念"),
    ("doc_setting_subagent_prompt_cache_ttl", "integrates_with", "doc_agent_team_context_communication", "队友/子代理缓存时长与独立上下文窗口通信口径衔接"),
    ("doc_hook_updated_input_validation", "integrates_with", "hook_pretooluse_serialize_block", "输入校验补充既有 Hook 序列化失败阻塞边界"),
    ("doc_hook_updated_input_validation", "constrained_by", "doc_hook_io_exit_code_contract", "updatedInput 结果仍受 Hook JSON 输入输出与退出码契约约束"),
    ("doc_hook_disable_all_hooks_managed_hierarchy", "constrained_by", "doc_mdm_policy_managed_settings_source", "托管 Hook 不可被个人设置关闭，纳入组织托管设置边界"),
]

relation_labels = {
    "instance_of": "instance of",
    "depends_on": "依赖",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
}

added_inst = 0
added_rel = 0
for item in new:
    if item["id"] in ids:
        continue
    inst.append(item)
    ids.add(item["id"])
    by_id[item["id"]] = item
    added_inst += 1
    triple = ("class:" + item["class"], "instance_of", item["id"])
    if triple not in triples:
        rel.append(
            {
                "source_id": "class:" + item["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": item["id"],
                "target_label": item["label"],
                "source_label": item["class"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            }
        )
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    if sid not in by_id or tid not in by_id:
        continue
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si, ti = by_id[sid], by_id[tid]
    rel.append(
        {
            "source_id": sid,
            "relation": prop,
            "relation_label": relation_labels.get(prop, prop),
            "target_id": tid,
            "target_label": ti["label"],
            "source_label": si["label"],
            "channel_or_note": note,
        }
    )
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances", added_inst, "added relations", added_rel, "total", len(inst), len(rel), len(d["boundaries"]))
