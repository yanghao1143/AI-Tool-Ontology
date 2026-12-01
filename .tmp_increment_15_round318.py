#!/usr/bin/env python3
"""Phase15 round318: incremental ABox entries from official changelog 2.1.333.

Only discrete, officially closed concepts admitted; method/option refinements
stay on existing namespace nodes and are retained in candidates/raw.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTO = BASE / "claude_code_ontology.json"

# Re-read disk latest before writing (concurrent safety).
data = json.loads(ONTO.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]

existing_ids = {i["id"] for i in instances}
existing_labels = {i["label"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

tbox = json.loads((BASE / "tbox_definition.json").read_text(encoding="utf-8"))
class_label = {c["id"]: c["label"] for c in tbox["classes"]}
rel_label = {r["id"]: r["label"] for r in tbox["relation_types"]}

CHANGELOG = "https://code.claude.com/docs/en/changelog"
MODS_API = "https://code.claude.com/docs/en/plugins/mods/api"
WORKFLOWS = "https://code.claude.com/docs/en/workflows"
CLI_REF = "https://code.claude.com/docs/en/cli-reference"
HEADLESS = "https://code.claude.com/docs/en/headless"
ARTIFACTS = "https://code.claude.com/docs/en/artifacts"

new_instances = [
    {
        "id": "doc_mod_api_model_stream",
        "class": "Capability",
        "label": "Mods API `$.model.stream`：模型完成回复按写出片段逐段读取的流式入口",
        "license_status": "official-public-changelog-entry",
        "summary": "插件调用后模型完成回复在写出过程中逐片段（{text}）到达，流结束后 result 给出完整结果；请求在首次拉取时发出，离开流、return()、AbortSignal、timeoutMs 或模块卸载即取消；失败与被截断回复计入 complete 口径，已开始的回复不会重发。属插件侧模型调用出口，不暴露内部模型实现、未公开算法或模型代号。",
        "sources": [CHANGELOG, MODS_API],
        "attributes": {
            "kind": "mod_api_method",
            "namespace": "$.model",
            "method": "stream",
            "version": "2.1.333",
        },
    },
    {
        "id": "doc_mod_api_session_wait_until",
        "class": "Capability",
        "label": "Mods API `$.session.waitUntil`：退出前等待插件登记工作（上限约 30 秒）",
        "license_status": "official-public-changelog-entry",
        "summary": "插件登记 PromiseLike 工作后，claude -p 与 SDK 运行在退出前等待该工作完成，上限约 30 秒；可带 label 标注等待项。属会话退出期后台等待机制，不改变权限审批、工具授权或模型调用边界。",
        "sources": [CHANGELOG, MODS_API],
        "attributes": {
            "kind": "mod_api_method",
            "namespace": "$.session",
            "method": "waitUntil",
            "version": "2.1.333",
        },
    },
    {
        "id": "doc_mod_site_command_row",
        "class": "Capability",
        "label": "Mod 渲染位 CommandRow：绘制命令斜杠菜单标签的行组件",
        "license_status": "official-public-changelog-entry",
        "summary": "ui.render 钩子以 component: \"CommandRow\" 匹配，props 携带命令名 name 与来源 source；插件可自定义斜杠菜单命令行外观。仅界面渲染位，不承载命令注册、命名空间归属或权限判定。",
        "sources": [CHANGELOG, MODS_API],
        "attributes": {
            "kind": "mod_render_site",
            "component": "CommandRow",
            "version": "2.1.333",
        },
    },
    {
        "id": "doc_mod_site_placeholder",
        "class": "Capability",
        "label": "Mod 渲染位 Placeholder：空提示框暗色示例行（含 /plugin Example prompts 开关）",
        "license_status": "official-public-changelog-entry",
        "summary": "ui.render 钩子以 component: \"Placeholder\" 匹配，设置空提示框占位示例文本；/plugin 的 Example prompts 开关可关闭 “Try …” 示例。占位文本为只读渲染属性，不改变提示建议的生成逻辑或命令补全规则。",
        "sources": [CHANGELOG, MODS_API],
        "attributes": {
            "kind": "mod_render_site",
            "component": "Placeholder",
            "related_setting": "plugin Example prompts switch",
            "version": "2.1.333",
        },
    },
    {
        "id": "feat_workflow_stop_single_running_agent",
        "class": "Capability",
        "label": "Workflow 停止单个运行中代理：同一工作流其余代理继续运行",
        "license_status": "official-public-changelog-entry",
        "summary": "动态工作流运行中可停止某一个正在运行的代理，同一工作流内其他代理不受影响继续执行；属工作流代理粒度控制，不影响已完成代理的结果汇总或工作流输出合并。",
        "sources": [CHANGELOG, WORKFLOWS],
        "attributes": {
            "kind": "workflow_agent_control",
            "scope": "single running agent",
            "version": "2.1.333",
        },
    },
    {
        "id": "doc_runner_resumed_subagent_unpushed_changes_notice",
        "class": "SecurityBoundary",
        "label": "Runner 恢复子代理一次性提示：先前未推送的文件变更可能已丢失",
        "license_status": "official-public-changelog-entry",
        "summary": "子代理被新的 Claude Code 进程在任意 runner 上恢复时，给出一次性提示：此前未推送（unpushed）的文件变更可能已不存在；属恢复场景下的工作区状态告知边界，提示本身不自动提交、保留或丢弃变更。",
        "sources": [CHANGELOG, CLI_REF],
        "attributes": {
            "kind": "runner_resume_notice",
            "condition": "subagent resumed by new Claude Code process on any runner",
            "version": "2.1.333",
        },
    },
    {
        "id": "doc_stream_json_keep_alive_line",
        "class": "Session",
        "label": "stream-json `keep_alive` 行：空闲期保活事件流",
        "license_status": "official-public-changelog-entry",
        "summary": "stream-json 输出在等待期间追加 keep_alive 行，避免事件流被判定空闲断开；与宿主退出且无子代理运行时结束后台命令、监控与唤醒任务的退出策略相互独立，也不替代 CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS 的后台等待上限。",
        "sources": [CHANGELOG, HEADLESS],
        "attributes": {
            "kind": "stream_protocol_line",
            "line": "keep_alive",
            "format": "stream-json",
            "version": "2.1.333",
        },
    },
    {
        "id": "feat_artifact_upload_size_limit_32mib",
        "class": "Capability",
        "label": "Artifact 工具资产上传上限 32 MiB（原 20 MiB）",
        "license_status": "official-public-changelog-entry",
        "summary": "Artifact 工具可上传的资产文件大小上限提升至 32 MiB，此前为 20 MiB；超限文件仍被拒绝。仅体积上限边界，不改变支持的资产类型、访问权限或发布分享流程。",
        "sources": [CHANGELOG, ARTIFACTS],
        "attributes": {
            "kind": "artifact_upload_limit",
            "limit_mib": 32,
            "previous_limit_mib": 20,
            "version": "2.1.333",
        },
    },
]

anchor = {
    "doc_mod_api_model_stream": "doc_mod_api_model_complete_fork",
    "doc_mod_api_session_wait_until": "doc_mod_api_session_messages_usage",
    "doc_mod_site_command_row": "feat_mods",
    "doc_mod_site_placeholder": "feat_mods",
    "feat_workflow_stop_single_running_agent": "tool_workflow",
    "doc_runner_resumed_subagent_unpushed_changes_notice": "cli_cmd_self_hosted_runner",
    "doc_stream_json_keep_alive_line": "session_script_export",
    "feat_artifact_upload_size_limit_32mib": "tool_artifact",
}
anchor_note = {
    "doc_mod_api_model_stream": "模型 API 命名空间下的流式完成方法",
    "doc_mod_api_session_wait_until": "会话 API 命名空间下的退出等待方法",
    "doc_mod_site_command_row": "Mods 界面渲染组件之一",
    "doc_mod_site_placeholder": "Mods 界面渲染组件之一",
    "feat_workflow_stop_single_running_agent": "Workflow 工具内的代理粒度控制",
    "doc_runner_resumed_subagent_unpushed_changes_notice": "自托管 Runner 恢复场景下的工作区状态告知",
    "doc_stream_json_keep_alive_line": "脚本结构化会话事件流的保活协议行",
    "feat_artifact_upload_size_limit_32mib": "Artifact 工具资产上传的体积上限",
}

anchor_label = {i["id"]: i["label"] for i in instances}
added_inst, added_rel = [], []

for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"] in existing_labels:
        print("SKIP duplicate instance:", inst["id"])
        continue
    instances.append(inst)
    added_inst.append(inst["id"])

    tri = (inst["id"], "instance_of", inst["class"])
    if tri not in existing_triples:
        relations.append({
            "source_id": inst["id"],
            "source_label": inst["label"],
            "relation": "instance_of",
            "relation_label": rel_label["instance_of"],
            "target_id": inst["class"],
            "target_label": class_label[inst["class"]],
            "channel_or_note": "TBox 标准类归属",
        })
        existing_triples.add(tri)
        added_rel.append(tri)

    tgt = anchor[inst["id"]]
    tri2 = (inst["id"], "integrates_with", tgt)
    if tri2 not in existing_triples:
        relations.append({
            "source_id": inst["id"],
            "source_label": inst["label"],
            "relation": "integrates_with",
            "relation_label": rel_label["integrates_with"],
            "target_id": tgt,
            "target_label": anchor_label[tgt],
            "channel_or_note": anchor_note[inst["id"]],
        })
        existing_triples.add(tri2)
        added_rel.append(tri2)

# Re-read once more immediately before write (rule 5), merge non-conflicting additions.
fresh = json.loads(ONTO.read_text(encoding="utf-8"))
fresh_ids = {i["id"] for i in fresh["instances"]}
fresh_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in fresh["relations"]}
for inst in instances:
    if inst["id"] not in fresh_ids:
        fresh["instances"].append(inst)
for r in relations:
    if (r["source_id"], r["relation"], r["target_id"]) not in fresh_triples:
        fresh["relations"].append(r)

ONTO.write_text(json.dumps(fresh, ensure_ascii=False, indent=2), encoding="utf-8")
print("instances:", len(fresh["instances"]), "relations:", len(fresh["relations"]))
print("added instances:", added_inst)
print("added relations:", len(added_rel))
