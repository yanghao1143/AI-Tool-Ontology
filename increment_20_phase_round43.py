#!/usr/bin/env python3
"""Phase 20 round 43: add verified official-doc ABox entries after disk dedup."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

DOC_BASE = "https://code.claude.com/docs/en"
SOURCES = {
    "auto_mode": [f"{DOC_BASE}/auto-mode-config"],
    "dependencies": [f"{DOC_BASE}/dependencies"],
    "manifest": [f"{DOC_BASE}/manifest-reference"],
    "marketplace": [f"{DOC_BASE}/marketplace-reference"],
    "worktrees": [f"{DOC_BASE}/worktrees"],
    "components": [f"{DOC_BASE}/components"],
    "self_hosted_identity": [f"{DOC_BASE}/self-hosted-environments-identity"],
    "self_hosted_testing": [f"{DOC_BASE}/self-hosted-environments-testing"],
    "checkpointing": [f"{DOC_BASE}/checkpointing"],
    "streaming": [f"{DOC_BASE}/streaming-output"],
    "gateway": [f"{DOC_BASE}/llm-gateway-protocol"],
    "managed_settings": [f"{DOC_BASE}/server-managed-settings"],
    "hooks": [f"{DOC_BASE}/hooks"],
}

instances = [
    {
        "id": "doc_auto_mode_setup_command_drafts_environment",
        "class": "Capability",
        "label": "/auto-mode-setup drafts autoMode.environment entries from project and recent sessions",
        "license_status": "official-public-docs-derived",
        "summary": "内置 /auto-mode-setup 命令读取项目与近期会话，草拟 autoMode.environment 条目及必要规则条目；接受草稿后写入用户 settings.json。该命令是内置命令而非 bundled skill。",
        "sources": SOURCES["auto_mode"],
        "attributes": {"availability": "Pro, Max, Ultra, Team, Enterprise and Claude Console API key; version thresholds listed in official docs."},
    },
    {
        "id": "doc_auto_mode_trusted_infrastructure_boundary_slots",
        "class": "SecurityBoundary",
        "label": "autoMode.environment trusted infrastructure slots define the classifier's internal/external boundary",
        "license_status": "official-public-docs-derived",
        "summary": "可信仓库、源码控制、内部域名、云桶、内部服务与包仓库等信任槽告诉分类器哪些目的地属于内部边界；未列入目的地视为潜在外泄目标。仓库私有性只约束机密材料，不清除密钥或敏感数据。",
        "sources": SOURCES["auto_mode"],
    },
    {
        "id": "doc_plugin_dependency_cross_marketplace_allowlist_boundary",
        "class": "PermissionBoundary",
        "label": "Plugin dependency cross-marketplace install requires explicit allowlist or already-enabled match",
        "license_status": "official-public-docs-derived",
        "summary": "默认不从依赖声明插件所在市场之外安装依赖；只有用户已在同作用域启用匹配依赖，或 allowCrossMarketplaceDependenciesOn 包含目标市场时才放行，避免静默安装未经评审来源。",
        "sources": SOURCES["dependencies"],
    },
    {
        "id": "doc_plugin_manifest_unrecognized_field_strip_or_reject",
        "class": "IntegrationArtifact",
        "label": "Plugin manifest unrecognized top-level fields are stripped; nested unrecognized keys are rejected",
        "license_status": "official-public-docs-derived",
        "summary": "顶层未识别键会被剥离且插件可加载，validate 给出警告；userConfig 选项、channels、lspServers 或 monitors 条目内的未识别键直接拒绝。",
        "sources": SOURCES["manifest"],
    },
    {
        "id": "doc_marketplace_reserved_names_and_spelling_boundary",
        "class": "SecurityBoundary",
        "label": "Reserved marketplace names, placeholder source names and claudeai- prefix guard impersonation",
        "license_status": "official-public-docs-derived",
        "summary": "官方/社区市场保留名、目录名、inline/builtin/skills-dir/synced 等来源占位名受保留规则约束；仅标点差异的近似拼写同样被拒绝，claudeai- 前缀留给 claude.ai 托管市场。",
        "sources": SOURCES["marketplace"],
    },
    {
        "id": "doc_worktree_isolated_subagent_per_agent_checkout",
        "class": "Session",
        "label": "Subagent worktree isolation: isolation: worktree gives each parallel agent its own checkout",
        "license_status": "official-public-docs-derived",
        "summary": "子代理可在独立 worktree 中运行以避免并行编辑冲突；自定义子代理可用 frontmatter isolation: worktree 固化。完成后若有变更文件、未跟踪文件或新提交则保留 worktree，否则可清理。",
        "sources": SOURCES["worktrees"],
        "attributes": {"note": "Instruction files come from the main conversation; default-location worktree root CLAUDE.md/rules are not inherited at the worktree root."},
    },
    {
        "id": "doc_plugin_theme_and_output_style_components",
        "class": "PluginSkill",
        "label": "Plugin themes and output styles: themes/<slug>.json plus output-styles/<name>.md",
        "license_status": "official-public-docs-derived",
        "summary": "插件可包含界面颜色主题与输出风格；两者与用户自有条目出现在同一选择器。清单键可替代目录扫描，插件主题只读，用户在主题选择器中编辑会保存为个人副本。",
        "sources": SOURCES["components"],
    },
    {
        "id": "doc_self_hosted_act_delegation_chain_identity",
        "class": "SecurityBoundary",
        "label": "Self-hosted session token act chain records creator, runner, environment and secret-creator delegation",
        "license_status": "official-public-docs-derived",
        "summary": "act claim 记录从创建会话的用户或服务身份到环境及注册 Runner 所用环境密钥创建者的委托路径；外层 actor 的 act.sub 直接标识创建者，服务身份创建的会话使用 agent: 主体。",
        "sources": SOURCES["self_hosted_identity"],
    },
    {
        "id": "doc_self_hosted_derived_credentials_session_scope_boundary",
        "class": "PermissionBoundary",
        "label": "Derived self-hosted credentials are scoped to one coding session, lifetime and audit trail",
        "license_status": "official-public-docs-derived",
        "summary": "服务把会话令牌换成内部凭证时，应按单个编码会话可达范围授权，而不是创建者全部权限；限制凭证生命周期到令牌 exp 或更短，并把 ccr:session_id、jti 与创建者身份一并审计。",
        "sources": SOURCES["self_hosted_identity"],
    },
    {
        "id": "doc_self_hosted_e2e_capture_hook_test_runner",
        "class": "CIIntegration",
        "label": "Self-hosted E2E capture hook on test runner writes final assistant reply for driver",
        "license_status": "official-public-docs-derived",
        "summary": "测试 Runner 安装停止钩子，把每回合最终助手回复写入 E2E_REPLY_DIR 下按 session_id 命名的文本文件，供同机测试驱动读取；仅在驱动监听时生效，失败不阻断回合，且只应安装在测试 Runner。",
        "sources": SOURCES["self_hosted_testing"],
    },
    {
        "id": "doc_stream_cut_missing_delta_and_stop_boundary",
        "class": "SecurityBoundary",
        "label": "Cut-off streaming response may omit final deltas and content-block stop before message stop",
        "license_status": "official-public-docs-derived",
        "summary": "连接截断的流式响应可能缺少增量与结束标记；读取流式 UI 不能假定 message_stop 前所有内容块停止和消息增量都完整到达，需把截断作为协议边界处理。",
        "sources": SOURCES["streaming"],
    },
    {
        "id": "doc_gateway_hint_request_class_and_agent_type_headers",
        "class": "Protocol",
        "label": "Gateway hint headers carry request class, subagent type, compaction and cache-drop facts",
        "license_status": "official-public-docs-derived",
        "summary": "Claude Code 可向网关/路由器发送每请求路由提示：请求类别、子代理类型、压缩触发原因、压缩后首个主会话请求的上下文已弃用事实；提示头从指定版本起发送，便于调度、缓存与归因。",
        "sources": SOURCES["gateway"],
    },
    {
        "id": "doc_managed_settings_group_rank_catch_all_boundary",
        "class": "PermissionBoundary",
        "label": "Server-managed group configurations rank highest match; catch-all covers unmatched members",
        "license_status": "official-public-docs-derived",
        "summary": "Enterprise 组配置按成员命中的最高排名组生效；未命中任何组配置的成员使用 catch-all。组配置之间、与组织级配置不合并，每个配置必须自带该组所需全部限制。",
        "sources": SOURCES["managed_settings"],
    },
    {
        "id": "doc_hook_locations_settings_project_plugin_and_skill_scope",
        "class": "HookEvent",
        "label": "Hook configuration locations span settings files, plugins and skill/subagent frontmatter",
        "license_status": "official-public-docs-derived",
        "summary": "Hooks 在 JSON 设置文件中定义；插件与技能/子代理 frontmatter 也可按同一格式声明。云端会话不读取本地用户设置；自托管环境运行操作员播种的 Runner 主机钩子及受管设置文件中的钩子。",
        "sources": SOURCES["hooks"],
    },
]

relations = [
    ("doc_auto_mode_setup_command_drafts_environment", "integrates_with", "cli_cmd_auto_mode_defaults", "Setup command mounts on the existing auto-mode configuration command anchor."),
    ("doc_auto_mode_trusted_infrastructure_boundary_slots", "constrained_by", "cli_cmd_auto_mode_defaults", "Trusted slots define the external boundary constrained by auto-mode classifier policy."),
    ("doc_plugin_dependency_cross_marketplace_allowlist_boundary", "depends_on", "feat_plugin_optional_dependencies", "Cross-marketplace dependency rule attaches to the existing plugin dependency declaration anchor."),
    ("doc_plugin_manifest_unrecognized_field_strip_or_reject", "depends_on", "plugin_manifest", "Manifest field handling is mounted on the existing plugin manifest anchor."),
    ("doc_marketplace_reserved_names_and_spelling_boundary", "constrained_by", "doc_marketplace_manifest_entry_name_source_description", "Reserved-name guard constrains marketplace entries and source identifiers."),
    ("doc_worktree_isolated_subagent_per_agent_checkout", "integrates_with", "doc_worktree_fresh_checkout_environment_setup", "Subagent worktree checkout attaches to the existing worktree environment anchor."),
    ("doc_plugin_theme_and_output_style_components", "bundles", "doc_plugin_component_supported_component_type_set", "Theme/output-style entries are component types under the existing supported-component set."),
    ("doc_self_hosted_act_delegation_chain_identity", "constrained_by", "doc_managed_settings_owner_access_control", "Identity delegation chain is mounted on the existing organization/self-hosted identity boundary group."),
    ("doc_self_hosted_derived_credentials_session_scope_boundary", "constrained_by", "doc_managed_settings_owner_access_control", "Session-scoped derived-credential boundary attaches to the self-hosted identity access-control anchor."),
    ("doc_self_hosted_e2e_capture_hook_test_runner", "integrates_with", "claude_code_action", "E2E capture hook belongs with the existing CI/test integration anchor."),
    ("doc_stream_cut_missing_delta_and_stop_boundary", "constrained_by", "fix_mcp_sse_stream_reconnect_tool_hang", "Stream-cut protocol boundary attaches to the existing disconnected-stream reliability anchor."),
    ("doc_gateway_hint_request_class_and_agent_type_headers", "connects_via", "gateway_hint_headers", "Request-class and agent-type facts are mounted on the existing gateway hint-header protocol anchor."),
    ("doc_managed_settings_group_rank_catch_all_boundary", "constrained_by", "doc_managed_settings_fetch_cache_expiry_and_withheld_env", "Group ranking and catch-all rule attach to the existing managed-settings delivery boundary."),
    ("doc_hook_locations_settings_project_plugin_and_skill_scope", "integrates_with", "hook_matcher_group", "Hook locations are mounted on the existing hook event/matcher configuration group."),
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
