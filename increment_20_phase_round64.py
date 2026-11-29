#!/usr/bin/env python3
"""Phase 20 round 64: add verified official-doc ABox entries after disk dedup."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

DOC_BASE = "https://code.claude.com/docs/en"
SOURCES = {
    "glossary": [f"{DOC_BASE}/glossary"],
    "mods_api": [f"{DOC_BASE}/plugins/mods/api"],
    "agents": [f"{DOC_BASE}/agents"],
    "commands": [f"{DOC_BASE}/commands"],
    "approvals_classifiers": [f"{DOC_BASE}/approvals-classifiers"],
}

instances = [
    {
        "id": "glossary_agentic_coding",
        "class": "Capability",
        "label": "Agentic coding: AI reads files, runs commands and makes changes autonomously",
        "license_status": "official-public-docs-derived",
        "summary": "术语表定义：agentic coding 是 AI 可读取文件、执行命令并自主修改代码的工作流，区别于只回复文本、需用户自行应用的聊天助手；Claude Code 因具备可行动工具而是 agentic。",
        "sources": SOURCES["glossary"],
    },
    {
        "id": "glossary_claude_directory",
        "class": "MemoryFile",
        "label": ".claude directory: project-scoped settings, hooks, skills, subagents, rules and auto memory",
        "license_status": "official-public-docs-derived",
        "summary": "术语表定义：项目根 `.claude/` 目录存放 Claude Code 读取的项目级配置——settings、hooks、skills、subagents、rules 与 auto memory；用户级默认配置位于 `~/.claude/`。",
        "sources": SOURCES["glossary"],
    },
    {
        "id": "doc_mod_session_send_action",
        "class": "Capability",
        "label": "Mod `$.session.send({ to, text })` delivers a message via the SendMessage delivery channel",
        "license_status": "official-public-docs-derived",
        "summary": "Mod 可调用 `$.session.send({ to, text })` 向另一会话（`{ sessionId }`）、子代理或队友（`{ agentId }`）或来信回复地址发送纯文本；投递通道与 SendMessage 工具相同。消息入队即 resolve `{ isDelivered: true }`；未投递时 resolve `{ isDelivered: false, reason }`。",
        "sources": SOURCES["mods_api"],
    },
    {
        "id": "doc_mod_ui_status_toast_log_notify_surfaces",
        "class": "Capability",
        "label": "Mod background-job display surfaces: `$.ui.status`, `$.ui.toast`, `$.ui.log`, `$.ui.notify`",
        "license_status": "official-public-docs-derived",
        "summary": "后台任务可在不启动回合的情况下展示文本：`$.ui.status` 提示行常驻提示下方；`$.ui.toast` 几秒后消失；`$.ui.log` 写入 transcript 的暗色行且 Claude 不读取；`$.ui.notify` 按 `preferredNotifChannel` 设置发出终端通知。`isSent: true` 仅表示已发出，终端不回报用户是否看到。",
        "sources": SOURCES["mods_api"],
    },
    {
        "id": "doc_mod_refused_call_result_shapes_per_method",
        "class": "SecurityBoundary",
        "label": "Refused Mod call result shapes: `{ drop }`, reject, `{ deny }`, `{ isDelivered: false, reason }`",
        "license_status": "official-public-docs-derived",
        "summary": "中断或限额后被拒调用的返回形态按方法区分：`$.prompt.submit` 返回 `{ drop: '<reason>' }`；`$.command.run` reject（消息以 reason 结尾）；`$.agent.spawn` 返回 `{ deny: '<reason>' }`；`$.session.send` 返回 `{ isDelivered: false, reason }`；后台类工具（Bash run_in_background、Monitor、CronCreate）经 `$.tool.call` 返回 `{ deny: ... }`。拒绝原因四类：达到 `--max-turns`、超过 `--max-budget-usd`、host 结束输入、会话停止后无新输入。",
        "sources": SOURCES["mods_api"],
    },
    {
        "id": "doc_mod_interrupt_background_work_fate_table",
        "class": "SecurityBoundary",
        "label": "Post-interruption background work fate: queued work dropped; cron/monitor/subagent notice wait for next input",
        "license_status": "official-public-docs-derived",
        "summary": "用户停止回合后，Mod 已启动的后台工作命运：排队中的 prompt/command 被丢弃；CronCreate 一次性任务到点不起回合、待下次输入后运行；循环任务丢失该次运行但保留调度；monitor 在运行期间抛出的事件被丢弃；已 spawn 子代理的完成通知等待下次输入后到达；前台命令若在超时前被 Stop，按超时停止而非转入后台。",
        "sources": SOURCES["mods_api"],
    },
    {
        "id": "cli_cmd_subtask_forked_subagent",
        "class": "Tool",
        "label": "`/subtask <task>` spawns a forked subagent inheriting the full conversation",
        "license_status": "official-public-docs-derived",
        "summary": "`/subtask` 启动继承完整对话历史的 fork 子代理（后台运行、结果完成后回到本会话）；与复制整个会话到独立后台会话的 `/fork` 不同。agent view 关闭时 `/subtask` 不可用，`/fork` 改为启动 fork 子代理。",
        "sources": [SOURCES["agents"][0], SOURCES["commands"][0]],
    },
    {
        "id": "cli_cmd_agents_not_claude_agents",
        "class": "Capability",
        "label": "`/agents` prints subagent file-location notice; separate from the `claude agents` agent-view CLI",
        "license_status": "official-public-docs-derived",
        "summary": "`/agents` 命令打印提示：请 Claude 创建或管理子代理，或直接编辑 `.claude/agents/`、`~/.claude/agents/`；v2.1.197 及更早版本曾打开交互式子代理配置界面。名称相似但 `/agents` 与 `claude agents`（agent view CLI）相互独立。",
        "sources": [SOURCES["agents"][0], SOURCES["commands"][0]],
    },
    {
        "id": "doc_approvals_classifier_outputs_and_definition_dir",
        "class": "CIIntegration",
        "label": "Custom classifier `def.yml` `outputs` answer list under `.claude/classifiers/<name>/`",
        "license_status": "official-public-docs-derived",
        "summary": "自定义分类器定义文件 `def.yml` 位于仓库 `.claude/classifiers/<name>/`；`prompt` 给出模型问题，`outputs` 列出模型可选答案（如 `risk` 的 `[low, medium, high]`），另可设 `inputs`、`tools`、`budget`；规则条件以 `repo/<name>` 引用分类器答案。",
        "sources": SOURCES["approvals_classifiers"],
    },
    {
        "id": "doc_approvals_builtin_code_review_classifier",
        "class": "CIIntegration",
        "label": "Built-in `claude/code_review` classifier answers `pass`/`fail` with `.severity` level",
        "license_status": "official-public-docs-derived",
        "summary": "Approvals 内置分类器 `claude/code_review` 告知规则 Code Review 是否通过：无未解决 Important finding 为 `pass`，否则 `fail`；`claude/code_review.severity` 给出 `none`、`minimal` 或 `high`。规则条件如 `claude/code_review = pass`；与内置 `claude/diff` 分类器并列。",
        "sources": SOURCES["approvals_classifiers"],
    },
]

relations = [
    ("glossary_agentic_coding", "depends_on", "glossary_agentic_harness", "Agentic coding definition mounts on the existing agentic harness glossary anchor."),
    ("glossary_claude_directory", "integrates_with", "mem_rules_directory", "The .claude configuration directory contains the existing rules-directory anchor."),
    ("doc_mod_session_send_action", "integrates_with", "doc_mod_api_session_messages_usage", "session.send delivery attaches to the existing Mod session messages/usage API anchor."),
    ("doc_mod_ui_status_toast_log_notify_surfaces", "integrates_with", "doc_mod_background_prompt_submit", "UI display surfaces belong with the existing Mod background-job anchor."),
    ("doc_mod_refused_call_result_shapes_per_method", "constrained_by", "doc_mod_interrupt_queue_drop_boundary", "Refusal result shapes are mounted on the existing Mod interruption drop boundary anchor."),
    ("doc_mod_interrupt_background_work_fate_table", "constrained_by", "doc_mod_interrupt_queue_drop_boundary", "Background-work fate table extends the existing interruption queue-drop boundary anchor."),
    ("cli_cmd_subtask_forked_subagent", "depends_on", "doc_sdk_subagents_page", "The /subtask command mounts on the existing subagents documentation anchor."),
    ("cli_cmd_agents_not_claude_agents", "integrates_with", "cli_cmd_agents_view", "The /agents command entry sits alongside the existing claude agents agent-view CLI anchor."),
    ("doc_approvals_classifier_outputs_and_definition_dir", "depends_on", "approvals_custom_classifier", "Classifier outputs and definition directory attach to the existing custom classifier anchor."),
    ("doc_approvals_builtin_code_review_classifier", "integrates_with", "approvals_custom_classifier", "Built-in code-review classifier sits alongside the existing custom classifier anchor."),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_ids = {item["id"] for item in data["instances"]}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    instance_by_id = {item["id"]: item for item in data["instances"]}

    add_instances = [item for item in instances if item["id"] not in existing_ids]
    skipped_instances = len(instances) - len(add_instances)
    instance_by_id.update({item["id"]: item for item in add_instances})

    add_relations = []
    skipped_relations = 0
    for source, relation, target, note in relations:
        triple = (source, relation, target)
        if triple in existing_rel or source not in instance_by_id or target not in instance_by_id:
            skipped_relations += 1
            continue
        add_relations.append({
            "source_id": source,
            "source_label": instance_by_id[source]["label"],
            "relation": relation,
            "relation_label": relation,
            "target_id": target,
            "target_label": instance_by_id[target]["label"],
            "channel_or_note": note,
        })

    data["instances"].extend(add_instances)
    data["relations"].extend(add_relations)
    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(add_instances)} skipped_instances={skipped_instances}; added relations={len(add_relations)} skipped_relations={skipped_relations}")


if __name__ == "__main__":
    main()
