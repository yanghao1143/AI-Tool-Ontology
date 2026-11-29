#!/usr/bin/env python3
"""Round 135 (35 phase): official env-marker, terminal configuration and token-claim facts.

Deduped by instance id, label and relation triple against the disk latest JSON.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ONTO = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTO.read_text(encoding="utf-8"))
existing = {i["id"]: i for i in ont["instances"]}
labels = {i["label"] for i in ont["instances"]}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}
anchor_labels = {i["id"]: i["label"] for i in ont["instances"]}

ENV_VARS = "https://code.claude.com/docs/en/env-vars.md"
TERMINAL_CONFIG = "https://code.claude.com/docs/en/terminal-config.md"
SELF_HOST_IDENTITY = "https://code.claude.com/docs/en/self-hosted-environments-identity.md"

RELATION_LABELS = {
    "integrates_with": "集成",
    "depends_on": "依赖",
    "constrained_by": "受边界约束",
}

entries = [
    {
        "id": "env_claudecode_subprocess_marker",
        "class": "Session",
        "label": "CLAUDECODE Claude 派生子进程标记环境变量",
        "license_status": "official-doc-derived",
        "summary": "官方 env-vars 文档：Claude Code 派生的 Bash/PowerShell 工具、tmux 会话、Hook 命令、状态行命令与 stdio MCP 服务器子进程中设置 CLAUDECODE=1；IDE 扩展也会设置该标记。脚本可用它识别运行在 Claude 派生子进程内；要区分直接由工具/Hook 启动的子进程与长生命周期 stdio MCP 服务器，应使用 CLAUDE_CODE_CHILD_SESSION。",
        "sources": [ENV_VARS],
        "attributes": {
            "variable": "CLAUDECODE",
            "area": "subprocess-environment",
            "scope": "subprocess",
        },
        "relations": [
            ("integrates_with", "env_session_id_subprocess", "子进程会话 ID 标记与派生环境识别"),
            ("integrates_with", "surface_terminal", "终端子进程环境标记"),
        ],
    },
    {
        "id": "env_claude_code_child_session_nested_detection",
        "class": "Session",
        "label": "CLAUDE_CODE_CHILD_SESSION 嵌套 Claude 子进程会话标记",
        "license_status": "official-doc-derived",
        "summary": "官方 env-vars 文档：Bash/PowerShell/Monitor 工具、Hook 命令与状态行命令子进程中设置为 1；stdio MCP 服务器子进程不设置。与 CLAUDECODE 不同，IDE 扩展不设置该变量，因此可区分 Claude Code 直接启动的嵌套会话。嵌套交互式 claude TUI 会被排除在 --resume、--continue、上箭头历史与 claude agents 列表之外；非交互 claude -p 会话仍持久化；CLAUDE_CODE_FORCE_SESSION_PERSISTENCE 可覆盖该排除规则。",
        "sources": [ENV_VARS],
        "attributes": {
            "variable": "CLAUDE_CODE_CHILD_SESSION",
            "area": "subprocess-session-detection",
            "scope": "subprocess",
        },
        "relations": [
            ("integrates_with", "env_session_id_subprocess", "嵌套会话与子进程会话 ID 标记"),
            ("depends_on", "env_claudecode_subprocess_marker", "嵌套会话识别建立在 Claude 派生子进程标记之上"),
        ],
    },
    {
        "id": "terminal_option_as_meta_macos",
        "class": "Surface",
        "label": "macOS Use Option as Meta Key 终端设置（Option+Enter / Option+P 快捷键）",
        "license_status": "official-doc-derived",
        "summary": "官方 terminal-config 文档：macOS 多数终端默认不把 Option 作为修饰键发送，Option+Enter 换行、Option+P 切换模型以及 Alt 编辑快捷键在开启终端的 Option-as-Meta/Option-as-Alt 设置前不生效。Apple Terminal 在 Settings > Profiles > Keyboard 勾选；iTerm2 将左右 Option 键映射为 Esc+；VS Code 添加 terminal.integrated.macOptionIsMeta: true。/terminal-setup 仅在 macOS 26 及更早版本开启该设置，并关闭配置文件提示音；屏幕阅读器模式保持提示音不变。",
        "sources": [TERMINAL_CONFIG],
        "attributes": {
            "area": "terminal-keyboard-configuration",
            "platform": "macOS",
        },
        "relations": [
            ("integrates_with", "surface_terminal", "终端键盘修饰键配置"),
        ],
    },
    {
        "id": "tmux_terminal_passthrough_extended_keys_config",
        "class": "Capability",
        "label": "tmux allow-passthrough、focus-events 与 extended-keys 终端配置",
        "license_status": "official-doc-derived",
        "summary": "官方 terminal-config 文档：Claude Code 运行在 tmux 内时，Shift+Enter 默认提交而非插入换行，桌面通知也无法到达外层终端。~/.tmux.conf 设置 allow-passthrough on、focus-events on、extended-keys on 以及 terminal-features xterm*:extkeys；需 detach/reattach 并重启 Claude Code 生效。allow-passthrough 还支持可见面板向 Ghostty、Kitty 或 iTerm2 转发通知；Mod Image 绘制额外需要 focus-events 及文档列出的 tmux 条件。",
        "sources": [TERMINAL_CONFIG],
        "attributes": {
            "area": "terminal-tmux-configuration",
            "config_file": "~/.tmux.conf",
        },
        "relations": [
            ("integrates_with", "surface_terminal", "tmux 内终端输入、通知与绘图配置"),
        ],
    },
    {
        "id": "doc_custom_theme_json_file",
        "class": "Capability",
        "label": "~/.claude/themes/<slug>.json 自定义主题文件（name、base、overrides）",
        "license_status": "official-doc-derived",
        "summary": "官方 terminal-config 文档：/theme 的 New custom theme 交互式创建主题；文件名去掉 .json 即为主题 slug，主题偏好存储为 custom:<slug>。可选字段 name 为显示标签，base 为内置预设（dark、light、dark-daltonized、light-daltonized、dark-ansi、light-ansi），overrides 将颜色令牌名映射到颜色值；未列出的令牌回落到基础预设。颜色值接受 #rrggbb、#rgb、rgb(r,g,b)、ansi256(n) 或 ansi:<标准 ANSI 颜色名>；未知令牌与无效颜色值被忽略。Claude Code 不控制终端应用自身的配色方案。",
        "sources": [TERMINAL_CONFIG],
        "attributes": {
            "area": "terminal-theme-configuration",
            "config_file": "~/.claude/themes/<slug>.json",
            "fields": ["name", "base", "overrides"],
        },
        "relations": [
            ("integrates_with", "surface_terminal", "终端界面自定义主题文件"),
            ("integrates_with", "doc_plugin_theme_and_output_style_components", "与插件主题/输出风格组件的文件组织口径对齐"),
        ],
    },
    {
        "id": "doc_self_hosted_session_token_claims_reference",
        "class": "SecurityBoundary",
        "label": "自托管会话令牌 claims 参考：ccr:* 声明、act 链与向后兼容重复账号声明",
        "license_status": "official-doc-derived",
        "summary": "官方 self-hosted identity 文档：身份从 ccr:* 命名空间与 act 链读取；扁平的 account_email、organization_uuid、account_uuid 声明是可能被移除的向后兼容重复项。用户创建会话的邮箱声明为可选；身份判断应以 act.sub 或 ccr:account_id 为准，而不是邮箱。组织服务身份创建的会话在 act.sub 携带 agent: 主体，并省略 act.email、ccr:account_id、account_email 与 account_uuid。相关令牌声明包括 iss、sub、aud、exp、iat、jti、ccr:role、ccr:session_id、ccr:pool_id、ccr:org_id、ccr:account_id 与 act；未识别声明应忽略。",
        "sources": [SELF_HOST_IDENTITY],
        "attributes": {
            "area": "self-hosted-session-identity",
            "identity_keys": ["act.sub", "ccr:account_id"],
            "claims_namespace": "ccr:*",
        },
        "relations": [
            ("constrained_by", "doc_self_hosted_session_token_verification_audience_role_expiry", "令牌 claims 受既有签名、受众、角色与过期校验边界约束"),
            ("integrates_with", "doc_self_hosted_act_delegation_chain_identity", "claims 参考与 act 委派链身份记录相互衔接"),
        ],
    },
]

batch_ids = {e["id"] for e in entries}
missing_anchors = sorted(
    {target for e in entries for _, target, _ in e["relations"]} - set(anchor_labels) - batch_ids
)
if missing_anchors:
    raise SystemExit(f"missing anchors: {missing_anchors}")

added_inst = 0
added_rel = 0
for entry in entries:
    iid = entry["id"]
    if iid in existing or entry["label"] in labels:
        continue
    inst = {
        "id": iid,
        "class": entry["class"],
        "label": entry["label"],
        "license_status": entry["license_status"],
        "summary": entry["summary"],
        "sources": entry["sources"],
        "attributes": entry["attributes"],
    }
    ont["instances"].append(inst)
    existing[iid] = inst
    anchor_labels[iid] = entry["label"]
    labels.add(entry["label"])
    added_inst += 1

    for rel, target, note in entry["relations"]:
        triple = (iid, rel, target)
        if triple in triples:
            continue
        ont["relations"].append({
            "source_id": iid,
            "source_label": entry["label"],
            "relation": rel,
            "relation_label": RELATION_LABELS[rel],
            "target_id": target,
            "target_label": anchor_labels[target],
            "channel_or_note": note,
        })
        triples.add(triple)
        added_rel += 1

ONTO.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
print(f"totals instances={len(ont['instances'])} relations={len(ont['relations'])} boundaries={len(ont.get('boundaries', []))}")
