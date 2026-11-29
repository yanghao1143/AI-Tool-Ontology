#!/usr/bin/env python3
"""Phase 15 round 101: incremental changelog 2.1.329/330/331/332 env-var and
boundary entries, deduped against the on-disk JSON before merge.

Only facts traceable to the official changelog are recorded; internal source
structure, unreleased identifiers and speculative behavior are excluded.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
CHANGELOG = "https://code.claude.com/docs/en/changelog"

new_instances = [
    # --- Subagent delegation runaway caps -----------------------------------
    {
        "id": "env_subagent_per_session_spawn_cap",
        "class": "Capability",
        "label": "CLAUDE_CODE_MAX_SUBAGENTS_PER_SESSION 每会话子代理派生上限",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：每个会话可派生的子代理数量上限，默认 200，可用环境变量覆盖；用于阻止失控的递归派生循环；/clear 重置该预算。边界：只约束派生数量，不改变子代理权限、上下文隔离或模型可用性。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_MAX_SUBAGENTS_PER_SESSION", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "subagent-spawn-limit"},
    },
    # --- Retry watchdog / overload backoff caps -----------------------------
    {
        "id": "env_retry_watchdog_max_wait_ms",
        "class": "Capability",
        "label": "CLAUDE_CODE_RETRY_WATCHDOG_MAX_WAIT_MS 看门狗等待 429/529 上限",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：限制无人值守重试模式（CLAUDE_CODE_RETRY_WATCHDOG）为 429 与 529 容量错误等待的最长时间；避免看门狗在容量恢复前无限等待。边界：只约束等待时长，不改变重试次数、限额停止条件或 Fast Mode 回退规则。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_RETRY_WATCHDOG_MAX_WAIT_MS", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "retry-watchdog"},
    },
    {
        "id": "env_overloaded_retry_max_delay_ms",
        "class": "Capability",
        "label": "CLAUDE_CODE_OVERLOADED_RETRY_MAX_DELAY_MS 过载退避最大延迟",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：529 过载请求重试退避的最大延迟毫秒值；该上限由 64000 调整为 300000。边界：仅控制退避等待上界，不改变过载判定、重试次数或错误是否可重试。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_OVERLOADED_RETRY_MAX_DELAY_MS", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "retry-backoff"},
    },
    {
        "id": "env_overloaded_retry_base_delay_ms",
        "class": "Capability",
        "label": "CLAUDE_CODE_OVERLOADED_RETRY_BASE_DELAY_MS 过载退避基础延迟",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：设置 529 过载请求重试退避的基础延迟毫秒值，用于拉长退避起始等待。边界：只控制基础延迟，不改变退避倍率、最大延迟或可重试错误集合。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_OVERLOADED_RETRY_BASE_DELAY_MS", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "retry-backoff"},
    },
    # --- Workflow agent model selection -------------------------------------
    {
        "id": "env_workflow_subagent_model",
        "class": "Capability",
        "label": "CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL 统一 Workflow 代理模型",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：让每个 Workflow 代理运行在同一指定模型上，其他普通子代理保留各自模型。边界：只约束模型指派，不改变工具权限、上下文隔离或 Workflow 并发上限。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "workflow-agent-model"},
    },
    # --- Session / SDK lifecycle hints --------------------------------------
    {
        "id": "env_resume_hint_command",
        "class": "Session",
        "label": "CLAUDE_CODE_RESUME_HINT_COMMAND 退出提示自定义恢复命令",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：启动 Claude Code 的外部程序可设置该变量，使退出提示命名自身的恢复命令。边界：仅控制退出提示文本，不改变会话恢复机制、历史重放或权限继承。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_RESUME_HINT_COMMAND", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "session-resume"},
    },
    {
        "id": "env_exit_after_stop_delay",
        "class": "Session",
        "label": "CLAUDE_CODE_EXIT_AFTER_STOP_DELAY SDK 模式空闲退出延迟",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：在指定空闲时长后自动退出 SDK 模式，供自动化工作流与脚本使用。边界：只控制退出时机，不改变后台任务等待规则、会话持久化或工具结果语义。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_EXIT_AFTER_STOP_DELAY", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "sdk-lifecycle"},
    },
    # --- Plugin marketplace git timeout -------------------------------------
    {
        "id": "env_plugin_git_timeout_ms",
        "class": "Plugin",
        "label": "CLAUDE_CODE_PLUGIN_GIT_TIMEOUT_MS 插件市场 Git 超时",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：插件市场默认 Git 超时由 30 秒调整为 120 秒，可用该变量配置。边界：只约束市场仓库克隆/拉取超时，不改变插件安装范围、信任规则或市场清单结构。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_PLUGIN_GIT_TIMEOUT_MS", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "plugin-marketplace-git"},
    },
    # --- Shell / presentation env ------------------------------------------
    {
        "id": "env_shell_prefix",
        "class": "Capability",
        "label": "CLAUDE_CODE_SHELL_PREFIX Shell 命令包装前缀",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：用于包装 Claude 自身与用户提供的 Shell 命令；修复 MCP stdio 服务器在参数含空格或 Shell 元字符时收到损坏参数的问题。边界：只控制命令包装，不改变命令权限判定、沙箱隔离或工具结果。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_SHELL_PREFIX", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "shell-command"},
    },
    {
        "id": "env_hide_cwd",
        "class": "Surface",
        "label": "CLAUDE_CODE_HIDE_CWD 启动标识隐藏工作目录",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：隐藏启动 logo 中显示的工作目录。边界：仅控制启动界面展示，不改变会话工作目录、文件访问边界或权限规则。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_HIDE_CWD", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "presentation"},
    },
    # --- Gateway model discovery / fallback toggles --------------------------
    {
        "id": "env_enable_gateway_model_discovery",
        "class": "ModelService",
        "label": "CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY 网关模型发现开关",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：/model 选择器的网关 /v1/models 发现为 opt-in；开启后支持网关在发现条目上提供 description，缺描述的条目仍显示 “From gateway”。边界：只控制模型列表发现与展示，不改变模型可用性、认证或提供商策略。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "gateway-model-discovery"},
    },
    {
        "id": "env_disable_nonstreaming_fallback",
        "class": "Capability",
        "label": "CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK 关闭非流式兜底",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：流式请求失败时禁用非流式兜底请求。边界：只关闭降级通道，不改变流式重试次数、超时上限、工具结果或会话历史。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_DISABLE_NONSTREAMING_FALLBACK", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "streaming-fallback"},
    },
    {
        "id": "env_skip_fast_mode_org_check",
        "class": "ModelService",
        "label": "CLAUDE_CODE_SKIP_FAST_MODE_ORG_CHECK 跳过 Fast Mode 组织检查",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：修复带该变量启动的会话在 API 拒绝 Fast Mode 后每回合重复重发快速请求；拒绝结果保留并展示原因。边界：只记录 Fast Mode 拒绝后的行为，不改变组织策略、模型访问或回退速度。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_SKIP_FAST_MODE_ORG_CHECK", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "fast-mode"},
    },
    {
        "id": "env_use_gateway_regression",
        "class": "ModelService",
        "label": "CLAUDE_CODE_USE_GATEWAY 网关环境变量回归修复",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：修复 2.1.265 起影响 LLM 网关与代理部署的回归——该未公开环境变量此前仅在同时设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN 时生效，修复后恢复既有网关判定。边界：记录网关配置行为回归，不收录内部网关路由实现；变量本身为未公开配置。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_USE_GATEWAY", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "gateway-configuration"},
    },
    {
        "id": "env_cert_store_trust",
        "class": "SecurityBoundary",
        "label": "CLAUDE_CODE_CERT_STORE 证书信任来源（系统库 / 内置 CA）",
        "license_status": "configuration-documentation",
        "summary": "官方 changelog 2.1.329：默认信任操作系统 CA 证书库，使企业 TLS 代理无需额外配置；设为 bundled 仅使用内置 CA。VS Code 听写在 TLS 检查代理下也遵循该变量，不再只读取 settings.json 中的 NODE_EXTRA_CA_CERTS。边界：只约束证书信任来源，不绕过代理认证、不收录证书内部结构。",
        "sources": [CHANGELOG],
        "attributes": {"env": "CLAUDE_CODE_CERT_STORE", "origin": "official-changelog", "changelog_version": "2.1.329", "area": "tls-certificate-trust"},
    },
]

# (source_id, relation, target_id, channel_or_note)
new_relations = [
    ("env_subagent_per_session_spawn_cap", "integrates_with", "doc_subagent_concurrent_limit", "per-session spawn cap alongside concurrent limit"),
    ("env_subagent_per_session_spawn_cap", "integrates_with", "cap_subagents", "subagent delegation orchestration"),
    ("env_retry_watchdog_max_wait_ms", "integrates_with", "doc_error_retry_watchdog_unattended_capacity", "watchdog wait ceiling for 429/529"),
    ("env_overloaded_retry_max_delay_ms", "integrates_with", "doc_error_retry_watchdog_unattended_capacity", "529 backoff max delay"),
    ("env_overloaded_retry_base_delay_ms", "integrates_with", "doc_error_retry_watchdog_unattended_capacity", "529 backoff base delay"),
    ("env_workflow_subagent_model", "integrates_with", "doc_workflow_agent_model_selection_and_allowlist_substitution", "unified model for workflow agents"),
    ("env_resume_hint_command", "integrates_with", "session_compact", "session resume lifecycle hint"),
    ("env_exit_after_stop_delay", "integrates_with", "session_compact", "SDK idle exit lifecycle"),
    ("env_plugin_git_timeout_ms", "integrates_with", "plugin_marketplace", "marketplace git fetch timeout"),
    ("env_shell_prefix", "integrates_with", "tool_shell", "shell command wrapping prefix"),
    ("env_hide_cwd", "exposes", "tool_shell", "presentation-only cwd display toggle"),
    ("env_enable_gateway_model_discovery", "integrates_with", "doc_workflow_agent_model_selection_and_allowlist_substitution", "gateway model picker discovery"),
    ("env_disable_nonstreaming_fallback", "integrates_with", "fix_noninteractive_partial_response_retry", "disable non-streaming fallback channel"),
    ("env_skip_fast_mode_org_check", "integrates_with", "doc_workflow_agent_model_selection_and_allowlist_substitution", "fast-mode rejection no repeat resend"),
    ("env_use_gateway_regression", "integrates_with", "doc_workflow_agent_model_selection_and_allowlist_substitution", "gateway configuration regression fix"),
    ("env_cert_store_trust", "constrained_by", "boundary_permission_sandbox", "TLS certificate trust boundary"),
]


def main():
    prev = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    inst = {i["id"]: i for i in prev.get("instances", [])}
    rel = {(r["source_id"], r["relation"], r["target_id"]): r for r in prev.get("relations", [])}

    added_i, added_r = 0, 0
    for entry in new_instances:
        if entry["id"] in inst:
            continue
        # dedup by label too
        if any(e["label"] == entry["label"] for e in inst.values()):
            continue
        inst[entry["id"]] = entry
        added_i += 1

    for src, rln, tgt, note in new_relations:
        key = (src, rln, tgt)
        if key in rel:
            continue
        if src not in inst or tgt not in inst:
            raise SystemExit(f"dangling relation endpoint: {src} -> {tgt}")
        rel[key] = {
            "source_id": src,
            "relation": rln,
            "relation_label": rln.replace("_", " "),
            "target_id": tgt,
            "target_label": inst[tgt]["label"],
            "source_label": inst[src]["label"],
            "channel_or_note": note,
        }
        added_r += 1

    prev["instances"] = list(inst.values())
    prev["relations"] = list(rel.values())
    ONTOLOGY.write_text(json.dumps(prev, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(prev['instances'])} relations={len(prev['relations'])} boundaries={len(prev.get('boundaries', []))}")


if __name__ == "__main__":
    main()
