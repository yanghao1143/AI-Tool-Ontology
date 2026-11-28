#!/usr/bin/env python3
"""Incremental ontology merge for unreviewed 2.1.288 changelog concepts."""
import json
from pathlib import Path

p = Path("claude_code_ontology.json")
d = json.loads(p.read_text(encoding="utf-8"))
inst = d["instances"]
rel = d["relations"]
ids = {i["id"] for i in inst}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}
src = "https://code.claude.com/docs/en/changelog"
class_labels = {c["id"]: c["label"] for c in d["ontology"]["classes"]}
rel_labels = {r["id"]: r["label"] for r in d["ontology"]["relation_types"]}

new = [
    {
        "id": "fix_fresh_env_model_limit_window",
        "class": "Session",
        "label": "新环境或模型切换后首轮输出限额与压缩窗口沿用修复",
        "license_status": "changelog-derived",
        "summary": "2.1.288 修复：全新环境或模型切换后的首个请求使用内置输出限额与自动压缩窗口；该请求最多等待 1.5 秒。边界：不改变模型服务授权，只修正首轮会话窗口沿用。",
        "sources": [src],
        "attributes": {"version": "2.1.288", "area": "session-window"},
    },
    {
        "id": "feat_auto_mode_long_history_compact",
        "class": "PermissionMode",
        "label": "超长会话自动模式分类器容量不足时压缩兜底",
        "license_status": "changelog-derived",
        "summary": "2.1.288 改进：会话长到客户端安全分类器无法逐条审查时，先压缩上下文，而不是对每次工具调用提示或失败。边界：属于 auto mode 兜底策略，不授予工具权限。",
        "sources": [src],
        "attributes": {"version": "2.1.288", "area": "auto-mode-compaction"},
    },
    {
        "id": "feat_classifier_model_pin_ignore",
        "class": "ModelService",
        "label": "自动模式分类器忽略 5.5 模型钉选并回退 Sonnet 5",
        "license_status": "changelog-derived",
        "summary": "2.1.288 变更：客户端自动模式分类器忽略 ANTHROPIC_DEFAULT_SONNET_MODEL 中名为 Claude Sonnet 5.5 或 Opus 5.5 的钉选，改用 Claude Sonnet 5。边界：仅影响分类器辅助模型选择，不改变主会话模型授权。",
        "sources": [src],
        "attributes": {"version": "2.1.288", "env": "ANTHROPIC_DEFAULT_SONNET_MODEL"},
    },
    {
        "id": "feat_vscode_connector_check_connection",
        "class": "Surface",
        "label": "VS Code claude.ai 连接器授权后检查连接入口",
        "license_status": "changelog-derived",
        "summary": "2.1.288 VS Code 修复：授权后连接器仍显示 Needs authentication 时，MCP 服务器对话框提供 Check connection。边界：仅修复 IDE 连接器状态诊断，不扩展 MCP 权限。",
        "sources": [src],
        "attributes": {"version": "2.1.288", "surface": "VS Code"},
    },
    {
        "id": "feat_cloud_runner_stop_queued_cancel",
        "class": "CIIntegration",
        "label": "自托管 Runner 启动期间停止取消排队消息",
        "license_status": "changelog-derived",
        "summary": "2.1.288 云会话修复：Runner 仍在启动时按 Stop，排队消息应被取消；修复前 Runner 启动后仍可能执行该消息。边界：只修正停止信号与队列生命周期，不改变 Runner 权限。",
        "sources": [src],
        "attributes": {"version": "2.1.288", "area": "runner-lifecycle"},
    },
    {
        "id": "feat_slack_related_thread_follow",
        "class": "Channel",
        "label": "Slack 跨频道相关线程跟随",
        "license_status": "changelog-derived",
        "summary": "2.1.288 Claude Tag 改进：Claude 也跟随另一个频道中它仅读取过的相关 Slack 线程，使依赖该线程的会话收到后续更新。",
        "sources": [src],
        "attributes": {"version": "2.1.288", "channel": "Slack"},
    },
    {
        "id": "feat_plugin_test_stale_mod_setting",
        "class": "Plugin",
        "label": "plugin test 远程 Mod 开关陈旧保存设置误报修复",
        "license_status": "changelog-derived",
        "summary": "2.1.288 修复：claude plugin test 只读到过期保存设置时，不再把 Mod 报告为远程关闭。边界：测试命令读取状态修正，不改变 Mod 安装或授权。",
        "sources": [src],
        "attributes": {"version": "2.1.288", "command": "claude plugin test"},
    },
]

links = [
    ("fix_fresh_env_model_limit_window", "integrates_with", "session_compact", "首轮自动压缩窗口纳入会话压缩状态处理"),
    ("fix_fresh_env_model_limit_window", "depends_on", "model_service_claude", "模型切换后输出限额与窗口随模型通道沿用"),
    ("feat_auto_mode_long_history_compact", "integrates_with", "perm_auto", "超长历史兜底作用于自动模式审批路径"),
    ("feat_auto_mode_long_history_compact", "integrates_with", "session_compact", "分类器容量不足时先压缩上下文"),
    ("feat_classifier_model_pin_ignore", "integrates_with", "perm_auto", "分类器辅助模型选择服务于自动模式"),
    ("feat_classifier_model_pin_ignore", "depends_on", "model_service_claude", "分类器回退模型仍受模型服务与授权边界约束"),
    ("feat_vscode_connector_check_connection", "integrates_with", "surface_vscode", "检查连接入口位于 VS Code 扩展界面"),
    ("feat_cloud_runner_stop_queued_cancel", "integrates_with", "claude_code_action", "停止信号与排队消息生命周期关联 CI 自动化执行"),
    ("feat_slack_related_thread_follow", "integrates_with", "chan_claude_slack", "跨线程跟随属于 Claude in Slack 频道行为"),
    ("feat_plugin_test_stale_mod_setting", "integrates_with", "plugin_bundle", "Mod 状态由插件打包单元承载并被测试命令读取"),
]

anchor_ids = {i["id"] for i in inst}
missing = [tid for _, _, tid, _ in links if tid not in anchor_ids]
if missing:
    raise SystemExit(f"Missing relation anchors: {missing}")

added_inst = 0
added_rel = 0
by_id = {i["id"]: i for i in inst}
for item in new:
    if item["id"] in ids:
        continue
    inst.append(item)
    ids.add(item["id"])
    by_id[item["id"]] = item
    added_inst += 1
    triple = ("class:" + item["class"], "instance_of", item["id"])
    if triple not in triples:
        rel.append({
            "source_id": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": item["id"],
            "target_label": item["label"],
            "source_label": class_labels.get(item["class"], item["class"]),
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si = by_id[sid]
    ti = next(i for i in inst if i["id"] == tid)
    rel.append({
        "source_id": sid,
        "relation": prop,
        "relation_label": rel_labels[prop],
        "target_id": tid,
        "target_label": ti["label"],
        "source_label": si["label"],
        "channel_or_note": note,
    })
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added instances", added_inst, "added relations", added_rel, "total", len(inst), len(rel), len(d["boundaries"]))
