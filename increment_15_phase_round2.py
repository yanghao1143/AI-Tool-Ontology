#!/usr/bin/env python3
"""15-minute phase round 2: add verified cached official changelog concepts."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
by_id = {item["id"]: item for item in instances}
existing_ids = set(by_id)
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_items = [
    {
        "id": "fix_read_partial_view_token_notice",
        "class": "Tool",
        "label": "Read 大文件 PARTIAL view 截断提示",
        "license_status": "official-public-docs-derived",
        "summary": "整文件读取超过 token 限制时，Read 返回截断首页并标注 PARTIAL view，而不是直接硬错误；截断边界不等于完整文件内容。",
        "sources": [CHANGELOG],
        "attributes": {"area": "tool-read", "boundary": "partial-view-notice"},
    },
    {
        "id": "fix_artifact_publish_connector_unknown_tools",
        "class": "Tool",
        "label": "Artifact 发布拒绝未声明连接器工具名",
        "license_status": "official-public-docs-derived",
        "summary": "Artifact 发布时只接受连接器实际声明的工具；全部缺失则拒绝发布，部分缺失给出警告，避免把不存在的工具名写入发布链路。",
        "sources": [CHANGELOG],
        "attributes": {"area": "artifact-publish", "validation": "declared-connector-tools"},
    },
    {
        "id": "fix_runner_resume_preserves_task_list",
        "class": "CIIntegration",
        "label": "自托管 Runner 恢复会话保留任务清单",
        "license_status": "official-public-docs-derived",
        "summary": "自托管 Runner 在新的 Claude 配置目录恢复会话时，不再丢失任务清单；任务清单属于会话恢复状态的一部分。",
        "sources": [CHANGELOG],
        "attributes": {"area": "self-hosted-runner", "restored_state": "task-list"},
    },
    {
        "id": "fix_teammate_permission_duplicate_mailbox_lock",
        "class": "PermissionBoundary",
        "label": "队友权限提示邮箱短暂锁定导致重复答复",
        "license_status": "official-public-docs-derived",
        "summary": "Lead 邮箱写入短暂锁定时，队友权限请求可能被重复答复；该修复区分邮箱锁竞态与真实审批状态，不把重复写视为新增授权。",
        "sources": [CHANGELOG],
        "attributes": {"area": "agent-team-mailbox", "boundary": "duplicate-permission-reply"},
    },
    {
        "id": "fix_policy_helper_timer_values_clamped",
        "class": "Capability",
        "label": "策略助手超时与刷新间隔定时器上限钳制",
        "license_status": "official-public-docs-derived",
        "summary": "policyHelper 的 timeoutMs 与 refreshIntervalMs 超过定时器最大值时被钳制到合法范围，避免定时器失败或每毫秒重复运行。",
        "sources": [CHANGELOG],
        "attributes": {"area": "managed-policy-helper", "timer_fields": ["timeoutMs", "refreshIntervalMs"]},
    },
    {
        "id": "entry_runner_registration_lifecycle_metrics",
        "class": "CIIntegration",
        "label": "Runner 工单到注册与首会话生命周期指标",
        "license_status": "official-public-docs-derived",
        "summary": "自托管 Runner /metrics 记录工单发出到注册接受的时长，以及工单发出到首个会话交付的时长；指标仅描述运行阶段，不代表模型能力排名。",
        "sources": [CHANGELOG],
        "attributes": {"area": "self-hosted-runner-metrics", "metrics": [
            "claude_code_self_hosted_runner_order_to_registered_seconds",
            "claude_code_self_hosted_runner_order_to_first_session_seconds",
        ]},
    },
    {
        "id": "fix_managed_skills_plugin_lock_add_dir_agents",
        "class": "PermissionBoundary",
        "label": "托管技能插件锁定下附加目录子代理加载边界",
        "license_status": "official-public-docs-derived",
        "summary": "托管策略仅把 Skills 锁定到插件时，/add-dir 子目录不应拒绝加载子代理；只有代理本身被锁定时才应拒绝，避免承诺错误的可用范围。",
        "sources": [CHANGELOG],
        "attributes": {"area": "managed-policy", "locked_component": "skills-plugins"},
    },
    {
        "id": "fix_keybinding_chord_unbind_timeout_notice",
        "class": "Capability",
        "label": "键位和弦解绑等待与超时提示",
        "license_status": "official-public-docs-derived",
        "summary": "解绑 keybindings.json 中的两键和弦时，第二键延迟超过一秒仍会等待三秒并在超时给出提示，避免两个键事件被静默取消。",
        "sources": [CHANGELOG],
        "attributes": {"area": "keybinding", "boundary": "chord-unbind-timeout"},
    },
    {
        "id": "feat_vscode_workflows_agent_map_command",
        "class": "Capability",
        "label": "/workflows 打开运行中工作流代理地图",
        "license_status": "official-public-docs-derived",
        "summary": "VS Code 命令 /workflows 打开代理地图，展示正在运行的工作流；它是界面导航入口，不新增工作流执行协议。",
        "sources": [CHANGELOG],
        "attributes": {"area": "vscode-workflow-ui", "command": "/workflows"},
    },
    {
        "id": "feat_vscode_escape_stops_claude_setting",
        "class": "Capability",
        "label": "claudeCode.escapeStopsClaude Escape 停止开关",
        "license_status": "official-public-docs-derived",
        "summary": "claudeCode.escapeStopsClaude 关闭后，Escape 不再停止 Claude；该设置只控制编辑器快捷键行为，不改变权限规则或工具审批。",
        "sources": [CHANGELOG],
        "attributes": {"area": "vscode-keybinding", "setting": "claudeCode.escapeStopsClaude"},
    },
    {
        "id": "feat_vscode_pin_prompt_setting",
        "class": "Capability",
        "label": "claudeCode.pinPrompt 消息输入框固定开关",
        "license_status": "official-public-docs-derived",
        "summary": "claudeCode.pinPrompt 控制消息输入框是否随内容滚走而保持固定；该开关只影响界面滚动布局，不改变会话持久化或上下文容量。",
        "sources": [CHANGELOG],
        "attributes": {"area": "vscode-ui", "setting": "claudeCode.pinPrompt"},
    },
    {
        "id": "feat_vscode_context_usage_threshold_setting",
        "class": "Capability",
        "label": "claudeCode.contextUsageThreshold 上下文指标阈值",
        "license_status": "official-public-docs-derived",
        "summary": "claudeCode.contextUsageThreshold 控制上下文用量指示何时显示；阈值属于界面提示配置，不执行压缩、模型切换或权限决策。",
        "sources": [CHANGELOG],
        "attributes": {"area": "vscode-context-ui", "setting": "claudeCode.contextUsageThreshold"},
    },
]

links = [
    ("fix_read_partial_view_token_notice", "integrates_with", "tool_read", "截断提示作用于 Read 文件读取工具的超限首页返回。"),
    ("fix_artifact_publish_connector_unknown_tools", "integrates_with", "tool_artifact", "连接器工具名校验属于 Artifact 发布流程的前置检查。"),
    ("fix_runner_resume_preserves_task_list", "integrates_with", "tool_task_list", "恢复会话时任务清单与 TaskList 工具状态保持关联。"),
    ("fix_runner_resume_preserves_task_list", "integrates_with", "claude_code_action", "Runner 恢复状态属于流水线集成运行上下文。"),
    ("fix_teammate_permission_duplicate_mailbox_lock", "integrates_with", "team_mailbox", "重复答复竞态通过队友邮箱写入链路暴露。"),
    ("fix_teammate_permission_duplicate_mailbox_lock", "constrained_by", "team_mailbox_delivery_write_success", "邮箱写入成功语义不能被重复权限答复替代。"),
    ("fix_policy_helper_timer_values_clamped", "integrates_with", "settings_managed", "策略助手定时器字段跟随托管设置策略配置。"),
    ("entry_runner_registration_lifecycle_metrics", "integrates_with", "claude_code_action", "生命周期指标采集于流水线 Runner 运行阶段。"),
    ("fix_managed_skills_plugin_lock_add_dir_agents", "constrained_by", "settings_managed", "子代理加载范围受托管 Skills/插件锁定策略约束。"),
    ("fix_managed_skills_plugin_lock_add_dir_agents", "integrates_with", "settings_project_shared", "附加目录与项目共享设置共同决定可加载范围。"),
    ("fix_keybinding_chord_unbind_timeout_notice", "exposes", "surface_terminal_cli", "和弦解绑超时提示出现在终端/编辑器键位交互层。"),
    ("feat_vscode_workflows_agent_map_command", "integrates_with", "tool_workflow", "/workflows 入口导航到运行中工作流的代理地图。"),
    ("feat_vscode_escape_stops_claude_setting", "integrates_with", "surface_terminal_cli", "Escape 快捷键行为作用于编辑器交互表面。"),
    ("feat_vscode_pin_prompt_setting", "integrates_with", "surface_terminal_cli", "输入框固定开关作用于终端/编辑器界面布局。"),
    ("feat_vscode_context_usage_threshold_setting", "integrates_with", "ctx_session_transcript", "上下文用量阈值依据会话上下文状态触发界面提示。"),
]

relation_labels = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}
relation_labels.update({"instance_of": "归类为"})

added_instances = 0
added_relations = 0
for item in new_items:
    if item["id"] in existing_ids:
        continue
    instances.append(item)
    existing_ids.add(item["id"])
    by_id[item["id"]] = item
    added_instances += 1
    class_triple = ("class:" + item["class"], "instance_of", item["id"])
    if class_triple not in triples:
        relations.append({
            "source_id": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": relation_labels["instance_of"],
            "target_id": item["id"],
            "target_label": item["label"],
            "source_label": item["class"],
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        triples.add(class_triple)
        added_relations += 1

for source_id, relation, target_id, note in links:
    if source_id not in by_id or target_id not in by_id:
        continue
    triple = (source_id, relation, target_id)
    if triple in triples:
        continue
    source = by_id[source_id]
    target = by_id[target_id]
    relations.append({
        "source_id": source_id,
        "relation": relation,
        "relation_label": relation_labels.get(relation, relation),
        "target_id": target_id,
        "target_label": target["label"],
        "source_label": source["label"],
        "channel_or_note": note,
    })
    triples.add(triple)
    added_relations += 1

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances", added_instances, "added relations", added_relations,
      "total", len(instances), len(relations), len(data["boundaries"]))
