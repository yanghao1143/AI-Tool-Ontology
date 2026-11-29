#!/usr/bin/env python3
"""Phase20 round116 increment: official env-var configuration entries not yet in the ABox.

Rules: re-read disk JSON, dedupe by instance id / label / relation triple, mount each new
Capability to an existing anchor, keep sources traceable to official public docs.
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
ONTO = os.path.join(ROOT, "claude_code_ontology.json")

with open(ONTO, encoding="utf-8") as f:
    onto = json.load(f)

existing_ids = {i["id"] for i in onto["instances"]}
existing_labels = {i["label"] for i in onto["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in onto["relations"]}

ENV_VARS = "https://code.claude.com/docs/en/env-vars"
SETTINGS_REF = "https://code.claude.com/docs/en/settings-reference"

# (id, label, summary, variable, anchor_id, relation, note, source, attributes)
PLANNED = [
    (
        "env_custom_model_option_name",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_NAME：/model 选择器自定义模型条目的显示名称",
        "官方 env-vars 文档：自定义模型选项在 /model 选择器条目的显示名称；未设置时按 Claude Code 识别到的模型 ID 回退为模型名，否则显示模型 ID。availableModels 白名单仍对该条目生效。",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_NAME",
        "model_service_claude",
        "integrates_with",
        "custom model option display name",
        ENV_VARS,
        {"variable": "ANTHROPIC_CUSTOM_MODEL_OPTION_NAME", "scope": "environment"},
    ),
    (
        "env_custom_model_option_description",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_DESCRIPTION：/model 选择器自定义模型条目的显示描述",
        "官方 env-vars 文档：自定义模型选项在 /model 选择器条目的显示描述；未设置时描述默认为 `Custom model ( )`。",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_DESCRIPTION",
        "model_service_claude",
        "integrates_with",
        "custom model option display description",
        ENV_VARS,
        {"variable": "ANTHROPIC_CUSTOM_MODEL_OPTION_DESCRIPTION", "scope": "environment"},
    ),
    (
        "env_custom_model_option_capabilities",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_SUPPORTED_CAPABILITIES：自定义模型声明的能力列表",
        "官方 env-vars 文档：逗号分隔的自定义模型支持能力列表（例如 `effort,thinking`），用于 /model 选择器展示与能力适配；仅记录公开配置入口，不推断模型内部实现。",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_SUPPORTED_CAPABILITIES",
        "model_service_claude",
        "integrates_with",
        "custom model option capabilities",
        ENV_VARS,
        {"variable": "ANTHROPIC_CUSTOM_MODEL_OPTION_SUPPORTED_CAPABILITIES", "scope": "environment"},
    ),
    (
        "env_claude_code_shell",
        "CLAUDE_CODE_SHELL：Bash 工具命令使用的 Shell 二进制路径",
        "官方 env-vars 文档：设置 Claude Code 运行 Bash 工具命令所用的 Shell；接受 bash 或 zsh 二进制路径（例如 /opt/homebrew/bin/bash），fish 等其他 Shell 不受支持。值不是可用 bash/zsh 路径时被忽略并回退自动检测；自动检测优先 $SHELL（指向 bash/zsh 时），否则在 PATH 与标准安装位置依次查找 zsh、bash。",
        "CLAUDE_CODE_SHELL",
        "tool_shell",
        "integrates_with",
        "shell binary selection for Bash tool commands",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_SHELL", "scope": "environment"},
    ),
    (
        "env_otel_metrics_headers",
        "OTEL_EXPORTER_OTLP_METRICS_HEADERS：metrics 信号专用 OTLP 请求头",
        "官方监控/settings 文档：metrics 信号专用的 OTLP 导出请求头变量；Claude Code 将其与通用 OTEL_EXPORTER_OTLP_HEADERS 按信号合并。仅记录公开配置入口，请求头中的凭证值不在本体中存储。",
        "OTEL_EXPORTER_OTLP_METRICS_HEADERS",
        "doc_otel_signal_exporters",
        "depends_on",
        "per-signal metrics OTLP headers",
        SETTINGS_REF,
        {"variable": "OTEL_EXPORTER_OTLP_METRICS_HEADERS", "scope": "environment"},
    ),
    (
        "env_scroll_speed",
        "CLAUDE_CODE_SCROLL_SPEED：全屏鼠标滚轮滚动倍率",
        "官方 env-vars 文档：鼠标滚轮在全屏渲染中的滚动倍率；接受不超过 20 的任意正数（含小数）。",
        "CLAUDE_CODE_SCROLL_SPEED",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_SCROLL_SPEED", "scope": "environment"},
    ),
    (
        "env_disable_mouse",
        "CLAUDE_CODE_DISABLE_MOUSE：关闭全屏鼠标跟踪",
        "官方 env-vars 文档：置 1 关闭全屏渲染中的鼠标跟踪；PgUp/PgDn 键盘滚动仍可用，用于保持终端原生鼠标行为。",
        "CLAUDE_CODE_DISABLE_MOUSE",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_DISABLE_MOUSE", "scope": "environment"},
    ),
    (
        "env_disable_mouse_clicks",
        "CLAUDE_CODE_DISABLE_MOUSE_CLICKS：关闭全屏点击、拖拽与悬停处理",
        "官方 env-vars 文档：置 1 关闭全屏渲染中的点击、拖拽与悬停处理，同时保留鼠标滚轮滚动。",
        "CLAUDE_CODE_DISABLE_MOUSE_CLICKS",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_DISABLE_MOUSE_CLICKS", "scope": "environment"},
    ),
    (
        "env_disable_virtual_scroll",
        "CLAUDE_CODE_DISABLE_VIRTUAL_SCROLL：关闭全屏虚拟滚动",
        "官方 env-vars 文档：置 1 关闭全屏虚拟滚动并渲染 transcript 中的每条消息；全屏滚动卡顿场景下使用。",
        "CLAUDE_CODE_DISABLE_VIRTUAL_SCROLL",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_DISABLE_VIRTUAL_SCROLL", "scope": "environment"},
    ),
    (
        "env_native_cursor",
        "CLAUDE_CODE_NATIVE_CURSOR：输入光标使用终端原生光标",
        "官方 env-vars 文档：置 1 在输入 caret 显示终端自身光标而非绘制方块；光标遵循终端的闪烁、形状与焦点设置；置 0 与未设置同义。",
        "CLAUDE_CODE_NATIVE_CURSOR",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_NATIVE_CURSOR", "scope": "environment"},
    ),
    (
        "env_nonblocking_stdout",
        "CLAUDE_CODE_NONBLOCKING_STDOUT：经第二非阻塞描述符写出终端输出",
        "官方 env-vars 文档：置 1 通过第二个非阻塞文件描述符写出终端输出；暂停的 tmux control-mode 面板或停滞 SSH 连接等停止读取的终端不会冻结 Claude Code。",
        "CLAUDE_CODE_NONBLOCKING_STDOUT",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_NONBLOCKING_STDOUT", "scope": "environment"},
    ),
    (
        "env_syntax_highlight",
        "CLAUDE_CODE_SYNTAX_HIGHLIGHT：关闭 diff 输出语法着色",
        "官方 env-vars 文档：置 false 关闭 diff 输出中的语法高亮；颜色干扰终端配色时使用。代码块与文件预览的高亮另由 syntaxHighlightingDisabled 设置键控制。",
        "CLAUDE_CODE_SYNTAX_HIGHLIGHT",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_SYNTAX_HIGHLIGHT", "scope": "environment"},
    ),
    (
        "env_tmux_truecolor",
        "CLAUDE_CODE_TMUX_TRUECOLOR：tmux 内允许 24 位真彩色输出",
        "官方 env-vars 文档：置任意非空值（如 1）允许 tmux 内 24 位真彩色；与多数开关变量不同，置 0 或 false 仍允许真彩色，需取消设置变量才恢复默认。",
        "CLAUDE_CODE_TMUX_TRUECOLOR",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_TMUX_TRUECOLOR", "scope": "environment"},
    ),
    (
        "env_bs_as_ctrl_backspace",
        "CLAUDE_CODE_BS_AS_CTRL_BACKSPACE：0x08 字节读取为普通退格或 Ctrl+退格",
        "官方 env-vars 文档：置 0 将 0x08（^H）字节读作普通 Backspace，置 1 读作 Ctrl+Backspace；任一取值覆盖平台默认。",
        "CLAUDE_CODE_BS_AS_CTRL_BACKSPACE",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_BS_AS_CTRL_BACKSPACE", "scope": "environment"},
    ),
    (
        "env_alt_screen_full_repaint",
        "CLAUDE_CODE_ALT_SCREEN_FULL_REPAINT：每帧全量重绘全屏界面",
        "官方 env-vars 文档：置 1 在全屏渲染中每帧重绘整屏而非发送增量更新；全屏出现渲染残影时使用。",
        "CLAUDE_CODE_ALT_SCREEN_FULL_REPAINT",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_ALT_SCREEN_FULL_REPAINT", "scope": "environment"},
    ),
    (
        "env_force_strikethrough",
        "CLAUDE_CODE_FORCE_STRIKETHROUGH：强制删除线渲染",
        "官方 env-vars 文档：置 1 在终端支持但未自动检测到（例如 SSH 未转发 TERM_PROGRAM）时，强制渲染 Claude 回复中 ~~text~~ 的删除线。",
        "CLAUDE_CODE_FORCE_STRIKETHROUGH",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_FORCE_STRIKETHROUGH", "scope": "environment"},
    ),
    (
        "env_force_sync_output",
        "CLAUDE_CODE_FORCE_SYNC_OUTPUT：强制启用 DEC 私有模式 2026 同步输出",
        "官方 env-vars 文档：置 1 在终端支持但未自动检测到时，强制启用 DEC private mode 2026 synchronized output。",
        "CLAUDE_CODE_FORCE_SYNC_OUTPUT",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_FORCE_SYNC_OUTPUT", "scope": "environment"},
    ),
    (
        "env_force_terminal_images",
        "CLAUDE_CODE_FORCE_TERMINAL_IMAGES：强制将 mod Image 元素绘为图片",
        "官方 env-vars 文档：置 1 在终端以 kitty 图形协议 Unicode 占位符绘制图片时，将 mod Image 元素绘为图片。",
        "CLAUDE_CODE_FORCE_TERMINAL_IMAGES",
        "surface_terminal",
        "integrates_with",
        "terminal rendering toggle",
        ENV_VARS,
        {"variable": "CLAUDE_CODE_FORCE_TERMINAL_IMAGES", "scope": "environment"},
    ),
]

anchor_index = {i["id"]: i for i in onto["instances"]}
added_instances = []
added_relations = []

for entry_id, label, summary, variable, anchor_id, relation, note, source, attrs in PLANNED:
    if entry_id in existing_ids:
        continue
    if label in existing_labels:
        continue
    anchor = anchor_index.get(anchor_id)
    if anchor is None:
        raise SystemExit(f"missing anchor {anchor_id} for {entry_id}")
    triple = (entry_id, relation, anchor_id)
    if triple in existing_triples:
        continue
    instance = {
        "id": entry_id,
        "class": "Capability",
        "label": label,
        "license_status": "configuration-documentation",
        "summary": summary,
        "sources": [source],
        "attributes": attrs,
    }
    onto["instances"].append(instance)
    added_instances.append(instance)
    relation_record = {
        "source_id": entry_id,
        "source_label": label,
        "relation": relation,
        "relation_label": relation,
        "target_id": anchor_id,
        "target_label": anchor["label"],
        "channel_or_note": note,
    }
    onto["relations"].append(relation_record)
    added_relations.append(relation_record)
    existing_ids.add(entry_id)
    existing_labels.add(label)
    existing_triples.add(triple)

with open(ONTO, "w", encoding="utf-8") as f:
    json.dump(onto, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"added instances: {len(added_instances)}")
print(f"added relations: {len(added_relations)}")
print(f"total instances: {len(onto['instances'])}")
print(f"total relations: {len(onto['relations'])}")
