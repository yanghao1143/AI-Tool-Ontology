#!/usr/bin/env python3
"""45-minute phase round 46: merge verified official documentation increments."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_SUBDOMAINS = {
    "subagents": "https://code.claude.com/docs/en/subagents",
    "routines": "https://code.claude.com/docs/en/routines",
    "plugin-evals": "https://code.claude.com/docs/en/plugin-evals",
}

instances = [
    {
        "id": "doc_sdk_programmatic_agent_definition_agents_param",
        "class": "AgentSDK",
        "label": "Agent SDK agents 参数与 AgentDefinition 程序化子代理定义",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开 SDK 文档记录的定义方式；不推断内部调度实现或未公开模型字段。",
        "summary": "官方 Subagents/SDK 文档：程序化路径在 query() 选项的 agents 参数中用 AgentDefinition 声明子代理描述、行为提示、可用工具与模型；文件系统定义为另一路径，同名程序化定义优先。",
        "sources": [DOC_SUBDOMAINS["subagents"]],
        "attributes": {
            "definition_path": "programmatic agents parameter",
            "concept": "AgentDefinition",
            "boundary": "只记录公开参数与定义边界，不收录内部派生调度或未发布模型代号。",
        },
    },
    {
        "id": "doc_sdk_subagent_context_isolation",
        "class": "AgentSDK",
        "label": "子代理上下文隔离：独立对话且仅最终消息返回父代理",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开子代理文档边界；继承上下文范围以官方继承表为准。",
        "summary": "官方文档：每个子代理运行在自己的对话中；中间工具调用与结果留在子代理内，只有最终消息返回父代理，避免探索文件等中间内容累积到主对话。",
        "sources": [DOC_SUBDOMAINS["subagents"]],
        "attributes": {
            "concept": "context isolation",
            "boundary": "fork 子代理是否继承对话以官方 fork 说明为准；本条目不推断压缩或上下文替换算法。",
        },
    },
    {
        "id": "doc_sdk_subagent_parallel_execution",
        "class": "AgentSDK",
        "label": "子代理并行执行：独立子任务并发运行",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开子代理并发能力说明；并发上限与调度细节不做推断。",
        "summary": "官方文档：多个子代理可并发运行，独立子任务的完成时间取决于最慢子代理，而不是顺序执行耗时之和；评审场景可同时运行风格检查、安全扫描与测试覆盖子代理。",
        "sources": [DOC_SUBDOMAINS["subagents"]],
        "attributes": {
            "concept": "parallelization",
            "boundary": "记录公开并行收益；不建模内部队列、并发上限或线程实现。",
        },
    },
    {
        "id": "doc_sdk_subagent_tool_restrictions",
        "class": "AgentSDK",
        "label": "子代理工具限制：只读评审子代理限定可用工具",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开工具集合限制；实际审批仍受父会话权限规则约束。",
        "summary": "官方文档：子代理可被限制为特定工具集合，降低非预期动作风险；文档评审类子代理可仅访问 Read、Grep 等工具，只分析而不修改文档文件。",
        "sources": [DOC_SUBDOMAINS["subagents"]],
        "attributes": {
            "concept": "tool restrictions",
            "boundary": "工具限制不等同于权限审批豁免；文件系统、网络与连接器访问边界仍按官方权限文档判断。",
        },
    },
    {
        "id": "doc_plugin_eval_init_interactive_generator",
        "class": "Capability",
        "label": "claude plugin eval init：交互式生成评测用例与评分器",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开插件评测命令；初始化与评测中的模型调用按账号用量或 API 账单计费。",
        "summary": "官方 plugin-evals 文档：claude plugin eval init 读取插件后交互式询问期望结果，提议应触发与不应触发插件的提示、设计评分器并试跑一次，再向 evals/ 写入用例目录；与既有隔离会话运行、评分器类型和基线得分条目分开挂载。",
        "sources": [DOC_SUBDOMAINS["plugin-evals"]],
        "attributes": {
            "command": "claude plugin eval init",
            "concept": "eval suite generator",
            "boundary": "不记录未公开文件格式以外的内部评测算法；评分器规则以官方文档为准。",
        },
    },
    {
        "id": "doc_routine_schedule_trigger",
        "class": "CIIntegration",
        "label": "定时任务 Schedule trigger：周期、单次未来时间或自定义 cron",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开云端定时任务触发类型；组织开关关闭后成员不能创建新任务。",
        "summary": "官方 scheduled tasks 文档：Schedule 触发器按每小时、夜间、每周等周期运行，也可在指定未来时间单次运行；与按需 API 触发和仓库事件 GitHub 触发分开建模。",
        "sources": [DOC_SUBDOMAINS["routines"]],
        "attributes": {
            "trigger_type": "schedule",
            "concept": "cloud scheduled task trigger",
            "boundary": "时区、迟到启动与自定义 cron 细节以官方定时任务子页面为准；本条目只记录触发类别。",
        },
    },
    {
        "id": "doc_routine_prompt_repo_connector_saved_configuration",
        "class": "Capability",
        "label": "云端定时任务保存配置：提示、仓库与连接器",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "保存的提示在触发时作为任务赋值；运行中抓取的内容仍按普通会话安全处理。",
        "summary": "官方文档：云端定时任务是一次打包保存的 Claude Code 配置，包含提示、一个或多个仓库与一组连接器；触发后作为完整云端会话自动运行，可使用仓库中提交的技能和已包含的连接器。",
        "sources": [DOC_SUBDOMAINS["routines"]],
        "attributes": {
            "concept": "saved scheduled task configuration",
            "boundary": "保存提示不是运行期到达的不可信用户输入；它不能替代运行期间动作所需的审批或同意。",
        },
    },
    {
        "id": "doc_routine_personal_account_not_shared_boundary",
        "class": "SecurityBoundary",
        "label": "定时任务归属个人 claude.ai 账号，不与队友共享",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "账号归属与用量边界；连接身份提交的代码、PR 或外部服务消息显示为该账号本人。",
        "summary": "官方文档：定时任务属于个人 claude.ai 账号，不与队友共享；运行计入账号用量与限额。通过已连接 GitHub 身份或连接器执行的动作归属该账号，提交和 PR 携带该 GitHub 用户，Slack、Linear 等连接器消息使用其关联账户。",
        "sources": [DOC_SUBDOMAINS["routines"]],
        "attributes": {
            "concept": "personal scheduled task account boundary",
            "boundary": "只记录账号、用量与连接身份归属；不保存令牌、密钥或连接器凭据值。",
        },
    },
]

relations = [
    {
        "source_id": "sdk_cap_subagents",
        "source_label": "SDK 子代理派生能力",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_programmatic_agent_definition_agents_param",
        "target_label": "Agent SDK agents 参数与 AgentDefinition 程序化子代理定义",
        "channel_or_note": "SDK 子代理能力挂载程序化 AgentDefinition 定义路径。",
    },
    {
        "source_id": "sdk_cap_subagents",
        "source_label": "SDK 子代理派生能力",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_subagent_context_isolation",
        "target_label": "子代理上下文隔离：独立对话且仅最终消息返回父代理",
        "channel_or_note": "子代理能力挂载上下文隔离公开边界。",
    },
    {
        "source_id": "sdk_cap_subagents",
        "source_label": "SDK 子代理派生能力",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_subagent_parallel_execution",
        "target_label": "子代理并行执行：独立子任务并发运行",
        "channel_or_note": "子代理能力挂载并发执行公开说明。",
    },
    {
        "source_id": "sdk_cap_subagents",
        "source_label": "SDK 子代理派生能力",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_subagent_tool_restrictions",
        "target_label": "子代理工具限制：只读评审子代理限定可用工具",
        "channel_or_note": "子代理能力挂载工具集合限制公开边界。",
    },
    {
        "source_id": "doc_plugin_eval_suite_isolated_noneductive_session",
        "source_label": "Plugin eval 隔离非交互会话、用例提示与评分器",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_plugin_eval_init_interactive_generator",
        "target_label": "claude plugin eval init：交互式生成评测用例与评分器",
        "channel_or_note": "评测套件运行锚点挂载 init 交互式生成器；运行、评分与生成步骤分开。",
    },
    {
        "source_id": "sched_cloud",
        "source_label": "云端定时任务 Cloud Scheduled Tasks",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_routine_schedule_trigger",
        "target_label": "定时任务 Schedule trigger：周期、单次未来时间或自定义 cron",
        "channel_or_note": "云端定时任务挂载 Schedule 触发类别，区别于 API 与 GitHub 触发。",
    },
    {
        "source_id": "sched_cloud",
        "source_label": "云端定时任务 Cloud Scheduled Tasks",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_routine_prompt_repo_connector_saved_configuration",
        "target_label": "云端定时任务保存配置：提示、仓库与连接器",
        "channel_or_note": "云端定时任务挂载保存配置组成部分。",
    },
    {
        "source_id": "doc_routine_api_trigger",
        "source_label": "定时任务 API trigger：外部程序调用触发运行",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_routine_personal_account_not_shared_boundary",
        "target_label": "定时任务归属个人 claude.ai 账号，不与队友共享",
        "channel_or_note": "API 触发任务同样受个人账号归属、用量与连接身份边界约束。",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_instances = {item["id"]: item for item in ontology["instances"]}
    existing_relations = {
        (rel["source_id"], rel["relation"], rel["target_id"]): rel
        for rel in ontology["relations"]
    }

    added_instances = 0
    for item in instances:
        if item["id"] in existing_instances:
            continue
        ontology["instances"].append(item)
        existing_instances[item["id"]] = item
        added_instances += 1

    added_relations = 0
    for rel in relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in existing_relations:
            continue
        source = existing_instances.get(rel["source_id"])
        target = existing_instances.get(rel["target_id"])
        if source is None or target is None:
            raise SystemExit(f"Relation endpoint missing: {key}")
        rel = dict(rel)
        rel.setdefault("source_label", source["label"])
        rel.setdefault("target_label", target["label"])
        ontology["relations"].append(rel)
        existing_relations[key] = rel
        added_relations += 1

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
