#!/usr/bin/env python3
"""Round114 (10 phase): add Skills documentation concepts not yet in ABox, deduped by id/label/triple."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTO = ROOT / "claude_code_ontology.json"
SRC = "https://code.claude.com/docs/en/skills"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

# (id, class, label, summary, license, anchor, relation, note)
entries = [
    ("skill_scope_enterprise_personal_project_plugin_account", "Skill",
     "Skill 加载范围分层：enterprise / personal / project / nested / additional-directory / plugin / claude.ai 账号",
     "官方 Skills 文档：保存位置决定哪些会话加载技能；enterprise 托管目录、个人 ~/.claude/skills、项目 .claude/skills、嵌套子目录、--add-dir 附加目录、插件目录与 claude.ai 同步账号各自对应不同可见范围。",
     "official-public-documentation-entry", "doc_skill_scope_subdir_parent_root_user_enterprise", "integrates_with",
     "skill loading scope layers"),
    ("skill_added_directory_loads_commands_agents", "Skill",
     "--add-dir / additionalDirectories 附加目录同时加载其 .claude/skills、commands 与 agents",
     "通过 --add-dir 或 Agent SDK additionalDirectories（TS）/ add_dirs（Python）加入的目录，除技能外一并加载该目录的 .claude/commands/ 与 .claude/agents/。",
     "official-public-documentation-entry", "cli_add_dir", "integrates_with",
     "added directory loads commands and agents"),
    ("skill_clash_prefixed_name", "Skill",
     "同名技能冲突：附加目录技能加 <prefix>:<skill-name> 前缀；企业>个人>项目的来源优先级",
     "附加目录技能文件夹名与 enterprise/personal/project 或更早附加目录技能冲突时，菜单与调用以前缀形式展示；同名技能由来源层级决定 /name 实际运行哪一个。",
     "official-public-documentation-entry", "doc_workflow_name_scope_project_personal_precedence", "integrates_with",
     "same-name skill clash prefix and precedence"),
    ("skill_cowork_cloud_no_local_skills", "Skill",
     "Cowork 与云端会话不读取本机 ~/.claude/skills，仅加载 claude.ai 账号启用并在会话启动时同步的技能",
     "Cowork 会话与云端会话（含云端定时任务）不读取本机个人技能目录；交互式与定时 Cowork 会话加载账号启用的技能，会话启动时同步。",
     "official-public-documentation-entry", "cap_skills_hooks_memory", "integrates_with",
     "cowork and cloud sessions do not read local skills"),
    ("skill_synced_frontmatter_session_wide", "Skill",
     "claude.ai 同步技能的 frontmatter 在各类会话中生效；allowed-tools 走正常权限流程",
     "同步技能 frontmatter 规则适用于所有会话形态；其工具授权进入正常权限流程；组织开启 allowManagedPermissionRulesOnly 时受托管权限规则约束。",
     "official-public-documentation-entry", "fix_claude_ai_synced_skills_org_off_recoverable_trash", "integrates_with",
     "synced skill frontmatter applies session-wide"),
    ("skill_synced_body_cloud_isolated_container", "Skill",
     "同步技能正文按会话形态生效：云会话隔离容器内保留本地行为；Cowork 桌面会话受本机边界约束",
     "同步技能正文行为取决于会话运行位置：云会话在隔离容器中保持本地技能行为；桌面 Cowork 会话正文受本机环境与边界约束。",
     "official-public-documentation-entry", "fix_claude_ai_synced_skills_signed_out_cleanup_period_days", "integrates_with",
     "synced skill body behavior by session location"),
    ("skill_mcp_server_unsupported_local_features", "PluginSkill",
     "MCP 服务器提供的技能不适用本地技能特性：指定 frontmatter 字段、! 命令与 @ 引用文件被忽略",
     "服务器供给内容的 MCP 技能中，allowed-tools、disallowed-tools、hooks、model、effort、context、agent、background、shell、paths、metadata 等字段被忽略；! 命令不运行，@ 引用文件不可用。",
     "official-public-documentation-entry", "skill_mcp_server_publish", "integrates_with",
     "MCP skill unsupported local-only features"),
    ("skill_invocation_restriction_fields", "Skill",
     "技能调用方控制：disable-model-invocation 禁止模型自动调用；user-invocable 控制菜单可见性",
     "默认人与模型都可调用任意技能；disable-model-invocation: true 阻止模型自动调用；user-invocable 控制该技能是否出现在调用菜单。",
     "official-public-documentation-entry", "skill_user_invocable", "integrates_with",
     "skill invocation restriction frontmatter fields"),
    ("skill_content_lifecycle_message_persists_permission_clears", "MemoryContext",
     "技能生命周期：渲染后的 SKILL.md 作为单条消息进入对话并跨回合保留；allowed-tools 授权在下一回合清除",
     "技能被调用时渲染后的 SKILL.md 内容作为单条消息进入会话并在后续回合保留；该持久性针对指令而非权限：allowed-tools 授权在下一条消息发出时清除。",
     "official-public-documentation-entry", "skill_workflow", "integrates_with",
     "skill content lifecycle: message persists, tool grant clears"),
    ("skill_injected_dynamic_context_command", "Skill",
     "动态上下文注入：!`<command>` 在技能内容发送前运行 shell，输出替换占位符",
     "技能正文用 !`<command>` 语法在内容发给 Claude 前执行 shell 命令；命令输出替换占位符，Claude 收到实际数据而非命令本身；同步技能正文的注入规则另见官方文档。",
     "official-public-documentation-entry", "skill_standard_open_standard", "integrates_with",
     "injected dynamic context shell command placeholder"),
    ("skill_injected_command_shell_selection", "Tool",
     "注入命令执行工具由 frontmatter shell 键与环境选择：Bash 或 PowerShell；不兼容组合直接失败调用",
     "技能注入命令运行工具取自 frontmatter shell 键与运行环境；多数组合经 Bash 或 PowerShell 工具执行；shell: powershell 与不兼容环境的组合会使调用直接失败。",
     "official-public-documentation-entry", "skill_injected_dynamic_context_command", "integrates_with",
     "injected command shell selection and failure"),
    ("skill_run_in_subagent", "Skill",
     "技能可在子代理中运行：context=fork 隔离上下文；技能正文保持简洁，子代理返回摘要结果",
     "技能通过 context=fork 在子代理上下文中运行；正文保持简洁，子代理隔离执行并回交摘要，保持主会话聚焦。",
     "official-public-documentation-entry", "doc_feature_skill_subagent_composition", "integrates_with",
     "skill runs in a subagent with fork context"),
    ("skill_visibility_override_settings", "Capability",
     "skillOverrides 设置在不编辑 SKILL.md 的前提下覆盖技能可见性；/skills 菜单写入该设置",
     "skillOverrides 设置从配置层控制技能可见性，适用于不便修改的共享仓库内技能；/skills 菜单高亮选择后写入该覆盖项。",
     "official-public-documentation-entry", "set_key_skill_overrides", "integrates_with",
     "skill visibility override from settings"),
    ("skill_unused_cost_report_skill_doctor", "Capability",
     "未使用技能成本报告：/skill-doctor 展示各技能上下文成本与使用频次，供决定关闭",
     "技能列表中每个技能每回合都占用上下文；/skill-doctor 报告各技能成本与使用频次，交互式会话中报告在界面打开，据此决定关闭哪些技能。",
     "official-public-documentation-entry", "cmd_skill_doctor", "integrates_with",
     "unused skill cost and usage report"),
    ("skill_distribution_scopes", "Skill",
     "技能分发范围：项目技能提交版本控制、插件 skills/ 目录、托管设置组织级部署",
     "技能按受众在不同范围分发：项目技能提交 .claude/skills/ 到版本控制；插件在其 skills/ 目录组织；托管设置将技能部署到整个组织。",
     "official-public-documentation-entry", "skill_workflow", "integrates_with",
     "skill distribution scopes project plugin managed"),
    ("skill_content_types_reference_convention", "Skill",
     "技能内容类型：参考内容（知识/规范/模式/风格/领域知识）内联运行；其余为流程性指令",
     "技能文件可包含任意指令；按调用方式规划内容：参考内容提供当前工作可套用的知识、约定、模式、风格指南与领域知识，内联运行；其余为流程性步骤。",
     "official-public-documentation-entry", "skill_frontmatter_fields", "integrates_with",
     "skill content types reference vs procedural"),
    ("skill_command_name_position_in_message", "Skill",
     "技能名称在消息中的位置决定调用：置于开头直接运行；普通文本之后仅授权运行而不触发",
     "直接运行技能需把名称放在消息开头；名称出现在普通文本之后作为独立词时，仅赋予运行权限而不实际运行。",
     "official-public-documentation-entry", "skill_command_name_source_precedence", "integrates_with",
     "skill name position in message controls invocation"),
    ("skill_supporting_files_skill_dir_ref", "Skill",
     "技能支撑文件与脚本经技能目录 ${CLAUDE_SKILL_DIR} 引用（既有锚点，补充目录内文件引用边界）",
     "技能可附带脚本与支撑文件；文件通过技能目录变量引用，与技能目录一同打包；本地技能的支撑文件交付方式区别于 MCP 服务器技能的资源交付。",
     "official-public-documentation-entry", "skill_directory_supporting_files", "integrates_with",
     "skill supporting files referenced via skill directory"),
]

added = 0
for (sid, cls, label, summary, lic, anchor, rel, note) in entries:
    if sid in existing:
        continue
    if label in labels:
        continue
    triple = (sid, rel, anchor)
    if triple in triples:
        continue
    inst = {
        "id": sid,
        "class": cls,
        "label": label,
        "license_status": lic,
        "permissions": "仅记录官方公开文档描述的功能形态；具体工具授权、模型可用性与组织策略以官方文档与运行环境为准。",
        "summary": summary,
        "sources": [SRC],
        "attributes": {"area": "skills-doc", "note": note},
    }
    ont["instances"].append(inst)
    ont["relations"].append({
        "source_id": sid,
        "source_label": label,
        "relation": rel,
        "relation_label": next((r["relation_label"] for r in ont["relations"] if r["relation"] == rel), rel),
        "target_id": anchor,
        "target_label": next((i["label"] for i in ont["instances"] if i["id"] == anchor), anchor),
        "channel_or_note": note,
    })
    existing[sid] = inst
    labels.add(label)
    triples.add(triple)
    added += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added} relations={added}")
print("total instances", len(ont["instances"]), "relations", len(ont["relations"]))
