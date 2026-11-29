#!/usr/bin/env python3
"""Phase 15 round 42: add verified official-doc ABox entries after disk dedup."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

DOC_BASE = "https://code.claude.com/docs/en"
SOURCES = {
    "ultrareview": [f"{DOC_BASE}/ultrareview"],
    "agent_teams": [f"{DOC_BASE}/agent-teams"],
    "approvals": [f"{DOC_BASE}/approvals"],
    "sandbox": [f"{DOC_BASE}/settings-reference", f"{DOC_BASE}/sandboxing"],
    "agent_view": [f"{DOC_BASE}/agent-view"],
}

instances = [
    {
        "id": "doc_ultrareview_custom_base_branch_commit_tag",
        "class": "Capability",
        "label": "UltraReview custom base: branch, commit ID or tag",
        "license_status": "official-public-docs-derived",
        "summary": "UltraReview 可把当前分支对照默认分支之外的 base 比较；base 可为远端分支、提交 ID 或标签，缺失分支由 origin 拉取。",
        "sources": SOURCES["ultrareview"],
        "attributes": {"scope": "CLI /code-review ultra <base>; review diff since base"},
    },
    {
        "id": "doc_ultrareview_github_pr_mode",
        "class": "CIIntegration",
        "label": "UltraReview GitHub PR mode: PR number, #number, PR label or URL",
        "license_status": "official-public-docs-derived",
        "summary": "PR 模式接受 PR 编号、#编号、PR 编号字样或粘贴的 PR URL；云端沙箱从 github.com 克隆 PR，连接的 GitHub 账号需仓库读权限。",
        "sources": SOURCES["ultrareview"],
        "attributes": {"boundary": "GitHub Enterprise Server 实例不走 PR 编号模式；本地分支审查在不带 PR 编号时运行。"},
    },
    {
        "id": "doc_ultrareview_plain_language_request_note",
        "class": "Capability",
        "label": "UltraReview plain-word request retained as review note",
        "license_status": "official-public-docs-derived",
        "summary": "普通自然语言请求作为审查备注保留，在启动对话框显示并关联后续发现；多词且非分支名/PR 引用时才按备注处理，单词按分支名解析。",
        "sources": SOURCES["ultrareview"],
    },
    {
        "id": "doc_ultrareview_diff_size_empty_first_commit_no_merge_base_fallback",
        "class": "SecurityBoundary",
        "label": "UltraReview diff limits: size, empty diff, first commit and no-merge-base fallback",
        "license_status": "official-public-docs-derived",
        "summary": "审查前先检查 diff：默认分支审查约 500 个变更文件、8,000 行；空 diff 拒绝；首次提交经确认后全量审查；无共同历史时回退到跟踪文件全量审查并受完整克隆与尺寸限制。",
        "sources": SOURCES["ultrareview"],
        "attributes": {"defaults": "thresholds are documented defaults and may change; current refusal names apply."},
    },
    {
        "id": "doc_ultrareview_background_task_tracking",
        "class": "Session",
        "label": "UltraReview background review task tracked through /tasks",
        "license_status": "official-public-docs-derived",
        "summary": "审查通常耗时 5–15 分钟并作为后台任务运行；/tasks 可查看运行/完成状态、详情或停止审查；停止后云端会话归档，不返回部分发现。",
        "sources": SOURCES["ultrareview"],
    },
    {
        "id": "doc_ultrareview_noninteractive_cli_subcommand",
        "class": "CIIntegration",
        "label": "claude ultrareview non-interactive subcommand for scripts and CI",
        "license_status": "official-public-docs-derived",
        "summary": "claude ultrareview 子命令供脚本或 CI 启动同一审查，阻塞到远端审查完成并输出结果；脚本运行本身构成全仓回退、计费与条款同意；`claude -p '/code-review ultra'` 不等审查结果。",
        "sources": SOURCES["ultrareview"],
        "attributes": {"flags": ["--json", "--timeout", "--post", "--no-post", "--trust-workspace"]},
    },
    {
        "id": "doc_team_teammate_independent_context_window",
        "class": "MemoryContext",
        "label": "Agent Teams teammate independent context window and inherited project context",
        "license_status": "official-public-docs-derived",
        "summary": "每个队友有独立上下文窗口；启动时像普通会话加载 CLAUDE.md、MCP 服务器和技能，并接收主会话派发提示；主会话历史不复制给队友。",
        "sources": SOURCES["agent_teams"],
    },
    {
        "id": "doc_team_teammate_token_usage_cache_boundary",
        "class": "ModelService",
        "label": "Agent Teams teammate token usage scales with active teammates; in-process cache TTL boundary",
        "license_status": "official-public-docs-derived",
        "summary": "团队总 token 用量随活跃队友数增长；进程内队友请求落在主对话缓存 TTL 桶之外，缓存默认保留五分钟；常规重复性任务需权衡额外成本。",
        "sources": SOURCES["agent_teams"],
    },
    {
        "id": "doc_approvals_public_beta_subscription_and_exclusion_boundaries",
        "class": "CIIntegration",
        "label": "Approvals public beta: Team/Enterprise availability and ZDR/HIPAA/CMEK/FERPA exclusions",
        "license_status": "official-public-docs-derived",
        "summary": "Approvals 作为 Claude Ship 的一部分，面向 Team 与 Enterprise 组织公开测试；启用 Zero Data Retention、HIPAA 配置、CMEK 时不可用，FERPA 或 Access Transparency 设置下不能启动。",
        "sources": SOURCES["approvals"],
    },
    {
        "id": "doc_approvals_policy_merge_access_and_owner_disable_boundary",
        "class": "PermissionBoundary",
        "label": "Approvals policy-file merge access turns policy on; Organization Owner can turn it off",
        "license_status": "official-public-docs-derived",
        "summary": "满足前置条件后，能把策略文件合入默认分支的人可开启 Approvals；Claude 组织 Owner 可关闭 Approvals。",
        "sources": SOURCES["approvals"],
    },
    {
        "id": "doc_approvals_observe_mode_policy_preview_and_billing",
        "class": "CIIntegration",
        "label": "Approvals observe mode previews policy decisions; reviews and classifier runs are billed",
        "license_status": "official-public-docs-derived",
        "summary": "策略先以 observe 模式启动，Claude Approvals 检查展示策略将会如何决定；观察模式下的审查与分类器运行同样计入计费。",
        "sources": SOURCES["approvals"],
    },
    {
        "id": "setting_sandbox_network_allowed_domains",
        "class": "SecurityBoundary",
        "label": "sandbox.network.allowedDomains pre-approved outbound sandbox domains",
        "license_status": "official-public-docs-derived",
        "summary": "允许沙箱命令预先访问的出站域名清单；条目支持域名、通配符、IP 字面量和可选端口后缀，可避免逐主机提示审批。",
        "sources": SOURCES["sandbox"],
    },
    {
        "id": "setting_sandbox_network_denied_domains",
        "class": "SecurityBoundary",
        "label": "sandbox.network.deniedDomains blocked outbound sandbox domains",
        "license_status": "official-public-docs-derived",
        "summary": "拒绝沙箱命令出站访问的域名清单，语法与 allowedDomains 的通配符、端口和 IPv6 形式一致；被拒绝域名即使命中允许规则仍保持阻断。",
        "sources": SOURCES["sandbox"],
    },
    {
        "id": "setting_sandbox_network_strict_allowlist",
        "class": "SecurityBoundary",
        "label": "sandbox.network.strictAllowlist denies hosts outside the sandbox domain allowlist",
        "license_status": "official-public-docs-derived",
        "summary": "开启后沙箱命令不能访问允许清单之外的主机，而不是按权限模式提示审批；允许清单由 allowedDomains 与 WebFetch 域名允许规则等组成；仓库设置不能切换该开关。",
        "sources": SOURCES["sandbox"],
    },
]

relations = [
    ("doc_ultrareview_custom_base_branch_commit_tag", "depends_on", "cli_cmd_ultrareview", "UltraReview custom-base concept attaches to the existing UltraReview command anchor."),
    ("doc_ultrareview_github_pr_mode", "integrates_with", "claude_code_action", "PR-mode review connects to the existing GitHub review integration group."),
    ("doc_ultrareview_plain_language_request_note", "integrates_with", "cli_cmd_ultrareview", "Plain-language request note is a command-input property mounted on the UltraReview command."),
    ("doc_ultrareview_diff_size_empty_first_commit_no_merge_base_fallback", "constrained_by", "cli_cmd_ultrareview", "Diff limits and fallback rules constrain UltraReview before review work starts."),
    ("doc_ultrareview_background_task_tracking", "integrates_with", "bg_session", "Running review uses the existing background-session anchor for task lifecycle."),
    ("doc_ultrareview_noninteractive_cli_subcommand", "depends_on", "cli_cmd_ultrareview", "Non-interactive subcommand reuses the same UltraReview review flow anchor."),
    ("doc_team_teammate_independent_context_window", "integrates_with", "team_lead", "Teammate context sits under the existing Agent Teams lead session anchor."),
    ("doc_team_teammate_token_usage_cache_boundary", "depends_on", "model_service_claude", "Token usage and teammate cache TTL are tied to the managed Claude model service."),
    ("doc_approvals_public_beta_subscription_and_exclusion_boundaries", "constrained_by", "doc_approvals_policy_size_count_and_pr_limits", "Availability exclusions mount under the existing Approvals policy documentation group."),
    ("doc_approvals_policy_merge_access_and_owner_disable_boundary", "constrained_by", "review_comment_command_gate", "Policy on/off access boundary attaches to the existing approval/review access gate."),
    ("doc_approvals_observe_mode_policy_preview_and_billing", "integrates_with", "doc_approvals_policy_size_count_and_pr_limits", "Observe mode lifecycle is mounted on the existing Approvals policy entry."),
    ("setting_sandbox_network_allowed_domains", "constrained_by", "doc_sandbox_network_isolation", "Allowed outbound domains are a filesystem/network sandbox isolation sub-boundary."),
    ("setting_sandbox_network_denied_domains", "constrained_by", "doc_sandbox_network_isolation", "Denied outbound domains are mounted on the existing network isolation boundary."),
    ("setting_sandbox_network_strict_allowlist", "constrained_by", "setting_sandbox_network_allow_managed_domains_only", "Strict allowlist policy attaches to the existing managed sandbox domain-lock setting anchor."),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_ids = {item["id"] for item in data["instances"]}
    existing_rel = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    instance_by_id = {item["id"]: item for item in data["instances"]}

    add_instances = [item for item in instances if item["id"] not in existing_ids]
    skipped_instances = len(instances) - len(add_instances)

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
