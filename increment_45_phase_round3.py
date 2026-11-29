#!/usr/bin/env python3
"""45-minute phase round 3: add verified official checkpointing and tool-reference concepts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOC = "https://code.claude.com/docs/en"
CHECKPOINT = f"{DOC}/checkpointing"
TOOLS = f"{DOC}/tools-reference"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
by_id = {item["id"]: item for item in instances}
existing_ids = set(by_id)
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

new_items = [
    {
        "id": "doc_checkpoint_bash_only_changes_not_tracked",
        "class": "Session",
        "label": "检查点：仅 Bash 命令改动的文件不被跟踪",
        "license_status": "official-public-docs-derived",
        "summary": "官方 checkpointing 文档：文件若先由文件编辑工具改过，/rewind 可撤销其后 Bash 造成的改动；只被 Bash 修改的文件不进入会话跟踪，需用 Git 等版本控制恢复。条目只记录跟踪边界，不推断内部 diff 存储。",
        "sources": [CHECKPOINT],
        "attributes": {"area": "checkpointing", "limitation": "bash-only-file-changes"},
    },
    {
        "id": "doc_checkpoint_subagent_edits_restore_depends_on_mode",
        "class": "Session",
        "label": "检查点：子代理编辑是否恢复取决于运行模式",
        "license_status": "official-public-docs-derived",
        "summary": "官方 checkpointing 文档：子代理使用文件编辑工具的改动通常不被父会话检查点捕获；能否在 /rewind 时恢复取决于子代理运行模式，例如前台 fork 技能在本回合编辑工作树时按常规恢复。边界：不记录未公开的子代理 transcript 内部结构。",
        "sources": [CHECKPOINT],
        "attributes": {"area": "checkpointing", "limitation": "subagent-edits"},
    },
    {
        "id": "doc_checkpoint_mid_turn_message_no_own_checkpoint",
        "class": "Session",
        "label": "检查点：回合进行中输入的消息没有独立检查点",
        "license_status": "official-public-docs-derived",
        "summary": "官方 checkpointing 文档：Claude 仍在工作时输入的消息在 /rewind 菜单可标记为 No code restore；该消息自身没有检查点。要撤销消息之后产生的文件编辑，需选择启动本回合的 prompt 并恢复整回合代码改动。",
        "sources": [CHECKPOINT],
        "attributes": {"area": "checkpointing", "limitation": "mid-turn-message"},
    },
    {
        "id": "doc_checkpoint_symlink_hardlink_skipped_on_restore",
        "class": "SecurityBoundary",
        "label": "检查点恢复：符号链接与硬链接路径跳过",
        "license_status": "official-public-docs-derived",
        "summary": "官方 checkpointing 文档：/rewind 恢复代码时，检查点跳过符号链接或硬链接路径，并显示跳过文件数警告；这些文件保留当前内容。边界：链接目标本身的外部改动不受检查点管理。",
        "sources": [CHECKPOINT],
        "attributes": {"area": "checkpointing", "limitation": "symlink-hardlink-paths"},
    },
    {
        "id": "doc_checkpoint_not_replacement_for_version_control",
        "class": "SecurityBoundary",
        "label": "检查点不是版本控制替代品",
        "license_status": "official-public-docs-derived",
        "summary": "官方 checkpointing 文档：检查点面向会话内快速恢复；永久版本历史、协作、提交、分支与长期历史仍应使用 Git 等版本控制。条目区分会话恢复状态与仓库版本历史。",
        "sources": [CHECKPOINT],
        "attributes": {"area": "checkpointing", "boundary": "version-control-separation"},
    },
    {
        "id": "doc_ask_user_question_multiple_choice_or_free_text",
        "class": "Tool",
        "label": "AskUserQuestion 多选选项、Other 行与备注自由文本输入",
        "license_status": "official-public-docs-derived",
        "summary": "官方 tools-reference：AskUserQuestion 在需要决策或澄清时提出多选问题；用户可选择选项，也可通过 Other 行或备注字段输入自有文本。该条目记录交互输入口径，不改变审批权限。",
        "sources": [TOOLS],
        "attributes": {"area": "tool-ask-user-question", "input_modes": ["multiple-choice", "other-row", "notes-field"]},
    },
    {
        "id": "doc_bash_command_runs_in_separate_process",
        "class": "Tool",
        "label": "Bash 工具每条命令在独立进程中运行",
        "license_status": "official-public-docs-derived",
        "summary": "官方 tools-reference：Bash 工具将每条命令放入单独进程运行；命令之间的工作目录、环境变量与持久化范围以官方持久化规则为准，进程隔离不等于共享 shell 会话。",
        "sources": [TOOLS],
        "attributes": {"area": "tool-bash", "process_boundary": "separate-process-per-command"},
    },
    {
        "id": "doc_websearch_backend_returns_titles_urls_not_pages",
        "class": "Tool",
        "label": "WebSearch 后端返回标题与 URL，不抓取结果页",
        "license_status": "official-public-docs-derived",
        "summary": "官方 tools-reference：WebSearch 查询 Anthropic 网络搜索后端并返回结果标题与 URL；它不抓取页面，读取搜索结果页面需后续调用 WebFetch。条目区分搜索结果检索与页面内容读取。",
        "sources": [TOOLS],
        "attributes": {"area": "tool-web-search", "backend": "anthropic-web-search"},
    },
    {
        "id": "doc_write_full_content_no_append_or_merge",
        "class": "Tool",
        "label": "Write 以完整内容创建或覆盖文件，不追加或合并",
        "license_status": "official-public-docs-derived",
        "summary": "官方 tools-reference：Write 创建新文件或用提供的完整内容覆盖已有文件；它不追加、不做内容合并。覆盖前是否要求当前会话读过已有文件，取决于模型与文件条件。",
        "sources": [TOOLS],
        "attributes": {"area": "tool-write", "write_mode": "full-content-overwrite"},
    },
]

links = [
    ("doc_checkpoint_bash_only_changes_not_tracked", "integrates_with", "session_checkpoint", "Bash-only 文件跟踪限制属于会话检查点的恢复边界。"),
    ("doc_checkpoint_subagent_edits_restore_depends_on_mode", "integrates_with", "session_checkpoint", "子代理编辑恢复条件由检查点会话状态与运行模式共同决定。"),
    ("doc_checkpoint_mid_turn_message_no_own_checkpoint", "integrates_with", "checkpoint_rewind_actions", "回合中消息的独立检查点缺失体现在 /rewind 菜单恢复选择中。"),
    ("doc_checkpoint_symlink_hardlink_skipped_on_restore", "constrained_by", "session_checkpoint", "链接路径跳过规则受检查点恢复范围约束。"),
    ("doc_checkpoint_not_replacement_for_version_control", "constrained_by", "session_checkpoint", "会话检查点与长期版本控制职责分离。"),
    ("doc_ask_user_question_multiple_choice_or_free_text", "integrates_with", "tool_ask_user_question", "选项、Other 行与备注输入属于 AskUserQuestion 交互能力。"),
    ("doc_bash_command_runs_in_separate_process", "integrates_with", "tool_bash_output_limits", "命令独立进程边界与 Bash 输出读回限额同属 Bash 工具运行规则。"),
    ("doc_websearch_backend_returns_titles_urls_not_pages", "integrates_with", "tool_web_search", "搜索标题/URL 返回与页面抓取分离属于 WebSearch 工具行为边界。"),
    ("doc_write_full_content_no_append_or_merge", "integrates_with", "tool_write", "完整覆盖、不追加合并的写入口径属于 Write 工具行为。"),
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
            "source_label": item["class"],
            "relation": "instance_of",
            "relation_label": relation_labels["instance_of"],
            "target_id": item["id"],
            "target_label": item["label"],
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        triples.add(class_triple)
        added_relations += 1

for source_id, relation, target_id, note in links:
    if source_id not in by_id or target_id not in by_id:
        raise SystemExit(f"missing anchor: {source_id} or {target_id}")
    triple = (source_id, relation, target_id)
    if triple in triples:
        continue
    source = by_id[source_id]
    target = by_id[target_id]
    relations.append({
        "source_id": source_id,
        "source_label": source["label"],
        "relation": relation,
        "relation_label": relation_labels.get(relation, relation),
        "target_id": target_id,
        "target_label": target["label"],
        "channel_or_note": note,
    })
    triples.add(triple)
    added_relations += 1

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances", added_instances, "added relations", added_relations,
      "total", len(instances), len(relations), len(data["boundaries"]))
