#!/usr/bin/env python3
"""Phase 15 round 176: add remaining official documentation records."""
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

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
CHANGELOG = "https://code.claude.com/docs/en/changelog.md"
MEASURE_DOC = "https://code.claude.com/docs/en/plugins/measure.md"
MOD_TEST_DOC = "https://code.claude.com/docs/en/plugins/mods/test.md"
DEPENDENCY_DOC = "https://code.claude.com/docs/en/plugins/dependencies.md"

anchors = [
    "tool_glob",
    "mod_test_kit_no_session_network",
    "doc_mod_test_stub_fake_session_policy_test",
    "doc_costs_usage_command_organization_management",
    "plugin_cost_usage_measurement",
    "plugin_dependency_semver_range",
    "doc_plugin_dependency_install_disable_uninstall",
    "doc_plugin_dependency_cross_marketplace_allowlist_boundary",
]
missing = [a for a in anchors if a not in existing_ids]
if missing:
    raise SystemExit(f"missing relation anchors: {missing}")

new_instances = [
    {
        "id": "entry_2_1_332_glob_windows_parallel_walk",
        "class": "Capability",
        "label": "Glob parallel directory walk on Windows with >=6 CPUs; time-limited search keeps partial results",
        "license_status": "official-changelog-derived-entry",
        "summary": "Changelog 2.1.332: large local folders on Windows machines with six or more CPUs are walked in parallel; a Glob search stopped at its time limit lists what it found so far. The entry records the documented performance behavior and partial-result boundary; it does not expose internal thread scheduling or directory-walk implementation.",
        "sources": [CHANGELOG],
        "attributes": {
            "provenance_timestamp": now,
            "version": "2.1.332",
            "platform": "Windows",
            "topic": "Glob parallel walk and time-limit partial results",
        },
    },
    {
        "id": "doc_mod_test_mock_clock_timer",
        "class": "Capability",
        "label": "Mod test mock.clock: controlled clock for timer-driven mod tests",
        "license_status": "official-doc-derived",
        "summary": "Official Mod test documentation: mock.clock(on) returns a mock clock that starts at 0, or at a supplied milliseconds epoch, and advances only when the test advances it; a timer-driven mod test therefore does not wait for real elapsed time. This entry records the public test-kit control surface only, not production timer scheduling or internal clock implementation.",
        "sources": [MOD_TEST_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "plugins/mods/test",
            "topic": "Mod test controlled mock clock for timer tests",
        },
    },
    {
        "id": "doc_mod_test_expect_matcher_api",
        "class": "Capability",
        "label": "Mod test expect matcher: toBe, toEqual, toHaveLength and promise resolves/rejects assertions",
        "license_status": "official-doc-derived",
        "summary": "Official Mod test documentation: test files import expect and test from the claude-code/testing module; expect exposes assertions such as toBe, toEqual and toHaveLength, negation through .not, and promise settlement checks through .resolves or .rejects. The entry records the public assertion API surface and excludes test runner internals.",
        "sources": [MOD_TEST_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "plugins/mods/test",
            "topic": "Mod test expectation matcher API",
        },
    },
    {
        "id": "doc_usage_component_share_attribution",
        "class": "Capability",
        "label": "/usage component share attribution: skills, subagents, plugins and MCP servers as share of recent usage",
        "license_status": "official-doc-derived",
        "summary": "Official measure-plugin documentation: on supported plans the /usage breakdown attributes recent usage to skills, subagents, plugins and MCP servers as a share of the total. The entry records this usage-decomposition dimension; it does not record billing amounts, private repository details, or internal attribution scoring.",
        "sources": [MEASURE_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "plugins/measure",
            "topic": "Usage share attribution to skills, subagents, plugins and MCP servers",
        },
    },
    {
        "id": "doc_plugin_dependency_version_resolution",
        "class": "Plugin",
        "label": "Plugin dependency version resolution: tag range, combined constraints, non-git source and synced-plugin match",
        "license_status": "official-doc-derived",
        "summary": "Official dependencies documentation: a constrained dependency resolves to the highest git tag satisfying the range; several installed plugins' ranges combine and must overlap; npm, archive and command sources are checked against the installed version while tag-based resolution does not control the fetched source; claude.ai synced plugins match by name and enabled status under the documented conditions. This record attaches to the existing semver-range, lifecycle and cross-marketplace allowlist anchors and excludes source-fetch credentials or internal resolver data.",
        "sources": [DEPENDENCY_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "source_section": "plugins/dependencies",
            "topic": "Plugin dependency version resolution and constraint combination",
        },
    },
]

new_relations = [
    {
        "source_id": "entry_2_1_332_glob_windows_parallel_walk",
        "relation": "integrates_with",
        "target_id": "tool_glob",
        "channel_or_note": "Parallel-walk and partial-result behavior挂接 Glob 文件搜索工具",
    },
    {
        "source_id": "doc_mod_test_mock_clock_timer",
        "relation": "integrates_with",
        "target_id": "mod_test_kit_no_session_network",
        "channel_or_note": "受控 mock clock 挂接 Mod 无会话、无网络测试套件",
    },
    {
        "source_id": "doc_mod_test_mock_clock_timer",
        "relation": "integrates_with",
        "target_id": "doc_mod_test_stub_fake_session_policy_test",
        "channel_or_note": "定时测试时钟与存根/策略 Mod 测试记录同属 Mod 测试工具链",
    },
    {
        "source_id": "doc_mod_test_expect_matcher_api",
        "relation": "integrates_with",
        "target_id": "mod_test_kit_no_session_network",
        "channel_or_note": "expect 断言匹配器挂接 Mod 测试套件",
    },
    {
        "source_id": "doc_usage_component_share_attribution",
        "relation": "integrates_with",
        "target_id": "doc_costs_usage_command_organization_management",
        "channel_or_note": "组件用量份额分解挂接 /usage 成本与用量命令记录",
    },
    {
        "source_id": "doc_usage_component_share_attribution",
        "relation": "integrates_with",
        "target_id": "plugin_cost_usage_measurement",
        "channel_or_note": "插件用量份额与插件成本、用量测量记录相互挂接",
    },
    {
        "source_id": "doc_plugin_dependency_version_resolution",
        "relation": "integrates_with",
        "target_id": "plugin_dependency_semver_range",
        "channel_or_note": "版本解析与约束组合挂接既有插件依赖 semver 范围记录",
    },
    {
        "source_id": "doc_plugin_dependency_version_resolution",
        "relation": "integrates_with",
        "target_id": "doc_plugin_dependency_install_disable_uninstall",
        "channel_or_note": "解析行为挂接依赖安装、启用、禁用与卸载生命周期记录",
    },
    {
        "source_id": "doc_plugin_dependency_version_resolution",
        "relation": "constrained_by",
        "target_id": "doc_plugin_dependency_cross_marketplace_allowlist_boundary",
        "channel_or_note": "跨市场依赖解析受既有 allowlist 边界约束",
    },
]

for inst in new_instances:
    if inst["id"] in existing_ids:
        raise SystemExit(f"duplicate instance id: {inst['id']}")
    if inst["label"] in existing_labels:
        raise SystemExit(f"duplicate instance label: {inst['label']}")
    instances.append(inst)

anchor_label = {i["id"]: i["label"] for i in instances}
for rel in new_relations:
    triple = (rel["source_id"], rel["relation"], rel["target_id"])
    if triple in existing_triples:
        continue
    if rel["target_id"] not in existing_ids:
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
