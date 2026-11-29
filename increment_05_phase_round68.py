#!/usr/bin/env python3
"""Cron 18334651867650 round68 (05 phase): append verified official documentation concepts.

Rules:
- Re-read latest JSON before writing; dedupe by ID, label and relation triple.
- Only official public documentation sources; no community reverse-engineering detail.
- Each new instance attaches to an existing anchor; no orphaned ABox record.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
TBOX = ROOT / "tbox_definition.json"

DOC_CH = "https://code.claude.com/docs/en/channels-reference"
DOC_PLUGIN_CLI = "https://code.claude.com/docs/en/plugins/cli-reference"
DOC_CHROME = "https://code.claude.com/docs/en/chrome"
DOC_COMPUTER = "https://code.claude.com/docs/en/computer-use"
DOC_CLOUD = "https://code.claude.com/docs/en/cloud-environments"
DOC_STATUS = "https://code.claude.com/docs/en/statusline"

NEW = [
    {
        "id": "doc_channel_server_instructions_context_string",
        "class": "Capability",
        "label": "Channel Server instructions context string（MCP Server 构造器 instructions）",
        "license_status": "official-public-docs-derived",
        "summary": "Channel 服务器构造器的 instructions 字符串；Claude Code 在服务器连接时把它作为上下文交付给 Claude，说明预期事件类型、<channel> 标签属性含义、是否需要回复以及回复工具与回填属性。该字段是标准 MCP 选项，不是 channel 专属扩展。",
        "sources": [DOC_CH],
        "anchor": "chan_channels",
        "relation": "integrates_with",
        "note": "通道指令上下文字符串挂到 Channels 产品锚点；与通道 MCP 接入能力对齐。",
        "attributes": {"source_page": "channels-reference", "concept": "server instructions context string"},
    },
    {
        "id": "doc_channel_notification_order_grouped_delivery",
        "class": "Capability",
        "label": "Channel notification order: queued events processed in order; busy-turn notifications delivered as a group",
        "license_status": "official-public-docs-derived",
        "summary": "通道通知进入会话后按顺序排队处理；多条通知在 Claude 忙碌期间到达时，下一回合合并为一组交付、由 Claude 作为一组处理。独立事件流需要并发处理时应使用分开的会话。",
        "sources": [DOC_CH],
        "anchor": "chan_channels",
        "relation": "integrates_with",
        "note": "通知排队顺序与忙碌回合成组交付语义挂到 Channels 产品锚点。",
        "attributes": {"source_page": "channels-reference", "concept": "notification ordering and grouping"},
    },
    {
        "id": "doc_channel_notification_silent_drop_policy",
        "class": "SecurityBoundary",
        "label": "Channel notification silent-drop boundary: no acknowledgement; unloaded or policy-blocked events dropped without server-side error",
        "license_status": "official-public-docs-derived",
        "summary": "通道通知没有处理回执：mcp.notification() 的 await 在消息写入传输层时即 resolve，不等 Claude 处理。会话未加载该服务器作为通道、或组织策略阻断时，事件被静默丢弃且不向服务器返回错误；需要投递确认时须由服务器自行跟踪事件状态并暴露回复工具上报。",
        "sources": [DOC_CH],
        "anchor": "doc_channel_two_way_reply_tool_capability",
        "relation": "constrained_by",
        "note": "通知无回执与静默丢弃边界挂到双向回复工具能力锚点；投递确认须服务器侧自建。",
        "attributes": {"source_page": "channels-reference", "concept": "notification acknowledgement and silent drop"},
    },
    {
        "id": "doc_channel_one_way_two_way_direction",
        "class": "Channel",
        "label": "Channel one-way vs two-way direction: one-way forwards alerts/webhooks/monitoring events; two-way chat bridge exposes a reply tool",
        "license_status": "official-public-docs-derived",
        "summary": "通道方向分单向与双向：单向通道转发告警、Webhook、监控事件供 Claude 行动；双向通道（如聊天桥接）额外暴露回复工具让 Claude 发回消息。是否声明 tools 能力是区分单向/双向的依据，与权限转发等其他能力无关。",
        "sources": [DOC_CH],
        "anchor": "chan_channels",
        "relation": "integrates_with",
        "note": "单向/双向方向类别挂到 Channels 产品锚点；区别于回复工具能力声明。",
        "attributes": {"source_page": "channels-reference", "concept": "one-way and two-way channel direction"},
    },
    {
        "id": "doc_plugin_init_scaffold_command",
        "class": "Tool",
        "label": "`claude plugin init <name>` (alias `new`): scaffold a plugin under ~/.claude/skills/<name>/ with optional component starters",
        "license_status": "official-public-docs-derived",
        "summary": "插件脚手架命令：在 ~/.claude/skills/<name>/ 创建新插件，`new` 为 `init` 别名；`--with` 可带 skills、agents、hooks、mcp、lsp、output-style、channel 起始文件；`--force` 覆盖已有 .claude-plugin/；命令没有其他位置标志；受托管设置对 skills 目录插件的阻断策略约束。",
        "sources": [DOC_PLUGIN_CLI],
        "anchor": "plugin_manifest",
        "relation": "depends_on",
        "note": "init 脚手架命令生成插件清单与起始组件文件，挂到插件清单锚点。",
        "attributes": {"source_page": "plugins/cli-reference", "concept": "plugin init scaffold command"},
    },
    {
        "id": "doc_plugin_uninstall_keep_data_boundary",
        "class": "Plugin",
        "label": "`claude plugin uninstall` (alias remove/rm): --keep-data preserves persistent data dir; --prune removes unused auto-installed dependencies",
        "license_status": "official-public-docs-derived",
        "summary": "插件卸载命令：从指定作用域移除已安装插件；`--keep-data` 保留持久数据目录 ~/.claude/plugins/data/<id>/，`--prune` 清理无其他插件需要的自动安装依赖。卸载最后一个作用域的插件时会删除选项、密钥与数据目录；存在共用目录、安装记录读不回、settings_still_on 等情形时予以保留；`--json` 结果带 keptData 与 savedKept 字段。",
        "sources": [DOC_PLUGIN_CLI],
        "anchor": "doc_plugin_install_scope_user_project_local",
        "relation": "integrates_with",
        "note": "卸载作用域与安装作用域对齐；数据保留规则挂到安装作用域锚点。",
        "attributes": {"source_page": "plugins/cli-reference", "concept": "plugin uninstall data retention"},
    },
    {
        "id": "doc_plugin_enable_disable_scope_goal_state",
        "class": "Plugin",
        "label": "`plugin enable` / `plugin disable`: scope auto-detected local→project→user; already in goal state returns already_in_goal_state; dependencies enabled together; disable fails when required by another plugin or org-synced",
        "license_status": "official-public-docs-derived",
        "summary": "插件启用与停用命令：省略 `--scope` 时按 local→project→user 顺序自动探测；高优先级作用域写覆盖、其他作用域失败；已处于目标状态时输出 already_in_goal_state。enable 连带启用声明依赖；disable 在插件被其他启用插件依赖、或组织要求为 synced 插件时失败；`@synced` 形式用于 claude.ai 同步插件。",
        "sources": [DOC_PLUGIN_CLI],
        "anchor": "plugin_marketplace",
        "relation": "integrates_with",
        "note": "启用/停用状态作用域探测与同步插件命名规则挂到插件市场锚点。",
        "attributes": {"source_page": "plugins/cli-reference", "concept": "plugin enable disable scope and goal state"},
    },
    {
        "id": "doc_plugin_restore_set_as_aside_options",
        "class": "Plugin",
        "label": "`plugin restore-set-aside <plugin>@<marketplace>` (v2.1.321+): restore or discard options/secrets set aside when an org replaced a same-name marketplace; requires full qualified ID",
        "license_status": "official-public-docs-derived",
        "summary": "恢复或删除组织用同名市场替换插件时被搁置的选项与密钥；`--discard` 删除搁置值；必须传完整 `name@marketplace` ID，裸 name 匹配不到；目标 ID 已有选项值时保留现值、丢弃搁置值。要求 Claude Code v2.1.321 或更高版本。",
        "sources": [DOC_PLUGIN_CLI],
        "anchor": "plugin_marketplace",
        "relation": "depends_on",
        "note": "搁置选项/密钥按完整插件@市场标识归属与恢复，挂到插件市场锚点。",
        "attributes": {"source_page": "plugins/cli-reference", "concept": "plugin restore-set-aside command", "version_added": "2.1.321"},
    },
    {
        "id": "doc_chrome_extension_browser_automation",
        "class": "Surface",
        "label": "Claude in Chrome extension: browser automation in CLI/VS Code; shares login state; visible live window; login/CAPTCHA pauses for manual handling; tied tab group; browser feature and support/availability restrictions",
        "license_status": "official-public-docs-derived",
        "summary": "Claude in Chrome 扩展把浏览器自动化带入 CLI/VS Code：新标签页共享浏览器登录态，可见 Chrome 窗口实时运行；遇登录页或 CAPTCHA 暂停交人工处理；标签归入与会话绑定的标签组。能力含控制台错误与 DOM 状态读取、设计核验、Web 应用测试、已登录应用交互、数据抽取、任务自动化、文件上传与会话 GIF 录制。支持 Chrome/Edge 及 Brave、Arc、Vivaldi、Opera 等 Chromium 系；WSL 不支持；API key 或 setup-token 认证下 Chrome 集成关闭；Bedrock、Agent Platform、Foundry 等第三方提供商不可用；HIPAA 默认关闭，ZDR 下不可用。",
        "sources": [DOC_CHROME],
        "anchor": "chrome_integration",
        "relation": "integrates_with",
        "note": "扩展浏览器自动化能力、登录态共享与受限支持矩阵挂到 Chrome 集成锚点。",
        "attributes": {"source_page": "chrome", "concept": "Claude in Chrome browser automation surface"},
    },
    {
        "id": "doc_computer_use_app_category_control_level",
        "class": "PermissionBoundary",
        "label": "Computer use control level by app category: browsers and trading platforms view only; terminals and IDEs click only; most other apps full access",
        "license_status": "official-public-docs-derived",
        "summary": "计算机使用按应用类别区分控制级别：浏览器与交易平台仅 view only；终端与 IDE 仅 click only；多数其他应用为 full access。各级别允许 Claude 执行的具体动作见 Desktop 应用权限文档；类别级别与会话级审批提示相互独立。",
        "sources": [DOC_COMPUTER],
        "anchor": "doc_computer_use_app_approval_session",
        "relation": "constrained_by",
        "note": "应用类别控制级别从属于会话审批边界，挂到计算机使用审批会话锚点。",
        "attributes": {"source_page": "computer-use", "concept": "computer use app category control level"},
    },
    {
        "id": "doc_cloud_environment_network_secret",
        "class": "SecurityBoundary",
        "label": "Cloud network secret: API key/token stored on a cloud environment; agent proxy attaches it to listed-host requests after leaving the session VM; absent on self-hosted; GitHub requests authenticated by the GitHub proxy; values not viewable after save",
        "license_status": "official-public-docs-derived",
        "summary": "网络密钥是存于云环境的 API key 或 token，Claude 可在该环境任意会话调用对应 API 而看不到密钥；agent 代理在请求离开会话 VM 后为所列主机附加密钥，密钥本身留在 VM 外。仅 Anthropic 托管云环境可用，自托管环境无网络密钥；客户托管加密密钥时无法保存；GitHub 请求由 GitHub 代理认证，Anthropic API、公共包注册表、setup script 请求与遥测导出请求从不附加密钥；保存后不可再查看密钥值。",
        "sources": [DOC_CLOUD],
        "anchor": "doc_cloud_github_proxy_credential_vm_boundary",
        "relation": "integrates_with",
        "note": "网络密钥附加边界与 GitHub 代理凭证边界同属云环境凭证隔离，挂到既有凭证边界锚点。",
        "attributes": {"source_page": "cloud-environments", "concept": "cloud environment network secret"},
    },
    {
        "id": "doc_cloud_environment_default_and_shared",
        "class": "Session",
        "label": "Cloud Default environment (onboarding-created, no own config) and Team/Enterprise Owner-created shared environment; selector per surface; project threads use project settings; archive affects new sessions only; running sessions retain attached secrets",
        "license_status": "official-public-docs-derived",
        "summary": "Default 环境由 onboarding 创建、无自身配置：Limited 网络访问，无环境变量与 setup script，仅预装工具；多环境时按表面选择，组织默认环境由 Owner 设置填充，项目线程使用项目设置中的环境。Team/Enterprise 共享环境由 Owner 创建并对组织全体成员可用；Admin 不能打开 Cloud environments 管理页。归档影响新会话、不影响运行中会话；运行会话中的密钥保持附着。",
        "sources": [DOC_CLOUD],
        "anchor": "glossary_cloud_session",
        "relation": "integrates_with",
        "note": "默认环境与共享环境配置类型挂到云会话锚点。",
        "attributes": {"source_page": "cloud-environments", "concept": "default and shared cloud environments"},
    },
    {
        "id": "doc_statusline_available_json_fields",
        "class": "Surface",
        "label": "Statusline stdin JSON fields: model.id/display_name, cwd/workspace.current_dir, project_dir, added_dirs, git_worktree, repo host/owner/name, cost total and duration, context_window.used_percentage; script runs locally without API tokens; event-driven updates plus optional refreshInterval",
        "license_status": "official-public-docs-derived",
        "summary": "状态行脚本经 stdin 收到的 JSON 字段：model.id 与 model.display_name、cwd 与 workspace.current_dir（同值，后者优先）、workspace.project_dir、workspace.added_dirs、workspace.git_worktree、workspace.repo.host/owner/name、cost.total_cost_usd、cost.total_duration_ms、context_window.used_percentage 等。脚本本地运行、不消耗 API tokens；事件驱动更新，refreshInterval 可选定时重跑。",
        "sources": [DOC_STATUS],
        "anchor": "doc_statusline_shell_script_stdin_json",
        "relation": "integrates_with",
        "note": "状态行 stdin JSON 可用字段集合挂到脚本输入锚点。",
        "attributes": {"source_page": "statusline", "concept": "statusline available JSON fields"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    tbox = json.loads(TBOX.read_text(encoding="utf-8"))
    allowed_classes = {c["id"] for c in tbox["classes"]}
    allowed_relations = {r["id"] for r in tbox["relation_types"]}

    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"] for i in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = set(existing_instances)

    added_instances = []
    added_relations = []

    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"] in existing_labels:
            continue
        if item["class"] not in allowed_classes:
            raise SystemExit(f"Bad class: {item['class']} for {item['id']}")
        if item["relation"] not in allowed_relations:
            raise SystemExit(f"Bad relation: {item['relation']} for {item['id']}")
        if item["anchor"] not in anchor_ids:
            raise SystemExit(f"Missing anchor: {item['anchor']}")

        triple = (item["id"], item["relation"], item["anchor"])
        if triple in existing_relations:
            continue

        anchor = existing_instances[item["anchor"]]
        instance = {
            "id": item["id"],
            "class": item["class"],
            "label": item["label"],
            "license_status": item["license_status"],
            "summary": item["summary"],
            "sources": item["sources"],
            "attributes": item["attributes"],
        }
        data["instances"].append(instance)
        existing_instances[item["id"]] = instance
        added_instances.append(instance)

        relation = {
            "source_id": item["id"],
            "source_label": item["label"],
            "relation": item["relation"],
            "relation_label": item["relation"],
            "target_id": item["anchor"],
            "target_label": anchor["label"],
            "channel_or_note": item["note"],
        }
        data["relations"].append(relation)
        existing_relations.add(triple)
        added_relations.append(relation)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
