#!/usr/bin/env python3
"""0-minute phase round 26: add verified uncovered settings-reference and changelog entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"
DOC_CHANGELOG = "https://code.claude.com/docs/en/changelog"

NEW = [
    {
        "id": "setting_keybinding_flavor",
        "class": "Capability",
        "label": "keybindingFlavor 已废弃按键风味兼容键",
        "summary": "官方 settings-reference：keybindingFlavor 自 v2.1.261 起废弃且不再生效；输入框词编辑键始终遵循 readline/Bash 约定。旧设置文件仍可读取该键以保持兼容，新配置不应依赖它。",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_precedence",
        "relation": "integrates_with",
        "note": "废弃兼容键挂在既有设置优先级栈锚点下；只记录公开配置状态，不记录内部按键实现。",
        "attributes": {"status": "deprecated", "since_version": "2.1.261", "type": "string"},
    },
    {
        "id": "setting_prompt_suggestion_enabled",
        "class": "Capability",
        "label": "promptSuggestionEnabled 输入框灰色提示预测开关",
        "summary": "官方 settings-reference：promptSuggestionEnabled 控制提示输入框中的灰色预测建议；false 隐藏建议。CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION 环境变量可对单会话覆盖该键。",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_precedence",
        "relation": "integrates_with",
        "note": "提示建议开关挂在既有设置优先级栈锚点下；环境变量覆盖边界来自官方文档。",
        "attributes": {"type": "Boolean", "default": True, "env_override": "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"},
    },
    {
        "id": "setting_respond_to_bash_commands",
        "class": "Capability",
        "label": "respondToBashCommands Shell 命令输出是否触发回复",
        "summary": "官方 settings-reference：使用 ! 前缀运行 Shell 命令时，默认命令输出进入对话并由 Claude 回复；false 仅把输出加入上下文而不回复，便于连续执行多条命令后再统一提问。",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_bash",
        "relation": "integrates_with",
        "note": "Shell 命令回复行为挂在既有 Bash 工具锚点下。",
        "attributes": {"type": "Boolean", "default": True, "input_prefix": "!"},
    },
    {
        "id": "setting_terminal_title_from_rename",
        "class": "Capability",
        "label": "terminalTitleFromRename 会话重命名后的终端标签标题开关",
        "summary": "官方 settings-reference：默认终端标签使用对话生成标题；用 /rename 或 --name 命名会话后标签显示该名称。false 保持生成标题，会话名本身仍保留并可被 /resume 与会话选择器使用。",
        "sources": [DOC_SETTINGS],
        "anchor": "surface_terminal_cli",
        "relation": "exposes_surface",
        "note": "终端标题展示边界挂在既有 CLI 终端形态锚点下。",
        "attributes": {"type": "Boolean", "default": True},
    },
    {
        "id": "setting_vim_insert_mode_remaps",
        "class": "Capability",
        "label": "vimInsertModeRemaps Vim 插入模式两键序列映射",
        "summary": "官方 settings-reference：vimInsertModeRemaps 把 Vim 编辑器模式中的两字符插入序列映射为 Escape；每个按键序列必须是两个可打印字符，唯一支持目标为 <Esc>，其他条目被忽略。作用域为用户或托管设置，仓库不能重映射个人按键。",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_managed",
        "relation": "constrained_by",
        "note": "Vim 按键映射受用户/托管作用域边界约束；挂在既有托管设置锚点下。",
        "attributes": {"mode": "vim", "target": "<Esc>", "sequence_length": 2, "scope": "user-or-managed"},
    },
    {
        "id": "setting_include_co_authored_by",
        "class": "Capability",
        "label": "includeCoAuthoredBy 旧版 Git/PR 署名兼容键",
        "summary": "官方 settings-reference：includeCoAuthoredBy 自 v2.0.62 起被 attribution 替代；旧文件中 false 仍被读取。一旦设置 attribution.commit 或 attribution.pr，规则以 attribution 为准。",
        "sources": [DOC_SETTINGS],
        "anchor": "cap_git_workflow",
        "relation": "integrates_with",
        "note": "旧署名兼容键挂在既有 Git 工作流锚点下；替代关系来自官方设置文档。",
        "attributes": {"status": "deprecated", "since_version": "2.0.62", "replaced_by": "attribution"},
    },
    {
        "id": "setting_permission_explainer_enabled",
        "class": "PermissionBoundary",
        "label": "permissionExplainerEnabled 已移除权限提示解释开关",
        "summary": "官方 settings-reference：permissionExplainerEnabled 自 v2.1.257 随 Bash/PowerShell 权限提示上的 Ctrl+E 命令解释一并移除；当前版本设置该键无效。历史范围为全局配置，仅适用于 v2.1.256 及更早版本。",
        "sources": [DOC_SETTINGS],
        "anchor": "settings_managed",
        "relation": "constrained_by",
        "note": "已移除权限提示能力受托管/全局配置边界约束；只记录公开版本边界。",
        "attributes": {"status": "removed", "since_version": "2.1.257", "type": "Boolean", "legacy_scope": "global config"},
    },
    {
        "id": "setting_teammate_default_model",
        "class": "Capability",
        "label": "teammateDefaultModel 已移除队友默认模型键",
        "summary": "官方 settings-reference：teammateDefaultModel 自 v2.1.234 随 /config 的 Default teammate model 行移除；当前版本设置无效。旧版用于为提示未指定模型的 Agent Teams 队友选择模型别名、完整模型 ID 或 null 跟随主模型。",
        "sources": [DOC_SETTINGS],
        "anchor": "team_teammate",
        "relation": "depends_on",
        "note": "已移除队友模型配置挂在既有队友会话锚点下；当前模型选择规则以官方 Agent Teams 文档为准。",
        "attributes": {"status": "removed", "since_version": "2.1.234", "type": "string|null", "legacy_scope": "global config"},
    },
    {
        "id": "setting_claude_in_chrome_default_enabled",
        "class": "Surface",
        "label": "claudeInChromeDefaultEnabled 默认启用 Chrome 集成开关",
        "summary": "官方 settings-reference：该键让每次交互式 CLI 会话默认开启 Chrome 集成，无需每次传 --chrome；Remote Control 启动的项目线程会话跟随此键，bypassPermissions 模式除外。v2.1.287 起也适用于 VS Code 扩展会话；从 /chrome 或启动对话框开启默认 Chrome 时写入。",
        "sources": [DOC_SETTINGS],
        "anchor": "chrome_integration",
        "relation": "exposes_surface",
        "note": "Chrome 默认开启配置挂在既有 Chrome 集成表面锚点下；模式例外与扩展适用版本来自官方文档。",
        "attributes": {"type": "Boolean", "default_flag": "--chrome", "scope": "global config", "vscode_since": "2.1.287"},
    },
    {
        "id": "entry_2_1_332_compaction_summary_attribution_fix",
        "class": "Session",
        "label": "2.1.332 压缩摘要在重载、恢复或分叉后不再显示为本人提示",
        "summary": "官方 changelog 2.1.332：修复压缩摘要在重新加载、恢复或分叉压缩会话后显示为用户自己的提示，并出现在 Rewind 与提示历史中的归属问题。条目只记录公开会话展示边界，不记录内部摘要算法或提示模板。",
        "sources": [DOC_CHANGELOG],
        "anchor": "session_compact",
        "relation": "integrates_with",
        "note": "压缩摘要归属修复挂在既有上下文压缩会话锚点下；来源为官方公开 changelog。",
        "attributes": {"version": "2.1.332", "topic": "compaction summary attribution after reload, resume or fork"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-doc-derived" if "changelog" not in entry["sources"][0] else "official-public-changelog-entry",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels.get(entry["relation"], "暴露接入面" if entry["relation"] == "exposes_surface" else entry["relation"]),
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
