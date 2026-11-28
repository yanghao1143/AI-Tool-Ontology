#!/usr/bin/env python3
"""20-minute phase: add verified official subagent, workflow, checkpoint and Action concepts."""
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

docs = "https://code.claude.com/docs/en/sub-agents"
workflow_docs = "https://code.claude.com/docs/en/workflows"
action_docs = "https://code.claude.com/docs/en/github-actions"

new = [
    {
        "id": "doc_subagent_code_reviewer_example",
        "class": "Capability",
        "label": "示例子代理：code-reviewer 代码评审代理",
        "license_status": "official-public-docs-derived",
        "summary": "官方 sub-agents 文档示例定义的 code-reviewer：聚焦代码质量、安全与最佳实践，通常限定 Read、Grep、Glob、Bash 等评审所需工具。",
        "sources": [docs],
        "attributes": {"example_type": "built-in-subagent-pattern", "tools": ["Read", "Grep", "Glob", "Bash"]},
    },
    {
        "id": "doc_subagent_debugger_example",
        "class": "Capability",
        "label": "示例子代理：debugger 调试排错代理",
        "license_status": "official-public-docs-derived",
        "summary": "官方示例中的 debugger：分析错误、测试失败与异常行为，定位根因；与 code-reviewer 不同，排错代理可包含 Edit 以便修改代码。",
        "sources": [docs],
        "attributes": {"example_type": "built-in-subagent-pattern", "tools": ["Read", "Edit", "Bash", "Grep", "Glob"]},
    },
    {
        "id": "doc_subagent_data_scientist_example",
        "class": "Capability",
        "label": "示例子代理：data scientist 数据分析代理",
        "license_status": "official-public-docs-derived",
        "summary": "官方示例中的领域专用 data scientist 子代理，面向 SQL 与 BigQuery 等数据分析工作；工具边界按文档示例限定。",
        "sources": [docs],
        "attributes": {"example_type": "built-in-subagent-pattern", "domain": "data analysis"},
    },
    {
        "id": "doc_subagent_db_query_validator_example",
        "class": "Capability",
        "label": "示例子代理：database query validator 只读 SQL 校验代理",
        "license_status": "official-public-docs-derived",
        "summary": "官方示例允许 Bash 访问、但校验命令只放行只读 SQL 查询的数据库查询校验子代理；写操作与非查询命令不纳入该代理边界。",
        "sources": [docs],
        "attributes": {"example_type": "built-in-subagent-pattern", "boundary": "read-only SQL validation"},
    },
    {
        "id": "doc_workflow_audit_many_files",
        "class": "Capability",
        "label": "动态工作流：逐文件审计同类问题并交叉验证",
        "license_status": "official-public-docs-derived",
        "summary": "官方 workflows 示例：每个文件派发一个代理，收集发现并在上报前对抗性核验；用于审查路由处理器缺鉴权等同类问题。",
        "sources": [workflow_docs],
        "attributes": {"workflow_pattern": "fan-out-per-file-audit"},
    },
    {
        "id": "doc_workflow_fix_until_check_passes",
        "class": "Capability",
        "label": "动态工作流：循环修复直到检查通过或无进展",
        "license_status": "official-public-docs-derived",
        "summary": "官方 workflows 示例：运行检查器、修复失败项并重复，直到类型检查等检查通过，或连续两轮没有进展。",
        "sources": [workflow_docs],
        "attributes": {"workflow_pattern": "fix-until-pass-or-stall"},
    },
    {
        "id": "doc_workflow_parallel_file_migration",
        "class": "Capability",
        "label": "动态工作流：隔离副本并行迁移多文件",
        "license_status": "official-public-docs-derived",
        "summary": "官方 workflows 示例：发现待迁移文件，在隔离副本中逐个转换以避免编辑冲突，并验证每个结果；如 JS 组件迁移到 TypeScript。",
        "sources": [workflow_docs],
        "attributes": {"workflow_pattern": "parallel-isolated-migration"},
    },
    {
        "id": "doc_workflow_review_changed_files_one_summary",
        "class": "Capability",
        "label": "动态工作流：逐文件评审并汇总去重排名",
        "license_status": "official-public-docs-derived",
        "summary": "官方 workflows 示例：每个文件一名评审代理，再把全部发现交给一名代理排序、去重并写成统一总结。",
        "sources": [workflow_docs],
        "attributes": {"workflow_pattern": "per-file-review-single-summary"},
    },
    {
        "id": "doc_workflow_research_topic_parallel_sources",
        "class": "Capability",
        "label": "动态工作流：跨公开来源并行调研同一主题",
        "license_status": "official-public-docs-derived",
        "summary": "官方 workflows 示例：并行读取公开文档与最近 changelog，再比较不同来源对同一议题（如限流策略）的处理方式。",
        "sources": [workflow_docs],
        "attributes": {"workflow_pattern": "parallel-source-research"},
    },
    {
        "id": "doc_workflow_find_issues_until_list_stops",
        "class": "Capability",
        "label": "动态工作流：轮次搜索直到问题清单不再增长",
        "license_status": "official-public-docs-derived",
        "summary": "官方 workflows 示例：分多轮继续搜索，当新一轮没有出现新问题时停止；避免在清单仍增长时过早结束。",
        "sources": [workflow_docs],
        "attributes": {"workflow_pattern": "rounds-until-no-new-findings"},
    },
    {
        "id": "doc_workflow_size_guideline",
        "class": "Capability",
        "label": "工作流代理规模指引（size guideline）",
        "license_status": "official-public-docs-derived",
        "summary": "size guideline 告诉 Claude 在编写动态工作流时目标使用多少代理；自定义规模会替代默认 25 代理阈值。",
        "sources": [workflow_docs],
        "attributes": {"default_threshold_agents": 25},
    },
    {
        "id": "doc_workflow_disable_scope",
        "class": "Capability",
        "label": "动态工作流关闭范围：个人 / 托管组织设置",
        "license_status": "official-public-docs-derived",
        "summary": "工作流可在 /config 个人关闭；组织级关闭通过托管设置 disableWorkflows: true 或管理后台开关；CLI、Desktop、IDE、claude -p 与 Agent SDK 均属可用表面。",
        "sources": [workflow_docs],
        "attributes": {"managed_setting": "disableWorkflows"},
    },
    {
        "id": "doc_action_mode_detection_boundary",
        "class": "CIIntegration",
        "label": "GitHub Action 自动识别交互模式与自动化模式",
        "license_status": "official-public-docs-derived",
        "summary": "Action 根据 workflow 配置判断模式：无 prompt 输入时等待 @claude 触发短语；提供 prompt 输入时直接运行，不等待提及，并受触发者检查约束。",
        "sources": [action_docs],
        "attributes": {"mode_detection": "automatic"},
    },
    {
        "id": "doc_action_beta_to_v1_upgrade",
        "class": "CIIntegration",
        "label": "GitHub Action beta 到 v1 升级：移除 mode 输入",
        "license_status": "official-public-docs-derived",
        "summary": "旧 workflow 引用 anthropics/claude-code-action@beta 时应更新到 v1；uses 行将 @beta 改为 @v1，并移除由 Action 自动检测的 mode 输入。",
        "sources": [action_docs],
        "attributes": {"upgrade": "beta-to-v1"},
    },
]

links = [
    ("doc_subagent_code_reviewer_example", "delegates_to", "sa_general", "评审示例代理挂在通用子代理定义模式下"),
    ("doc_subagent_debugger_example", "delegates_to", "sa_general", "调试示例代理挂在通用子代理定义模式下"),
    ("doc_subagent_data_scientist_example", "delegates_to", "sa_general", "数据分析示例代理挂在通用子代理定义模式下"),
    ("doc_subagent_db_query_validator_example", "delegates_to", "sa_general", "只读 SQL 校验示例代理挂在通用子代理定义模式下"),
    ("doc_subagent_db_query_validator_example", "constrained_by", "perm_workspace_trust", "只读命令校验边界不替代工作区信任与文件访问权限"),
    ("doc_workflow_audit_many_files", "depends_on", "tool_workflow", "逐文件审计模式由动态 Workflow 工具编排"),
    ("doc_workflow_fix_until_check_passes", "depends_on", "tool_workflow", "循环修复模式由动态 Workflow 工具编排"),
    ("doc_workflow_parallel_file_migration", "depends_on", "tool_workflow", "隔离并行迁移模式由动态 Workflow 工具编排"),
    ("doc_workflow_review_changed_files_one_summary", "depends_on", "tool_workflow", "汇总评审模式由动态 Workflow 工具编排"),
    ("doc_workflow_research_topic_parallel_sources", "depends_on", "tool_workflow", "并行来源调研模式由动态 Workflow 工具编排"),
    ("doc_workflow_find_issues_until_list_stops", "depends_on", "tool_workflow", "轮次搜索停止规则由动态 Workflow 工具编排"),
    ("doc_workflow_size_guideline", "integrates_with", "tool_workflow", "规模指引作用于工作流生成阶段的代理数量选择"),
    ("doc_workflow_disable_scope", "constrained_by", "settings_cloud_session_scope", "组织级关闭边界与托管设置作用域一致"),
    ("doc_action_mode_detection_boundary", "integrates_with", "ci_mode_interactive", "模式识别补充既有交互模式与自动化模式划分"),
    ("doc_action_mode_detection_boundary", "constrained_by", "ci_trigger_write_access", "无论哪种模式，触发者写权限检查都先于代理运行"),
    ("doc_action_beta_to_v1_upgrade", "integrates_with", "claude_code_action", "升级规则作用于 GitHub Action 仓库引用"),
    ("doc_action_beta_to_v1_upgrade", "integrates_with", "ci_action_params", "旧 mode 输入被自动模式检测替代，参数迁移需同步核对"),
]

relation_labels = {
    "instance_of": "instance of",
    "delegates_to": "委派",
    "connects_via": "经由协议连通",
    "exposes": "暴露能力",
    "integrates_with": "集成关联",
    "constrained_by": "受边界约束",
    "depends_on": "依赖",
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
print(
    "added instances", added_inst, "added relations", added_rel,
    "total", len(inst), len(rel), len(d["boundaries"])
)
