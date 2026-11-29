#!/usr/bin/env python3
"""35-minute phase round 36: add verified adoption-kit and PR Steward documentation entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_CHAMPION = "https://code.claude.com/docs/en/champion-kit"
DOC_COMMUNICATIONS = "https://code.claude.com/docs/en/communications-kit"
DOC_STEWARD = "https://code.claude.com/docs/en/pr-steward"
DOC_STEWARD_PR = "https://code.claude.com/docs/en/pr-steward-pull-requests"
DOC_STEWARD_SECURITY = "https://code.claude.com/docs/en/pr-steward-security"

NEW = [
    {
        "id": "adoption_champion_role",
        "class": "Capability",
        "label": "Champion role: share discoveries, answer colleague questions, grow recurring adoption habits",
        "summary": "官方 Champion kit：内部倡导者的三个相互强化行为是分享自身实践、成为同事询问时可求助的人、并建立轻量持续习惯。该条目只记录文档化推广职责与协作边界，不把倡导者能力视为产品内置功能。",
        "sources": [DOC_CHAMPION],
        "anchor": "claude_code_cli",
        "relation": "integrates_with",
        "note": "团队推广职责挂在 CLI 产品锚点下；三种行为与各自实践描述来自官方 Champion kit。",
        "attributes": {"behaviors": ["Share what you discover", "Be the person people ask", "Grow the circle"]},
    },
    {
        "id": "adoption_champion_time_budget",
        "class": "Capability",
        "label": "Champion weekly time budget: short public sharing, Q&A and optional pairing remain a multiplier on existing work",
        "summary": "官方 Champion kit：倡导者活动预期贴合普通工作周，分享提示与成果约 15 分钟、共享频道答疑约 20 分钟、每周展示线程约 5 分钟，可选结对或演示 0–30 分钟；边界是不把该角色变成额外支持责任。",
        "sources": [DOC_CHAMPION],
        "anchor": "adoption_champion_role",
        "relation": "depends_on",
        "note": "时间预算是 Champion 角色的协作约束，挂在角色实例下；时长、可选活动与非额外职责边界来自官方页面。",
        "attributes": {
            "weekly_minutes": {"share_wins_prompts": 15, "shared_channel_questions": 20, "weekly_show_and_tell": 5},
            "optional_pairing_or_walkthrough_minutes": "0–30",
        },
    },
    {
        "id": "adoption_champion_reusable_technique_sharing",
        "class": "Capability",
        "label": "Champion share reusable techniques from the team's own codebase rather than completed outcome reports",
        "summary": "官方 Champion kit：最有说服力的分享是同事明天可复用的具体技术，而不是已完成结果的状态更新；示例来自本仓库、提示、截图和小胜利。条目记录推广材料口径，不收录内部仓库代码或未公开实现。",
        "sources": [DOC_CHAMPION],
        "anchor": "adoption_champion_role",
        "relation": "exposes",
        "note": "可复用技术分享口径挂在 Champion 角色下；材料类型与“技术优于状态更新”的边界来自官方页面。",
        "attributes": {"recommended_materials": ["prompts", "screenshots", "small wins from own work"]},
    },
    {
        "id": "adoption_champion_grow_circle_habits",
        "class": "Capability",
        "label": "Grow the adoption circle through lightweight recurring habits such as a dedicated channel or weekly thread",
        "summary": "官方 Champion kit：依赖单个倡导者的采用是脆弱的；频道、每周线程等少量轻量重复习惯让采用势头在个人注意力离开后继续积累。条目记录推广协作模式，不声称产品自动生成组织习惯。",
        "sources": [DOC_CHAMPION],
        "anchor": "adoption_champion_role",
        "relation": "exposes",
        "note": "持续习惯模式挂在 Champion 角色下；单人脆弱性与共享习惯复利表述来自官方页面。",
        "attributes": {"examples": ["dedicated channel", "weekly thread"]},
    },
    {
        "id": "adoption_communications_rollout_checklist",
        "class": "IntegrationArtifact",
        "label": "Communications rollout pre-send checklist: channel, install test, data-handling link, first task, owner and sponsor",
        "summary": "官方 Communications kit：发送组织推广公告前需准备频道与链接、至少一台机器测试安装、数据处理说明、一个真实首个任务、前 48 小时频道负责人以及可发或联署公告的管理层发起人。条目记录上线沟通检查项，不代表自动化通知能力。",
        "sources": [DOC_COMMUNICATIONS],
        "anchor": "claude_code_cli",
        "relation": "integrates_with",
        "note": "上线沟通清单挂在 CLI 产品锚点下；六项检查项及其作用来自官方 Communications kit。",
        "attributes": {
            "checklist": ["channel created and linked", "install tested", "security/data link ready", "concrete first task", "named owner for first 48 hours", "C-suite sponsor"]
        },
    },
    {
        "id": "adoption_communications_drip_campaign",
        "class": "IntegrationArtifact",
        "label": "Tips-and-tricks drip campaign: spaced standalone messages drive feature activation after launch",
        "summary": "官方 Communications kit：可粘贴的 Slack 或 Teams 消息按钩子、收益、立即尝试提示和文档链接组织；每周一两条独立投放，顺序不限。条目记录推广消息编排方式，不内置消息发送通道或自动活动引擎。",
        "sources": [DOC_COMMUNICATIONS],
        "anchor": "adoption_communications_rollout_checklist",
        "relation": "depends_on",
        "note": "分段投放活动挂在上线清单下；消息结构、频率、独立性与无顺序边界来自官方页面。",
        "attributes": {"message_parts": ["hook", "payoff", "try-it-now prompt", "docs link"], "recommended_frequency": "one or two per week"},
    },
    {
        "id": "adoption_communications_faq_responses",
        "class": "IntegrationArtifact",
        "label": "Communications FAQ one-line responses cover editor support, install setup, data handling, repository access, agent-versus-autocomplete and first task",
        "summary": "官方 Communications kit：FAQ 一行答复覆盖 VS Code/JetBrains 支持、安装后运行 claude 与 /init、代码送往 Anthropic API 的数据口径、工作目录读取权限、Claude Code 作为多文件代理与自动补全的区别，以及先试一个积压 bug。条目只记录公开问答口径，不扩展许可证或数据训练条款。",
        "sources": [DOC_COMMUNICATIONS],
        "anchor": "adoption_communications_rollout_checklist",
        "relation": "exposes",
        "note": "FAQ 答复集挂在上线清单下；问题范围、对应官方链接与产品对比口径来自官方 Communications kit。",
        "attributes": {"topics": ["editor support", "install setup", "data handling", "repository access", "agent versus autocomplete", "first task"]},
    },
    {
        "id": "adoption_communications_prompt_templates",
        "class": "IntegrationArtifact",
        "label": "Adoption starter prompt templates for bug fix, code walkthrough, safe refactor and tests",
        "summary": "官方 Communications kit：已安装但不知如何提问的工程师可复用任务提示模板，覆盖修 bug、理解模块与入口、计划模式安全重构、写测试覆盖边界场景；方括号处应替换为本仓库真实文件或模块。条目记录提示模板，不记录模型内部行为。",
        "sources": [DOC_COMMUNICATIONS],
        "anchor": "skill_workflow",
        "relation": "integrates_with",
        "note": "推广提示模板挂在可复用技能工作流锚点下；模板任务类型与占位替换边界来自官方页面。",
        "attributes": {"tasks": ["Fix a bug", "Understand code", "Safe refactor", "Write tests"]},
    },
    {
        "id": "doc_pr_steward_repo_skill_instructions",
        "class": "Skill",
        "label": "PR Steward repository instructions at .claude/skills/steward/SKILL.md for repo-specific behavior",
        "summary": "官方 PR Steward pull-request 文档：仓库可在 .claude/skills/steward/SKILL.md 保存供所有人 PR 使用的 Steward 指令；该文件是给代理的指令材料，边界是项目技能配置与人工评审规则不能替代审批、合并保护。",
        "sources": [DOC_STEWARD_PR],
        "anchor": "doc_pr_steward_agent",
        "relation": "delegates_to",
        "note": "仓库专属 Steward 指令挂在 PR Steward 代理下；路径、适用范围与指令材料边界来自官方 PR 页面。",
        "attributes": {"instruction_path": ".claude/skills/steward/SKILL.md"},
    },
    {
        "id": "doc_pr_steward_refused_github_app_requests",
        "class": "SecurityBoundary",
        "label": "PR Steward Anthropic-hosted service refuses approval, branch protection/ruleset/status/check-run writes, branch deletion and tags",
        "summary": "官方 PR Steward security 文档：Anthropic 托管环境会拒绝 Steward 以 GitHub App 身份发出的审批、修改分支保护/规则集/状态或写 check run、删除分支、推送标签请求；其余请求留给 GitHub 分支规则控制。条目记录公开服务拒绝边界，不收录令牌或内部调用签名。",
        "sources": [DOC_STEWARD_SECURITY],
        "anchor": "doc_pr_steward_security_boundary",
        "relation": "constrained_by",
        "note": "拒绝清单挂在既有 Steward 权限边界下；请求类别、托管环境与 GitHub 分支规则分工来自官方安全页面。",
        "attributes": {"refused_requests": ["Approve a pull request", "Change branch protection, rulesets, or statuses, or write check runs", "Delete a branch", "Push tags"]},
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
            "license_status": "official-public-docs-derived",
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
                "relation_label": relation_labels.get(entry["relation"], entry["relation"]),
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
