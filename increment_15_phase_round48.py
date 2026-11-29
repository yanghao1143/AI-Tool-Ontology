#!/usr/bin/env python3
"""15-minute phase round 48: merge verified official runtime error-reference entries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_ERRORS = "https://code.claude.com/docs/en/errors.md"
DOC_NETWORK = "https://code.claude.com/docs/en/network-config.md"
DOC_MCP = "https://code.claude.com/docs/en/mcp.md"
DOC_GATEWAY_PROTOCOL = "https://code.claude.com/docs/en/llm-gateway-protocol.md"

instances = [
    {
        "id": "doc_error_retry_watchdog_unattended_capacity",
        "class": "Capability",
        "label": "Retry watchdog：无人值守会话在重试预算外继续等待 429/529 容量错误",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开重试策略文档；重试次数、等待上限与停止条件以官方环境变量参考为准。",
        "summary": "官方错误参考：CLAUDE_CODE_RETRY_WATCHDOG 用于 CI 等无人值守会话；设置后可在 CLAUDE_CODE_MAX_RETRIES 之外继续重试 429 与 529 容量错误。看门狗仍会在花费限额、额度耗尽或响应标记 x-should-retry: false 时停止；Fast Mode 的限额处理另见官方 Fast Mode 文档。",
        "sources": [DOC_ERRORS, DOC_NETWORK],
        "attributes": {
            "concept": "retry watchdog capacity-error policy",
            "boundary": "只记录公开重试开关、停止类别与环境变量边界；不推断内部调度、队列或服务端容量算法。",
        },
    },
    {
        "id": "doc_error_retry_countdown_reason_display",
        "class": "Capability",
        "label": "重试倒计时：Retrying in Ns · attempt x/y 与首条错误原因标签展示",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开交互状态展示；具体文案随版本与语言界面变化。",
        "summary": "官方错误参考：重试期间 spinner 显示 Retrying in Ns · attempt x/y 倒计时；可直接处理的失败会在标签中命名首条原因（网络中断、TLS 握手失败或限流），其他错误先显示通用 API error。v2.1.198 起第三次尝试或最后一次尝试切换到具体原因；529 过载时倒计时下方还会提示查看服务状态的位置。",
        "sources": [DOC_ERRORS],
        "attributes": {
            "concept": "retry attempt countdown and reason label",
            "boundary": "本条是界面状态与错误分类展示边界，不记录任何错误堆栈、密钥或内部诊断常量。",
        },
    },
    {
        "id": "doc_error_waiting_banner_local_20_seconds",
        "class": "Session",
        "label": "Waiting for API response 横幅：20 秒无数据时提示等待，尚未判定请求失败",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开会话等待状态；超时与首字节截止时间以网络配置和官方环境变量为准。",
        "summary": "官方错误参考：请求至少 20 秒未收到任何数据时出现 Waiting for API response · will retry in … · check your network 横幅；请求此时尚未失败，倒计时继续到中止停滞连接的时点。数据恢复或重试成功后横幅自行清除；若每次尝试都重复出现，应按网络问题排查。",
        "sources": [DOC_ERRORS, DOC_NETWORK],
        "attributes": {
            "concept": "API waiting banner local no-data threshold",
            "boundary": "横幅不等于错误结论；已完成文本块或工具调用后的部分响应保留规则由自动重试章节单独约束。",
        },
    },
    {
        "id": "doc_error_waiting_banner_gateway_45_seconds",
        "class": "Channel",
        "label": "网关等待横幅：ANTHROPIC_BASE_URL、Claude apps gateway 与 AWS base URL 连接 45 秒阈值",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开网关连接行为；代理、网关与云厂商覆盖关系以对应部署文档为准。",
        "summary": "官方错误参考：v2.1.309 起，连接到非 Anthropic API 主机（ANTHROPIC_BASE_URL）、Claude apps gateway 会话，或设置 ANTHROPIC_AWS_BASE_URL 的 Claude Platform on AWS 时，无数据等待横幅在 45 秒后出现；更早版本这些连接沿用 20 秒阈值。",
        "sources": [DOC_ERRORS],
        "attributes": {
            "concept": "gateway waiting banner threshold",
            "boundary": "只记录公开阈值与适用连接类别；不建模网关内部路由、鉴权头转发或上游健康检查。",
        },
    },
    {
        "id": "doc_error_request_body_32mb_separate_context_window",
        "class": "Capability",
        "label": "请求体 32MB 限制：独立于 token 上下文窗口的消息、图片与附件体积上限",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开请求体积限制；上下文 token 限额由模型窗口与压缩规则另行约束。",
        "summary": "官方错误参考：原始请求体在分词前超过 API 32MB 限制时出现 Request too large；常见原因是粘贴内容、工具结果或附件累积。该限制与上下文窗口 token 限制分开：图片/文档导致超限可剥离附件后重试；仅消息本身超限则压缩也无法容纳，非交互模式应减少输入或另开会话。",
        "sources": [DOC_ERRORS],
        "attributes": {
            "concept": "request body size limit versus context window",
            "boundary": "32MB 是公开请求体边界；不推断服务端压缩、附件编码或单文件内部配额。",
        },
    },
    {
        "id": "doc_error_image_size_dimension_limits",
        "class": "Tool",
        "label": "图片尺寸限制：单图最长边 8000px，多图上下文阈值 3000px",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开图片附件限制；API 错误返回的具体像素阈值以服务端响应为准。",
        "summary": "官方错误参考：粘贴或附加图片超过 API 大小或尺寸限制时出现 Image was too large。单张图片最长边可接受至 8000 像素；上下文内超过 20 张图片时使用 3000 像素多图阈值。处理方式为先缩放图片、截取更紧的屏幕区域，或用 /compact 移除旧图片、另开图片更少的会话。",
        "sources": [DOC_ERRORS],
        "attributes": {
            "concept": "image attachment size and dimension thresholds",
            "boundary": "本条只记录公开像素阈值与恢复动作；图片解码、缩放算法与格式内部实现不收录。",
        },
    },
    {
        "id": "doc_error_image_resize_failure_decode_boundary",
        "class": "SecurityBoundary",
        "label": "图片缩放失败边界：处理不可用、文件头尺寸不可读、CMYK/动画 WebP/损坏像素解码失败",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开附件处理失败类别；错误中的具体像素限制与格式以消息和官方图片文档为准。",
        "summary": "官方错误参考：Claude Code 通常自动缩放大图；Unable to resize image 表示图片无法解码或缩放到 API 限制内。失败类别包括图像处理不可用、无法从文件头读取尺寸、像素解码失败、CMYK JPEG、首帧无法解码的动画 WebP，或可能损坏的文件。恢复方式是转换为 PNG/JPEG/GIF/WebP、手动缩小像素，或按消息建议重存格式。",
        "sources": [DOC_ERRORS],
        "attributes": {
            "concept": "image decode and resize failure boundary",
            "boundary": "记录失败类别与公开格式建议；不收录解码器源码、内部像素转换常量或未公开图片模型代号。",
        },
    },
    {
        "id": "doc_error_pdf_attachment_pages_size_password_render_dependency",
        "class": "Tool",
        "label": "PDF 附件错误：100 页/20MB 上限、密码保护、无效文件与 pdftoppm 渲染依赖",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开 PDF 附件限制与工具依赖；页面范围读取行为以 Read 工具参考为准。",
        "summary": "官方错误参考：PDF 附件可能因超过 100 页或 20MB、密码保护或文件无效而无法处理；页面范围读取需要 pdftoppm，缺少时提示安装 poppler-utils。恢复方式为用 Read 读取页面范围、用 pdftotext 等工具提取文本后按路径引用，或移除密码/从源应用重新导出有效 PDF。",
        "sources": [DOC_ERRORS],
        "attributes": {
            "concept": "PDF attachment limits and rendering dependency",
            "boundary": "记录公开页数/体积、密码/无效文件类别与渲染依赖；不建模 PDF 解析内部库结构。",
        },
    },
    {
        "id": "doc_error_beta_field_gateway_header_schema_mismatch",
        "class": "SecurityBoundary",
        "label": "Beta-only 字段被拒：网关丢弃 beta 头或转发到不兼容上游 schema 时的 Extra inputs 边界",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开协议兼容边界；beta 字段、头与工具搜索字段配对以网关协议文档为准。",
        "summary": "官方错误参考：context_management、defer_loading、tool_reference 等 beta-only 字段随 anthropic-beta 头发送；网关若只转发请求体而丢弃该头，API 会识别为未知字段；若把 Anthropic 格式请求体转发到 schema 不同的上游，也会拒绝这些字段。新版本可在被拒后去掉对应字段重试；网关应转发 beta 头，必要时用 CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1 关闭预发布能力。",
        "sources": [DOC_ERRORS, DOC_GATEWAY_PROTOCOL],
        "attributes": {
            "concept": "beta header body field gateway schema compatibility",
            "boundary": "本条是协议透传与 schema 兼容边界；不记录 beta 内部行为、未发布字段或私有请求算法。",
        },
    },
    {
        "id": "doc_error_mcp_tool_invalid_input_schema_exclusion",
        "class": "Protocol",
        "label": "MCP 工具无效 input_schema：JSON Schema draft 2020-12 与属性名模式校验，加载时排除",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开 MCP 工具 schema 校验边界；工具位置编号不是工具名，服务器日志用于定位。",
        "summary": "官方错误参考：请求中工具声明的 input_schema 未通过 API JSON Schema 校验时会拒绝整个请求；有效模式为 JSON Schema draft 2020-12，顶层属性名须匹配 ^[a-zA-Z0-9_.-]{1,64}$。Claude Code 加载服务器工具时会排除这类无效 schema 工具；仍触发时可检查功能标志到达状态、$schema 方言，或禁用对应 MCP 服务器并修复工具 schema。",
        "sources": [DOC_ERRORS, DOC_MCP],
        "attributes": {
            "concept": "MCP tool input schema validation exclusion",
            "boundary": "记录公开 schema 标准、命名模式与排除行为；不收录 MCP 服务器内部实现、私有工具定义或未发布协议扩展。",
        },
    },
    {
        "id": "doc_error_mcp_tool_name_128_char_exclusion_debug_log",
        "class": "Protocol",
        "label": "MCP 全限定工具名 128 字符上限：超长工具不发送给 Claude，其余工具继续可用",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开工具命名长度边界；debug 日志路径与会话 ID 属于本地诊断位置。",
        "summary": "官方错误参考：mcp__<server>__<tool> 全限定名超过 API 接受的 128 字符时，Claude Code 将该工具排除在发送给 Claude 的工具清单之外，同一服务器的其他工具继续工作。claude --debug 启动的会话会在 ~/.claude/debug/<session-id>.txt 写入被排除工具的名称与字符数；问题处理应缩短服务器名或工具名。",
        "sources": [DOC_ERRORS, DOC_MCP],
        "attributes": {
            "concept": "MCP fully qualified tool name length exclusion",
            "boundary": "128 字符为公开 API 命名边界；调试日志只记录本地路径类别，不保存日志内容、会话秘密或内部错误常量。",
        },
    },
]

relations = [
    {
        "source_id": "doc_runtime_error_reference_surface_scope",
        "source_label": "Runtime error reference: CLI, Desktop app and cloud sessions share the same wrapped CLI error and recovery catalog",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_error_retry_watchdog_unattended_capacity",
        "target_label": "Retry watchdog：无人值守会话在重试预算外继续等待 429/529 容量错误",
        "channel_or_note": "错误参考目录挂载自动重试看门狗策略条目。",
    },
    {
        "source_id": "doc_runtime_error_reference_surface_scope",
        "source_label": "Runtime error reference: CLI, Desktop app and cloud sessions share the same wrapped CLI error and recovery catalog",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_error_retry_countdown_reason_display",
        "target_label": "重试倒计时：Retrying in Ns · attempt x/y 与首条错误原因标签展示",
        "channel_or_note": "错误参考目录挂载重试状态展示条目。",
    },
    {
        "source_id": "doc_runtime_error_reference_surface_scope",
        "source_label": "Runtime error reference: CLI, Desktop app and cloud sessions share the same wrapped CLI error and recovery catalog",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_error_waiting_banner_local_20_seconds",
        "target_label": "Waiting for API response 横幅：20 秒无数据时提示等待，尚未判定请求失败",
        "channel_or_note": "错误参考目录挂载本地连接等待横幅条目。",
    },
    {
        "source_id": "doc_error_waiting_banner_local_20_seconds",
        "source_label": "Waiting for API response 横幅：20 秒无数据时提示等待，尚未判定请求失败",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_error_waiting_banner_gateway_45_seconds",
        "target_label": "网关等待横幅：ANTHROPIC_BASE_URL、Claude apps gateway 与 AWS base URL 连接 45 秒阈值",
        "channel_or_note": "本地等待横幅按连接类型挂载网关 45 秒阈值变体。",
    },
    {
        "source_id": "doc_runtime_error_reference_surface_scope",
        "source_label": "Runtime error reference: CLI, Desktop app and cloud sessions share the same wrapped CLI error and recovery catalog",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_error_request_body_32mb_separate_context_window",
        "target_label": "请求体 32MB 限制：独立于 token 上下文窗口的消息、图片与附件体积上限",
        "channel_or_note": "错误参考目录挂载请求体体积限制条目。",
    },
    {
        "source_id": "doc_error_request_body_32mb_separate_context_window",
        "source_label": "请求体 32MB 限制：独立于 token 上下文窗口的消息、图片与附件体积上限",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_error_image_size_dimension_limits",
        "target_label": "图片尺寸限制：单图最长边 8000px，多图上下文阈值 3000px",
        "channel_or_note": "请求体体积限制挂载图片像素尺寸阈值条目。",
    },
    {
        "source_id": "doc_error_image_size_dimension_limits",
        "source_label": "图片尺寸限制：单图最长边 8000px，多图上下文阈值 3000px",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_error_image_resize_failure_decode_boundary",
        "target_label": "图片缩放失败边界：处理不可用、文件头尺寸不可读、CMYK/动画 WebP/损坏像素解码失败",
        "channel_or_note": "图片尺寸条目受解码与缩放失败类别边界约束。",
    },
    {
        "source_id": "doc_error_request_body_32mb_separate_context_window",
        "source_label": "请求体 32MB 限制：独立于 token 上下文窗口的消息、图片与附件体积上限",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_error_pdf_attachment_pages_size_password_render_dependency",
        "target_label": "PDF 附件错误：100 页/20MB 上限、密码保护、无效文件与 pdftoppm 渲染依赖",
        "channel_or_note": "请求体体积限制挂载 PDF 附件限制与渲染依赖条目。",
    },
    {
        "source_id": "boundary_network",
        "source_label": "网络与外部服务边界",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_error_beta_field_gateway_header_schema_mismatch",
        "target_label": "Beta-only 字段被拒：网关丢弃 beta 头或转发到不兼容上游 schema 时的 Extra inputs 边界",
        "channel_or_note": "网络边界挂载 beta 请求头透传与上游 schema 兼容约束。",
    },
    {
        "source_id": "cap_mcp_tools",
        "source_label": "MCP 外部工具与上下文接入",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_error_mcp_tool_invalid_input_schema_exclusion",
        "target_label": "MCP 工具无效 input_schema：JSON Schema draft 2020-12 与属性名模式校验，加载时排除",
        "channel_or_note": "MCP 工具接入挂载无效 input_schema 排除规则。",
    },
    {
        "source_id": "cap_mcp_tools",
        "source_label": "MCP 外部工具与上下文接入",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_error_mcp_tool_name_128_char_exclusion_debug_log",
        "target_label": "MCP 全限定工具名 128 字符上限：超长工具不发送给 Claude，其余工具继续可用",
        "channel_or_note": "MCP 工具接入挂载全限定工具名长度排除规则。",
    },
    {
        "source_id": "doc_error_mcp_tool_invalid_input_schema_exclusion",
        "source_label": "MCP 工具无效 input_schema：JSON Schema draft 2020-12 与属性名模式校验，加载时排除",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_error_mcp_tool_name_128_char_exclusion_debug_log",
        "target_label": "MCP 全限定工具名 128 字符上限：超长工具不发送给 Claude，其余工具继续可用",
        "channel_or_note": "schema 排除规则与工具命名长度排除规则同属 MCP 工具加载校验。",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_instances = {item["id"]: item for item in ontology["instances"]}
    existing_relations = {
        (rel["source_id"], rel["relation"], rel["target_id"]): rel
        for rel in ontology["relations"]
    }

    added_instances = 0
    for item in instances:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in {x["label"].lower() for x in existing_instances.values()}:
            continue
        ontology["instances"].append(item)
        existing_instances[item["id"]] = item
        added_instances += 1

    added_relations = 0
    for rel in relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in existing_relations:
            continue
        source = existing_instances.get(rel["source_id"])
        target = existing_instances.get(rel["target_id"])
        if source is None or target is None:
            raise SystemExit(f"Relation endpoint missing: {key}")
        rel = dict(rel)
        rel.setdefault("source_label", source["label"])
        rel.setdefault("target_label", target["label"])
        ontology["relations"].append(rel)
        existing_relations[key] = rel
        added_relations += 1

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={added_instances} added_relations={added_relations}")
    print(f"total_instances={len(ontology['instances'])} total_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
