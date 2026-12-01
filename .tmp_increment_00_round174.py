#!/usr/bin/env python3
"""Round174 00-phase increment: re-read disk JSON, dedup, append closed triples."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTO = BASE / "claude_code_ontology.json"
o = json.loads(ONTO.read_text(encoding="utf-8"))

existing_inst = {i["id"] for i in o["instances"]}
existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in o["relations"]}

CHANGELOG = "https://code.claude.com/docs/en/changelog"

new_instances = [
    {
        "id": "entry_2_1_332_settings_schema_lazy_construction",
        "class": "Capability",
        "label": "设置 schema 按需构造：仅构建当前设置文件用到的部分",
        "license_status": "official-public-changelog-entry",
        "summary": "官方 changelog 2.1.332：启动时间与内存改进——只构建当前各设置文件实际使用的 settings schema 部分，而非全量加载；属启动性能优化，不改变设置项语义。",
        "sources": [CHANGELOG],
        "attributes": {"release": "2.1.332", "area": "startup performance"},
    },
    {
        "id": "entry_2_1_332_plan_usage_shared_machine_read",
        "class": "Capability",
        "label": "本机编辑器窗口与非交互会话共享最近一分钟用量读取",
        "license_status": "official-public-changelog-entry",
        "summary": "官方 changelog 2.1.332：同一台机器上的编辑器窗口与非交互会话共享最近一分钟内完成的一次 plan-usage 读取，避免各自重复调用用量端点；不跨机器共享用量数据。",
        "sources": [CHANGELOG],
        "attributes": {"release": "2.1.332", "scope": "single machine, last minute"},
    },
    {
        "id": "entry_2_1_332_linux_sandbox_bash_start_read_denied_dir",
        "class": "SecurityBoundary",
        "label": "Linux 沙箱 Bash 启动失败边界：写拒绝目录内含读拒绝子目录",
        "license_status": "official-public-changelog-entry",
        "summary": "官方 changelog 2.1.332：Linux 上工作目录被禁止写入且其中包含被禁止读取的目录时，沙箱 Bash 命令无法启动；记录该文件系统启动条件边界，区别于命令执行期的路径拒绝。",
        "sources": [CHANGELOG],
        "attributes": {"release": "2.1.332", "platform": "Linux"},
    },
    {
        "id": "entry_2_1_332_installed_plugins_json_managed_policy_rewrite_churn",
        "class": "Plugin",
        "label": "托管插件策略下 installed_plugins.json 启动重写导致桌面会话重载",
        "license_status": "official-public-changelog-entry",
        "summary": "官方 changelog 2.1.332：插件策略来自远程托管设置时，installed_plugins.json 几乎每次启动都被重写，使 Claude Desktop 每次打开会话都重载插件；记录该持久化抖动问题与托管策略边界。",
        "sources": [CHANGELOG],
        "attributes": {"release": "2.1.332", "file": "installed_plugins.json"},
    },
    {
        "id": "entry_2_1_332_chrome_auto_mode_skip_per_site_classifier_check",
        "class": "PermissionBoundary",
        "label": "Chrome auto 模式跳过扩展逐站点分类器审批检查",
        "license_status": "official-public-changelog-entry",
        "summary": "官方 changelog 2.1.332：Claude in Chrome 的 auto 模式与 bypass 模式一致，跳过扩展对分类器已批准调用的逐站点检查；修复重定向后 browser_batch 报 Permission denied。站点权限与其他调用仍受 Chrome 权限规则约束。",
        "sources": [CHANGELOG],
        "attributes": {"release": "2.1.332", "surface": "Claude in Chrome"},
    },
]

# (source_id, relation, target_id, note)
new_relations = [
    ("entry_2_1_332_settings_schema_lazy_construction", "integrates_with", "claude_code_cli", "启动阶段设置 schema 按需构造"),
    ("entry_2_1_332_plan_usage_shared_machine_read", "integrates_with", "claude_code_cli", "本机用量读取缓存共享"),
    ("entry_2_1_332_linux_sandbox_bash_start_read_denied_dir", "constrained_by", "doc_sandbox_filesystem_isolation", "文件系统读写拒绝条件影响沙箱命令启动"),
    ("entry_2_1_332_installed_plugins_json_managed_policy_rewrite_churn", "integrates_with", "doc_plugin_component_supported_component_type_set", "插件清单持久化与托管策略"),
    ("entry_2_1_332_chrome_auto_mode_skip_per_site_classifier_check", "constrained_by", "doc_chrome_site_permissions", "auto 模式逐站点检查豁免仍受站点权限边界约束"),
]

added_inst, added_rel = 0, 0
for inst in new_instances:
    if inst["id"] in existing_inst:
        continue
    o["instances"].append(inst)
    existing_inst.add(inst["id"])
    # instance_of relation
    rel = (f"class:{inst['class']}", "instance_of", inst["id"])
    if rel not in existing_rel:
        o["relations"].append({
            "source_id": rel[0],
            "source_label": f"class:{inst['class']}",
            "relation": "instance_of",
            "relation_label": "instance_of",
            "target_id": inst["id"],
            "target_label": inst["label"],
            "channel_or_note": "",
        })
        existing_rel.add(rel)
        added_rel += 1
    added_inst += 1

for src, rel, tgt, note in new_relations:
    key = (src, rel, tgt)
    if key in existing_rel:
        continue
    s = next(i for i in o["instances"] if i["id"] == src)
    t = next(i for i in o["instances"] if i["id"] == tgt)
    o["relations"].append({
        "source_id": src,
        "source_label": s["label"],
        "relation": rel,
        "relation_label": rel.replace("_", " "),
        "target_id": tgt,
        "target_label": t["label"],
        "channel_or_note": note,
    })
    existing_rel.add(key)
    added_rel += 1

ONTO.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(o['instances'])} relations={len(o['relations'])} boundaries={len(o['boundaries'])}")
