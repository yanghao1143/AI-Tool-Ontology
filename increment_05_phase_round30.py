#!/usr/bin/env python3
"""05-minute phase round 30: add verified uncovered official documentation entries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_COMPONENTS = "https://code.claude.com/docs/en/plugins/components.md"
DOC_RELEVANCE = "https://code.claude.com/docs/en/plugins/relevance.md"
DOC_HOST_MARKETPLACE = "https://code.claude.com/docs/en/plugins/host-marketplace.md"
DOC_DEEP_LINKS = "https://code.claude.com/docs/en/deep-links.md"
DOC_SHARE_SESSIONS = "https://code.claude.com/docs/en/share-sessions.md"
DOC_SANDBOX_ENV = "https://code.claude.com/docs/en/sandbox-environments.md"
DOC_LAUNCHER = "https://code.claude.com/docs/en/corporate-launcher.md"
DOC_DATA_USAGE = "https://code.claude.com/docs/en/data-usage.md"
DOC_MONITORING = "https://code.claude.com/docs/en/monitoring-usage.md"

NEW = [
    {
        "id": "doc_plugin_component_default_folder_manifest_key_label",
        "class": "PluginSkill",
        "label": "Plugin component default folder, optional manifest key and visible name",
        "summary": "官方插件组件文档：每个组件有默认目录；.claude-plugin/plugin.json 的可选清单键可替换或补充该目录；组件还有用户可见名称。新增组件后需在运行会话执行 /reload-plugins 或开新会话加载；`claude plugin validate .` 可在加载前检查文件。",
        "sources": [DOC_COMPONENTS],
        "anchor": "plugin_manifest",
        "relation": "integrates_with",
        "note": "组件目录与清单键映射挂在既有插件清单锚点下；加载校验命令来自官方组件文档。",
        "attributes": {"loading_command": "/reload-plugins", "validate_command": "claude plugin validate ."},
    },
    {
        "id": "doc_plugin_component_supported_component_type_set",
        "class": "Plugin",
        "label": "Plugin supported components: skills, commands, agents, hooks, MCP/LSP, executables, themes, channels, monitors",
        "summary": "官方组件文档列出可加入插件的组件类型：skills、commands、agents、hooks、MCP servers、LSP servers、executables、themes/output styles、channels 与 monitors；没有任何组件是必填项，插件无清单也可加载。",
        "sources": [DOC_COMPONENTS],
        "anchor": "plugin_manifest",
        "relation": "integrates_with",
        "note": "组件类型全集挂在既有插件清单锚点下；类型清单与可选性来自官方页面。",
        "attributes": {
            "components": [
                "skills", "commands", "agents", "hooks", "MCP servers", "LSP servers",
                "executables", "themes and output styles", "channels", "monitors",
            ]
        },
    },
    {
        "id": "doc_plugin_relevance_topic_session_signals_local_match",
        "class": "Capability",
        "label": "Plugin relevance topic and local session signals: cwd, CLI, hosts, filesRead, manifestDeps",
        "summary": "官方插件推荐文档：marketplace.json 条目可声明 relevance.topic 与 relevance.signals；信号包含 cwd 目录、已运行命令 cli、Bash URL 主机 hosts、已读文件 filesRead 以及清单依赖 manifestDeps。匹配在用户本机完成，不向 Anthropic 或市场运营方上报匹配信号或其值；信号匹配后只提示安装，始终由用户确认。",
        "sources": [DOC_RELEVANCE],
        "anchor": "setting_plugin_suggestion_marketplaces",
        "relation": "integrates_with",
        "note": "相关性信号与本地匹配边界挂在既有插件建议市场设置锚点下；不上报匹配值来自官方文档。",
        "attributes": {"signals": ["cwd", "cli", "hosts", "filesRead", "manifestDeps"], "network_match": False},
    },
    {
        "id": "doc_plugin_relevance_marketplace_managed_source_allowlist",
        "class": "SecurityBoundary",
        "label": "Plugin suggestions remain hidden until managed settings allowlist the registered marketplace source",
        "summary": "官方推荐文档：即使 marketplace.json 声明了 relevance，终端用户在管理员通过托管设置允许该市场前看不到建议；市场还必须在 extraKnownMarketplaces 或 strictKnownMarketplaces 中注册来源。来源检查阻止无关市场以被允许的名称注册后跨组织推荐插件。",
        "sources": [DOC_RELEVANCE],
        "anchor": "setting_plugin_suggestion_marketplaces",
        "relation": "constrained_by",
        "note": "市场允许名单与来源注册边界挂在既有插件建议设置锚点下；防冒用规则来自官方页面。",
        "attributes": {"managed_settings": ["pluginSuggestionMarketplaces", "extraKnownMarketplaces", "strictKnownMarketplaces"]},
    },
    {
        "id": "doc_marketplace_host_source_git_url_json_directory",
        "class": "IntegrationArtifact",
        "label": "Plugin marketplace sources: GitHub repo, Git host URL, hosted marketplace.json or shared directory",
        "summary": "官方市场托管文档：市场可托管为 GitHub 仓库、GitLab/Bitbucket/GitHub Enterprise Server 的 Git URL、HTTPS 托管的 marketplace.json URL，或共享文件系统目录。GitHub 源与私有仓库需要 git 及对应访问；URL 市场需要 HTTPS 访问；目录源只需路径读权限。",
        "sources": [DOC_HOST_MARKETPLACE],
        "anchor": "plugin_marketplace",
        "relation": "integrates_with",
        "note": "市场来源类型与访问前提挂在既有市场仓库锚点下；分类来自官方托管文档。",
        "attributes": {"sources": ["GitHub repository", "Git host URL", "hosted marketplace.json", "shared filesystem directory"]},
    },
    {
        "id": "doc_marketplace_host_size_timeout_redirect_security_boundary",
        "class": "SecurityBoundary",
        "label": "Hosted marketplace download limits: marketplace.json size/time, archive size/time, HTTPS redirect host restrictions",
        "summary": "官方托管文档：URL 市场的 marketplace.json 上限 5 MiB、服务器 10 秒内响应；archive 插件 zip 上限 256 MiB、120 秒响应、最多五次重定向。重定向必须使用 HTTPS，不能指向 loopback、link-local 或云元数据主机。",
        "sources": [DOC_HOST_MARKETPLACE],
        "anchor": "plugin_marketplace",
        "relation": "constrained_by",
        "note": "下载体积、超时与重定向边界挂在既有市场锚点下；数值与主机限制来自官方页面。",
        "attributes": {
            "marketplace_json": {"size_mib": 5, "response_seconds": 10},
            "archive_zip": {"size_mib": 256, "response_seconds": 120, "max_redirects": 5},
            "redirect": {"scheme": "https", "blocked_hosts": ["loopback", "link-local", "cloud metadata host"]},
        },
    },
    {
        "id": "doc_deep_link_open_parameters_prompt_inert_until_enter",
        "class": "Surface",
        "label": "claude-cli://open deep link parameters: q prompt, cwd path, repo slug; prompt is inert until Enter",
        "summary": "官方深链文档：`claude-cli://open` 可带 q 预填提示（URL 编码、最多 5000 字符）、cwd 绝对路径或 repo 的 GitHub owner/name slug；同时传 cwd 与 repo 时 cwd 优先。链接只选择目录并填充提示，在用户阅读并按 Enter 前不会把任何内容发给模型；不可信页面链接的提示仍保持惰性。",
        "sources": [DOC_DEEP_LINKS],
        "anchor": "setting_deep_link_registration_disabled",
        "relation": "integrates_with",
        "note": "深链参数与惰性提示边界挂在既有深链注册开关锚点下；cwd 优先规则来自官方页面。",
        "attributes": {"scheme": "claude-cli://open", "q_max_characters": 5000, "cwd_precedence": True},
    },
    {
        "id": "doc_deep_link_os_handler_registration_platform_terminal",
        "class": "SecurityBoundary",
        "label": "Deep link OS handler registers after interactive session or trusted agent-view launch; user-level platform locations and terminal selection",
        "summary": "官方深链文档：macOS、Linux、Windows 上，只有在交互式 claude 会话发送消息、或在受信任目录以 agent view 启动后才注册 `claude-cli://` 处理程序。注册写入用户级位置；启动后由检测到的终端模拟器承载。disableDeepLinkRegistration 只覆盖 claude-cli:// 链接，不删除已注册处理程序。",
        "sources": [DOC_DEEP_LINKS],
        "anchor": "setting_deep_link_registration_disabled",
        "relation": "constrained_by",
        "note": "注册触发、用户级位置与开关覆盖边界挂在既有深链锚点下；平台行为来自官方文档。",
        "attributes": {"registration_scope": "user-level", "setting_scope": "claude-cli:// links only"},
    },
    {
        "id": "doc_shared_session_recipient_visible_content_nonrealtime_boundary",
        "class": "SecurityBoundary",
        "label": "Shared session recipients see messages, tool results, credentials, repository, connector and web content; view is not realtime",
        "summary": "官方共享会话文档：接收者可见当前会话对话、Claude 工具调用及结果，包括提示词与图片、附加文件名、回复与思考、读写编辑的文件内容、命令输出、消息/文件/输出中出现的密钥或令牌、其他仓库搜索结果、连接器返回、网页内容与截图，以及连接器、skills 和插件名称描述。接收者视图不会实时更新；重载或重开链接后才能看到共享之后新增的消息。",
        "sources": [DOC_SHARE_SESSIONS],
        "anchor": "doc_remote_control_local_vs_cloud_session_runtime_boundary",
        "relation": "constrained_by",
        "note": "共享可见内容与非实时边界挂在既有本地/云端运行边界锚点下；可见类别来自官方共享文档。",
        "attributes": {"realtime": False},
    },
    {
        "id": "doc_shared_session_plan_visibility_repo_access_unshareable_boundary",
        "class": "PermissionBoundary",
        "label": "Shared session visibility, repository-access option, unshareable uploaded/non-GitHub sessions and stop-sharing rule",
        "summary": "官方共享文档：Enterprise/Team 提供 Private 与 Team；Max/Ultra/Pro 提供 Private 与 Public。云端会话接收者是否可打开还受私有仓库访问权限约束；上传代码或非 GitHub Git 主机会话不可共享。停止共享需把可见性改回 Private；归档、关闭 Remote Control、退出组织等动作本身不会让 Team 共享链接失效。",
        "sources": [DOC_SHARE_SESSIONS],
        "anchor": "doc_remote_control_local_vs_cloud_session_runtime_boundary",
        "relation": "constrained_by",
        "note": "共享可见性、仓库访问与不可共享会话边界挂在既有运行边界锚点下；停止共享规则来自官方页面。",
        "attributes": {
            "team_enterprise_visibility": ["Private", "Team"],
            "consumer_visibility": ["Private", "Public"],
            "stop_rule": "Set visibility back to Private",
        },
    },
    {
        "id": "doc_sandbox_approach_scope_docker_effort_comparison",
        "class": "SecurityBoundary",
        "label": "Sandbox approach comparison: Bash/Monitor child processes, runtime, dev container, custom container, VM and cloud session isolation scope",
        "summary": "官方沙箱环境文档：内置 Bash 工具隔离 Bash、PowerShell 与 Monitor 命令及其子进程；沙箱运行时、开发容器、自定义容器与 VM 把整个 Claude Code 进程纳入边界，文件工具、MCP 服务器和 hooks 也受约束；云会话默认在 Anthropic 托管 VM 中运行。各方案按隔离对象、是否需要 Docker与配置 effort 比较；沙箱只降低突破影响，不消除网络外泄或可写目录修改风险。",
        "sources": [DOC_SANDBOX_ENV],
        "anchor": "doc_sandbox_runtime_package",
        "relation": "constrained_by",
        "note": "沙箱方案隔离范围与比较维度挂在既有运行时包锚点下；风险限制来自官方环境文档。",
        "attributes": {"approaches": ["Sandboxed Bash tool", "Sandbox runtime", "Dev container", "Custom container", "Virtual machine", "Cloud session"]},
    },
    {
        "id": "doc_sandbox_runtime_denied_config_paths_launch_scan_boundary",
        "class": "SecurityBoundary",
        "label": "Sandbox runtime denies configuration paths; denyWrite precedes allowWrite; Linux/WSL2 launch-time deny list does not cover later-created nested copies",
        "summary": "官方运行时文档：运行时默认拒绝高风险配置写入；denyWrite 优先于 allowWrite。项目根目录拒绝 .git/hooks、.git/config（除非 filesystem.allowGitConfig 开启）、.mcp.json、.claude/commands、.claude/agents 与 shell 启动文件。Linux/WSL2 的拒绝列表在启动时构建，可靠覆盖项目根，尽力扫描当时存在的嵌套副本，不覆盖会话之后新建的 git init、clone 或脚手架副本。",
        "sources": [DOC_SANDBOX_ENV],
        "anchor": "doc_sandbox_runtime_package",
        "relation": "constrained_by",
        "note": "运行时拒绝路径、写入优先级与启动扫描范围边界挂在既有运行时包锚点下；平台差异来自官方文档。",
        "attributes": {"deny_write_precedence": True, "linux_wsl2_deny_list": "built at launch; later-created nested copies are not covered"},
    },
    {
        "id": "doc_process_wrapper_covered_processes_excluded_windows_boundary",
        "class": "SecurityBoundary",
        "label": "Process wrapper covers background service, agent-view, respawns, Remote Control and teammate panes; excluded processes and Windows unwrapped boundary",
        "summary": "官方企业启动器文档：CLAUDE_CODE_PROCESS_WRAPPER 包裹后台服务、agent view 会话与热备会话、更新或崩溃后的重启、更新完成的自重启、Remote Control 会话以及 Agent Teams 的 tmux/iTerm2 队友分屏。用户自行在终端启动的会话、claude-cli:// 深链会话、--worktree 配合 --tmux 的重启、Chrome native-messaging host 不经过包装器。Windows 因缺少 exec 契约忽略该变量，进程保持未包装。",
        "sources": [DOC_LAUNCHER],
        "anchor": "env_process_wrapper_corporate_launcher",
        "relation": "constrained_by",
        "note": "包装覆盖范围、排除进程与 Windows 边界挂在既有包装器环境变量锚点下；进程分类来自官方启动器文档。",
        "attributes": {"windows_behavior": "variable ignored; processes start unwrapped"},
    },
    {
        "id": "doc_process_wrapper_exec_contract_argv_env_working_directory_stdin",
        "class": "IntegrationArtifact",
        "label": "Corporate launcher contract: exec \"$@\", preserve argv and inherited environment, unchanged working directory, absolute helper paths, no stdin read",
        "summary": "官方启动器契约：脚本必须以 `exec \"$@\"` 结束；不得重排、吸收或新增 Claude Code 参数；继承环境变量必须透传，可添加注入变量；约三秒内到达 exec；需容忍嵌套自调用；Claude 启动前不得写终端或标准输出；不得依赖参数拼写形式；从启动目录运行；不得读取标准输入；其他程序用绝对路径调用。",
        "sources": [DOC_LAUNCHER],
        "anchor": "env_process_wrapper_corporate_launcher",
        "relation": "integrates_with",
        "note": "启动器执行契约挂在既有包装器变量锚点下；契约条目来自官方企业启动器页面。",
        "attributes": {"exec_form": "exec \"$@\"", "exec_time_seconds_approximate": 3},
    },
    {
        "id": "doc_data_training_policy_consumer_commercial_optin_boundary",
        "class": "SecurityBoundary",
        "label": "Model training policy: Consumer plan opt-in choice; Commercial code/prompts not trained unless explicit partner opt-in",
        "summary": "官方数据使用文档：Free、Pro、Max、Ultra 消费者账户可选择是否允许数据用于改进未来 Claude 模型；Team、Enterprise、API、第三方平台与 Claude Gov 等商业条款下，除非客户选择向模型改进计划提供数据，否则 Anthropic 不用 Claude Code 发送的代码或提示训练生成模型。Development Partner Program 仅适用 Anthropic 一方 API，不适用 Bedrock 或 Google Cloud Agent Platform 用户。",
        "sources": [DOC_DATA_USAGE],
        "anchor": "doc_session_delete_data",
        "relation": "constrained_by",
        "note": "训练选择与商业边界挂在既有会话数据删除锚点下；计划适用范围来自官方数据文档。",
        "attributes": {"partner_program_excluded_providers": ["Amazon Bedrock", "Google Cloud Agent Platform"]},
    },
    {
        "id": "doc_data_retention_consumer_commercial_local_transcript_boundary",
        "class": "SecurityBoundary",
        "label": "Data retention: Consumer allowed/declined periods, Commercial standard 30 days, ZDR eligibility and local plaintext transcript cleanup",
        "summary": "官方数据保留文档：允许模型改进的消费者保留 5 年；不允许的消费者保留 30 天。商业 Team、Enterprise、API 标准保留 30 天；符合资格的企业组织可启用 ZDR。客户端默认在 ~/.claude/projects/ 明文保存会话 transcript 以恢复会话，默认 30 天，周期由 cleanupPeriodDays 调整；Desktop 或 Cowork 启动或最近继续的 transcript 默认豁免该限制。",
        "sources": [DOC_DATA_USAGE],
        "anchor": "doc_session_delete_data",
        "relation": "constrained_by",
        "note": "保留期限、本地 transcript 与清理边界挂在既有会话数据锚点下；期限与路径来自官方数据文档。",
        "attributes": {"local_transcript_path": "~/.claude/projects/", "local_retention_days_default": 30, "cleanup_setting": "cleanupPeriodDays"},
    },
    {
        "id": "doc_feedback_survey_rating_only_transcript_optin_retention_boundary",
        "class": "PermissionBoundary",
        "label": "Session quality survey stores rating only; transcript upload requires explicit Yes and retained up to six months",
        "summary": "官方数据文档：会话质量调查选择评分（含 Dismiss）只记录评分，不收集对话 transcript、输入输出或其他会话数据。后续是否查看 transcript 是独立第二步：Yes 上传对话 transcript、子代理 transcript 与磁盘原始会话日志；已知 API key 和令牌模式上传前脱敏，源码、文件内容和其他对话内容按原样上传。共享 transcript 最多保留六个月；No 或 Don't ask again 不发送内容。ZDR、组织策略关闭或非必要流量环境变量启用时不出现该后续询问。",
        "sources": [DOC_DATA_USAGE],
        "anchor": "tool_send_feedback",
        "relation": "integrates_with",
        "note": "调查评分与 transcript 上传边界挂在既有反馈工具锚点下；上传内容与保留期来自官方数据文档。",
        "attributes": {"transcript_retention_months": 6, "explicit_consent": "Yes"},
    },
    {
        "id": "doc_webfetch_preflight_hostname_only_cache_provider_independent_boundary",
        "class": "SecurityBoundary",
        "label": "WebFetch preflight sends hostname only, caches passing host five minutes; check runs independent of model provider and nonessential traffic",
        "summary": "官方数据文档：抓取 URL 前，WebFetch 只把请求主机名发送给 api.anthropic.com 对照 Anthropic 维护的安全阻断清单，不发送完整 URL、路径或页面内容。通过检查的主机名缓存五分钟；被阻断或失败的主机名下次请求重新检查。该检查与模型提供商无关，也不受 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC 影响；网络阻断 api.anthropic.com 时需允许域名或设置 skipWebFetchPreflight。",
        "sources": [DOC_DATA_USAGE],
        "anchor": "setting_webfetch_skip_preflight",
        "relation": "constrained_by",
        "note": "预检主机名、缓存周期与提供商独立性边界挂在既有 WebFetch 跳过预检锚点下；规则来自官方数据使用页面。",
        "attributes": {"cache_minutes": 5, "sent_payload": "hostname only"},
    },
    {
        "id": "doc_otel_signal_endpoint_protocol_headers_per_signal",
        "class": "Capability",
        "label": "OpenTelemetry per-signal endpoint, protocol and headers override for metrics, logs and traces",
        "summary": "官方监控文档：metrics、logs、traces 可分别选择导出器；端点、协议与认证头可按信号覆盖。OTLP 协议支持 grpc、http/json、http/protobuf；通用 OTLP endpoint/protocol/headers 被信号专用变量覆盖，各信号头与通用头合并。",
        "sources": [DOC_MONITORING],
        "anchor": "doc_otel_signal_exporters",
        "relation": "integrates_with",
        "note": "按信号覆盖的端点、协议与头部配置挂在既有 OTel 信号导出锚点下；变量层级来自官方监控文档。",
        "attributes": {"protocols": ["grpc", "http/json", "http/protobuf"], "signals": ["metrics", "logs", "traces"]},
    },
    {
        "id": "doc_otel_content_logging_optin_gates_truncation_boundary",
        "class": "SecurityBoundary",
        "label": "OTel content logging gates: prompts, assistant responses, tool details, tool content and raw API bodies are opt-in with truncation limits",
        "summary": "官方监控文档：用户提示、助手回复、工具参数与输入、工具内容、完整 Messages API 请求响应体分别有独立默认关闭的日志开关。启用原始 API body 意味着接受前述内容门会暴露的全部信息；内容受配置最大长度截断，默认 60 KB；SDK 属性长度限制更小时按更短限制截断。",
        "sources": [DOC_MONITORING],
        "anchor": "doc_otel_signal_exporters",
        "relation": "constrained_by",
        "note": "内容日志门、原始 body 同意边界与截断规则挂在既有 OTel 锚点下；默认关闭与限制来自官方监控页面。",
        "attributes": {"default_content_limit_kb": 60, "raw_api_body_implies": ["prompt content", "tool details", "tool content"]},
    },
    {
        "id": "doc_otel_cardinality_inclusion_session_version_account_entrypoint_repo",
        "class": "Capability",
        "label": "OTel metric cardinality toggles: session ID, version, account UUID, entrypoint, resource attributes and repository identity",
        "summary": "官方监控文档：指标与事件可按开关决定是否包含 session ID、应用版本、账户 UUID/账户 ID、入口点、资源属性标签与 VCS 仓库身份属性。自定义键会成为每条指标序列标签；高基数值会增加指标后端存储成本；OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES=false 可只在资源块发送自定义属性，不放入数据点标签。",
        "sources": [DOC_MONITORING],
        "anchor": "doc_otel_signal_exporters",
        "relation": "integrates_with",
        "note": "基数包含开关与高基数成本边界挂在既有 OTel 信号锚点下；字段清单来自官方监控文档。",
        "attributes": {"toggles": ["session_id", "version", "account_uuid", "entrypoint", "resource_attributes", "repository"]},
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
            "license_status": "official-doc-derived",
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
                "relation_label": "归类为",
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
