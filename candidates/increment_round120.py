#!/usr/bin/env python3
"""Round120 (phase10) incremental env-var concepts from official env-vars doc.

Re-reads disk latest JSON, dedupes by instance id / label / relation triple,
appends only missing official-doc-derived entries mounted to existing anchors.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
JSON_PATH = BASE / "claude_code_ontology.json"
SOURCE = "https://code.claude.com/docs/en/env-vars"

# (id, variable, label, summary, anchor, anchor-note)
ENTRIES = [
    ("env_anthropic_aws_workspace_id", "ANTHROPIC_AWS_WORKSPACE_ID",
     "ANTHROPIC_AWS_WORKSPACE_ID Claude Platform on AWS 工作区 ID",
     "官方 env-vars：Claude Platform on AWS 必需；每个请求以 anthropic-workspace-id 头发送。边界：仅 AWS 平台部署，不替代 Bedrock / Vertex / Foundry 认证变量。",
     "doc_provider_authentication_switch_env_vars", "第三方提供商认证切换环境变量分组"),
    ("env_bedrock_mantle_base_url", "ANTHROPIC_BEDROCK_MANTLE_BASE_URL",
     "ANTHROPIC_BEDROCK_MANTLE_BASE_URL Bedrock Mantle 端点覆盖",
     "官方 env-vars：覆盖 Amazon Bedrock Mantle 端点 URL；挂 Mantle 上游提供商分组。边界：仅覆盖 Mantle 端点，不改变凭证与区域解析。",
     "provider_mantle", "Mantle 上游提供商分组"),
    ("env_foundry_resource", "ANTHROPIC_FOUNDRY_RESOURCE",
     "ANTHROPIC_FOUNDRY_RESOURCE Microsoft Foundry 资源名",
     "官方 env-vars：Microsoft Foundry 资源名（例如 my-resource）；Claude Code 拒绝 URL 或主机名；未设 ANTHROPIC_FOUNDRY_BASE_URL 时必需。",
     "env_foundry_credential_endpoint", "Foundry 认证与端点环境变量分组"),
    ("env_gcp_managed_location", "ANTHROPIC_GOOGLE_CLOUD_LOCATION",
     "ANTHROPIC_GOOGLE_CLOUD_LOCATION Google Cloud 位置",
     "官方 env-vars：Claude Models on Google Cloud（Anthropic managed）请求 URL 中的 Google Cloud 位置；默认 global。",
     "env_google_cloud_workspace", "Google Cloud Anthropic Managed 工作区环境变量分组"),
    ("env_gcp_managed_project", "ANTHROPIC_GOOGLE_CLOUD_PROJECT",
     "ANTHROPIC_GOOGLE_CLOUD_PROJECT Google Cloud 项目 ID",
     "官方 env-vars：Claude Models on Google Cloud（Anthropic managed）的 Google Cloud 项目 ID。",
     "env_google_cloud_workspace", "Google Cloud Anthropic Managed 工作区环境变量分组"),
    ("env_gcp_managed_workspace_id", "ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID",
     "ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID Google Cloud 工作区 ID",
     "官方 env-vars：Claude Models on Google Cloud 工作区 ID；v2.1.307+ 且已设 ANTHROPIC_GOOGLE_CLOUD_BASE_URL 时可免。",
     "env_google_cloud_workspace", "Google Cloud Anthropic Managed 工作区环境变量分组"),
    ("env_vertex_project_id", "ANTHROPIC_VERTEX_PROJECT_ID",
     "ANTHROPIC_VERTEX_PROJECT_ID Agent Platform GCP 项目 ID",
     "官方 env-vars：Google Cloud Agent Platform 请求寻址的 GCP 项目 ID；挂 Vertex / Agent Platform 认证分组。",
     "doc_provider_authentication_switch_env_vars", "第三方提供商认证切换环境变量分组"),
    ("env_disable_autoupdater", "DISABLE_AUTOUPDATER",
     "DISABLE_AUTOUPDATER 关闭后台自动更新开关",
     "官方 env-vars：置 1 关闭后台自动更新；手动 claude update 仍可用；要阻断整块更新使用 DISABLE_UPDATES。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_disable_compact", "DISABLE_COMPACT",
     "DISABLE_COMPACT 关闭全部压缩开关",
     "官方 env-vars：置 1 关闭全部压缩，含 /compact 命令与 rewind 菜单的 summarize 选项。边界：关闭的是压缩行为，不删除既有会话记录。",
     "setting_auto_compact_enabled", "自动压缩设置分组"),
    ("env_disable_cost_warnings", "DISABLE_COST_WARNINGS",
     "DISABLE_COST_WARNINGS 关闭费用警告开关",
     "官方 env-vars：置 1 关闭费用警告消息。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_disable_extra_usage_command", "DISABLE_EXTRA_USAGE_COMMAND",
     "DISABLE_EXTRA_USAGE_COMMAND 隐藏 /usage-credits 命令",
     "官方 env-vars：置 1 隐藏 /usage-credits 命令（超出速率限制后购买额外用量的入口）。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_disable_growthbook", "DISABLE_GROWTHBOOK",
     "DISABLE_GROWTHBOOK 关闭 GrowthBook feature-flag 拉取（legacy 名称）",
     "官方 env-vars：置 1 关闭 feature-flag 拉取（v2.1.124+）；已被 CLAUDE_CODE_DISABLE_FEATURE_FLAGS（v2.1.319+）取代；旧名在 v2.1.318 及更早机器上仍可读。",
     "env_disable_feature_flags", "feature-flag 开关分组"),
    ("env_disable_installation_checks", "DISABLE_INSTALLATION_CHECKS",
     "DISABLE_INSTALLATION_CHECKS 关闭安装警告检查",
     "官方 env-vars：置 1 关闭安装警告；仅在手动管理安装位置时使用，可能掩盖标准安装问题。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_disable_install_github_app_command", "DISABLE_INSTALL_GITHUB_APP_COMMAND",
     "DISABLE_INSTALL_GITHUB_APP_COMMAND 隐藏 /install-github-app 命令",
     "官方 env-vars：置 1 隐藏 /install-github-app 命令；第三方提供商（Bedrock、Agent Platform、Foundry）下本就隐藏。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_disable_interleaved_thinking", "DISABLE_INTERLEAVED_THINKING",
     "DISABLE_INTERLEAVED_THINKING 关闭 interleaved-thinking beta 头",
     "官方 env-vars：置 1 不发送 interleaved-thinking beta 头；用于不支持 interleaved thinking 的 LLM 网关或提供商。",
     "feat_third_party_provider", "第三方模型提供商接入分组"),
    ("env_disable_login_command", "DISABLE_LOGIN_COMMAND",
     "DISABLE_LOGIN_COMMAND 隐藏 /login 命令",
     "官方 env-vars：置 1 隐藏 /login；认证由 API key 或 apiKeyHelper 外部处理时使用。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_disable_logout_command", "DISABLE_LOGOUT_COMMAND",
     "DISABLE_LOGOUT_COMMAND 隐藏 /logout 命令",
     "官方 env-vars：置 1 隐藏 /logout 命令。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_disable_prompt_caching_fable", "DISABLE_PROMPT_CACHING_FABLE",
     "DISABLE_PROMPT_CACHING_FABLE 关闭 Fable 模型提示缓存",
     "官方 env-vars：置 1 关闭 Fable 模型提示缓存；挂按模型别名关闭提示缓存的环境变量分组。",
     "doc_cache_disable_model_alias_environment_variables", "按模型别名关闭提示缓存环境变量分组"),
    ("env_disable_prompt_caching_opus", "DISABLE_PROMPT_CACHING_OPUS",
     "DISABLE_PROMPT_CACHING_OPUS 关闭默认 Opus 提示缓存",
     "官方 env-vars：置 1 关闭默认 Opus 模型提示缓存。",
     "doc_cache_disable_model_alias_environment_variables", "按模型别名关闭提示缓存环境变量分组"),
    ("env_disable_prompt_caching_sonnet", "DISABLE_PROMPT_CACHING_SONNET",
     "DISABLE_PROMPT_CACHING_SONNET 关闭默认 Sonnet 提示缓存",
     "官方 env-vars：置 1 关闭默认 Sonnet 模型提示缓存。",
     "doc_cache_disable_model_alias_environment_variables", "按模型别名关闭提示缓存环境变量分组"),
    ("env_disable_updates", "DISABLE_UPDATES",
     "DISABLE_UPDATES 阻断全部更新开关",
     "官方 env-vars：置 1 阻断全部更新，含手动 claude update 与 claude install；比 DISABLE_AUTOUPDATER 更严格；自有渠道分发、用户不应自更新时使用。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组；更新策略上比 DISABLE_AUTOUPDATER 更严格"),
    ("env_disable_upgrade_command", "DISABLE_UPGRADE_COMMAND",
     "DISABLE_UPGRADE_COMMAND 隐藏 /upgrade 命令",
     "官方 env-vars：置 1 隐藏 /upgrade 命令。",
     "env_disable_feedback_command", "命令与反馈可见性开关分组"),
    ("env_otel_attribute_value_length_limit", "OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT",
     "OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT 系列 OTel 属性值长度上限",
     "官方 env-vars：标准 OpenTelemetry SDK 属性值长度上限；Claude Code 内容型遥测属性取本变量与 CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH 的较小值；OTEL_LOGRECORD_ATTRIBUTE_VALUE_LENGTH_LIMIT、OTEL_SPAN_ATTRIBUTE_VALUE_LENGTH_LIMIT 变体同读法，所有信号取已设最小值；v2.1.214+。",
     "env_otel_content_max_length", "OTel 内容长度边界分组"),
]


def main():
    o = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    existing_ids = {i["id"] for i in o["instances"]}
    existing_labels = {i["label"] for i in o["instances"]}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in o["relations"]}
    anchor_ids = {i["id"] for i in o["instances"]}

    added_inst, added_rel = [], []
    for eid, var, label, summary, anchor, note in ENTRIES:
        if eid in existing_ids or label in existing_labels:
            continue
        if anchor not in anchor_ids:
            raise SystemExit(f"missing anchor {anchor} for {eid}")
        inst = {
            "id": eid,
            "class": "Capability",
            "label": label,
            "license_status": "official-doc-derived",
            "summary": summary,
            "sources": [SOURCE],
            "attributes": {
                "concept": label,
                "variable": var,
                "area": "cli-environment-configuration",
            },
        }
        triple = (eid, "integrates_with", anchor)
        o["instances"].append(inst)
        existing_ids.add(eid)
        existing_labels.add(label)
        added_inst.append(eid)
        if triple not in existing_triples:
            anchor_label = next(i["label"] for i in o["instances"] if i["id"] == anchor)
            o["relations"].append({
                "source_id": eid,
                "relation": "integrates_with",
                "target_id": anchor,
                "source_label": label,
                "target_label": anchor_label,
                "relation_label": "integrates with",
                "channel_or_note": f"官方 env-vars 文档；{note}",
            })
            existing_triples.add(triple)
            added_rel.append(triple)

    JSON_PATH.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances: {len(added_inst)}")
    print(f"added relations: {len(added_rel)}")
    print("instances total:", len(o["instances"]), "relations total:", len(o["relations"]))
    for i in added_inst:
        print(" +", i)


if __name__ == "__main__":
    main()
