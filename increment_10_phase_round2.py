#!/usr/bin/env python3
"""10-minute phase: controlled, deduplicated addition of official changelog concepts.

Reads the latest ABox, rejects duplicate IDs and triples, attaches every new
instance to an existing anchor, and writes only the formal JSON. Build, reasoner,
formal RDF, Wiki and static-query regeneration are handled by the phase runner.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

CHANGELOG = "https://code.claude.com/docs/en/changelog"
TOOLS = "https://code.claude.com/docs/en/tools-reference"
SETTINGS = "https://code.claude.com/docs/en/settings"
MCP = "https://code.claude.com/docs/en/mcp"

# id, class, label, license, summary, sources, anchor, relation, note
NEW: list[tuple[str, str, str, str, str, list[str], str, str, str]] = [
    (
        "entry_2_1_331_notebook_add_cell_to_chat",
        "Tool",
        "Notebook 单元格菜单：Add Cell to Chat 附带输出或错误",
        "official-document-derived-entry",
        "VS Code Notebook 单元格菜单提供 Add Cell to Chat；附加单元格时连同其输出或错误信息一起进入聊天输入，供后续对话引用。",
        [CHANGELOG, TOOLS],
        "tool_notebook_edit",
        "integrates_with",
        "该入口是 NotebookEdit 编辑工具在 IDE 聊天面板中的附加动作；不把单元格输出内容作为本体事实。",
    ),
    (
        "entry_2_1_331_vscode_fix_with_claude_quickfix",
        "Surface",
        "VS Code Test Peek / Test Results：Fix with Claude Code 快速修复入口",
        "official-document-derived-entry",
        "测试窥视面板与 Test Results 视图中的错误、警告和失败测试提供 Fix with Claude Code 快速修复动作；问题文本进入聊天框，由代理继续处理。",
        [CHANGELOG, TOOLS],
        "surface_vscode",
        "exposes",
        "入口属于 VS Code 测试视图与 Claude Code 聊天面板的集成；测试结果本身不由本体解释为代码缺陷。",
    ),
    (
        "entry_2_1_331_vscode_source_control_add_to_chat",
        "Surface",
        "VS Code Source Control：变更文件右键 Add to Chat",
        "Surface",
        "Source Control 视图中变更文件的右键菜单提供 Add to Chat；选中文件被 @ 提及到聊天输入，便于把代码变更上下文带入后续请求。",
        [CHANGELOG, TOOLS],
        "surface_vscode",
        "exposes",
        "文件选择动作挂载到既有 VS Code 表面；不推断文件之间的依赖或修改排名。",
    ),
    (
        "entry_2_1_331_vscode_merge_conflict_resolve_command",
        "Surface",
        "VS Code 合并冲突：编辑器标题与 Merge Changes 组的 Resolve Merge Conflicts",
        "official-document-derived-entry",
        "存在合并冲突的文件在编辑器标题和 Source Control 的 Merge Changes 组提供 Resolve Merge Conflicts 命令，引导处理冲突文件。",
        [CHANGELOG, TOOLS],
        "surface_vscode",
        "exposes",
        "命令入口属于 IDE 版本控制集成；冲突解决方案与文件内容不纳入本体事实。",
    ),
    (
        "entry_2_1_330_vscode_fork_after_last_reply",
        "Session",
        "VS Code /fork：在最后一条回复之后分叉会话",
        "official-document-derived-entry",
        "VS Code 提供 /fork 命令，在会话最后一条回复之后创建分叉；分叉会话保留既有对话上下文，并从分叉点继续尝试另一路线。",
        [CHANGELOG],
        "session_resume",
        "integrates_with",
        "分叉动作挂载到既有会话恢复/分支边界；不记录分叉后的对话内容。",
    ),
    (
        "entry_2_1_330_vscode_workflows_open_agent_map",
        "Tool",
        "VS Code /workflows：打开运行中工作流的代理地图",
        "official-document-derived-entry",
        "VS Code 的 /workflows 命令打开代理地图，展示正在运行的工作流及其代理状态；与既有 Workflow 动态工作流工具组对应。",
        [CHANGELOG],
        "tool_workflow",
        "exposes",
        "命令是工作流工具在 IDE 中的查看入口；地图中的代理状态由运行时生成，本体不固化瞬时状态。",
    ),
    (
        "entry_2_1_327_status_broken_configuration_files",
        "Capability",
        "/status：损坏代理、技能、命令、输出样式文件与按键/沙箱/规则/钩子匹配清单",
        "official-document-derived-entry",
        "/status 列出损坏的 agent、skill、command、output style 文件，按键绑定错误、不可用沙箱、被忽略的权限设置，以及永不匹配的 Hook matcher；用于诊断配置加载问题。",
        [CHANGELOG, SETTINGS],
        "cap_codebase_understanding",
        "integrates_with",
        "诊断清单挂载到既有配置/代码库理解能力；只记录配置检查范围，不保存具体报错文本。",
    ),
    (
        "entry_2_1_327_tui_classic_renderer_name",
        "Surface",
        "/tui classic：非全屏渲染器名称；/tui default 仍可用",
        "official-document-derived-entry",
        "终端界面提供 /tui classic 作为非全屏渲染器名称；/tui default 命令仍然可用，用于切换默认渲染模式。",
        [CHANGELOG, SETTINGS],
        "surface_vscode",
        "integrates_with",
        "渲染器命名属于终端/IDE 表面配置；不记录内部 TUI 实现或像素布局。",
    ),
    (
        "entry_2_1_328_mcp_tool_hook_on_failure_block",
        "HookEvent",
        "mcp_tool Hook：onFailure=block 在调用失败时阻断动作",
        "official-document-derived-entry",
        "mcp_tool Hook 与 command、HTTP Hook 一样支持 onFailure: block；Hook 调用失败时阻断对应动作，避免在失败未处理时继续执行。",
        [CHANGELOG, MCP],
        "hook_pre_tool_use",
        "constrained_by",
        "失败阻断策略属于 Hook 执行边界；Hook 处理器类型、命令与第三方服务条款分别建模。",
    ),
    (
        "entry_2_1_328_otel_exporter_missing_endpoint_notice",
        "IntegrationArtifact",
        "OTel 导出器无端点：/status 与 claude doctor 提示数据可能丢失",
        "official-document-derived-entry",
        "OpenTelemetry 导出器缺少端点时，/status 与 claude doctor 给出通知，说明遥测数据很可能丢失；该检查属于可观测性配置诊断。",
        [CHANGELOG],
        "feat_otel_gen_ai_usage_model_operation_spans",
        "constrained_by",
        "端点缺失提示挂载到既有 OTel 用量/模型事件工件；不记录遥测载荷或导出地址。",
    ),
    (
        "entry_2_1_328_deferred_tool_resume_disable_env",
        "SecurityBoundary",
        "CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME：阻止宿主恢复 Hook 延迟的工具调用",
        "official-document-derived-entry",
        "该环境变量允许宿主停止 claude -p --resume 与 --continue 继续执行被 Hook 延迟的工具调用；用于控制恢复会话中挂起工具动作的续跑边界。",
        [CHANGELOG, SETTINGS],
        "session_resume",
        "constrained_by",
        "环境变量是会话恢复与 Hook 延迟工具之间的安全边界；不绕过权限规则或组织策略。",
    ),
    (
        "entry_2_1_329_mcp_remote_server_message_error_row",
        "Protocol",
        "/mcp 服务器页：远程 HTTP MCP 拒绝连接时的 Server message JSON-RPC 错误行",
        "official-document-derived-entry",
        "远程 HTTP MCP Server 拒绝连接时，/mcp 服务器页面显示 Server message 行，展示 JSON-RPC 错误消息；用于区分连接失败与服务器未提供工具。",
        [CHANGELOG, MCP],
        "mcp_protocol",
        "integrates_with",
        "错误展示属于 MCP 连接诊断；JSON-RPC 错误载荷只作为边界提示，不纳入本体事实三元组。",
    ),
    (
        "entry_2_1_329_marketplace_auto_update_status_row",
        "Plugin",
        "/status：Marketplace auto-update 行列出托管市场及其不自动更新原因",
        "official-document-derived-entry",
        "/status 的 Marketplace auto-update 行命名受托管且不自动更新的插件市场，并说明原因；该状态用于市场更新策略诊断。",
        [CHANGELOG],
        "plugin_marketplace",
        "integrates_with",
        "市场更新状态挂载到既有插件市场工件；不推断市场排名、许可证或插件兼容性。",
    ),
    (
        "entry_2_1_326_managed_mcp_mid_session_addition_stop_message",
        "Capability",
        "会话中途新增 managed-mcp.json：MCP 服务器停止加载并说明原因",
        "official-document-derived-entry",
        "管理员在会话运行期间添加 managed-mcp.json 时，MCP 服务器会停止加载并给出原因；完整生效需重启打开中的会话。",
        [CHANGELOG, MCP],
        "mcp_managed_config",
        "constrained_by",
        "中途配置变更边界挂载到既有托管 MCP 配置；托管策略文本与服务器名单不写入本体。",
    ),
    (
        "entry_2_1_323_plugin_engines_claude_code_version_range",
        "Plugin",
        "plugin.json engines[\"claude-code\"]：版本范围外插件不安装、更新或加载",
        "official-document-derived-entry",
        "插件清单 engines[\"claude-code\"] 声明兼容版本范围；范围外插件不会被安装、更新或加载，安装与更新选择最适合的最新版本。",
        [CHANGELOG],
        "feat_plugin_optional_dependencies",
        "constrained_by",
        "引擎版本范围属于插件清单兼容性边界；插件自身源码、依赖许可证与服务条款另行核对。",
    ),
    (
        "entry_2_1_323_artifact_docx_asset_upload",
        "Tool",
        "Artifact 工具支持 .docx 资产上传",
        "official-document-derived-entry",
        "Artifact 工具的资产上传范围新增 .docx 文档；文档作为附件资产发布，其内容与生成过程不属于本体结构事实。",
        [CHANGELOG, TOOLS],
        "tool_artifact",
        "exposes",
        "资产格式能力挂载到既有 Artifact 工具；不记录文件内部段落、表格或样式。",
    ),
    (
        "entry_2_1_321_remote_control_settings_file_argument",
        "Product",
        "claude remote-control --settings：为启动的每个会话应用设置文件",
        "official-document-derived-entry",
        "claude remote-control 支持 --settings <file>；该设置文件应用到其启动的每个会话。文件变更后，在重启 remote-control 之前不会启动新会话。",
        [CHANGELOG],
        "claude_code_ide_extensions",
        "integrates_with",
        "参数属于 Remote Control 表面与会话设置作用域；设置文件内容不纳入本体。",
    ),
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in data["instances"]}
    relations = {
        (item["source_id"], item["relation"], item["target_id"]): item
        for item in data["relations"]
    }

    added_instances = 0
    added_relations = 0
    relation_labels = {item["id"]: item["label"] for item in data["ontology"]["relation_types"]}

    for instance_id, class_id, label, license_status, summary, sources, anchor, relation, note in NEW:
        if instance_id in instances:
            continue
        if anchor not in instances:
            raise SystemExit(f"missing anchor {anchor} for {instance_id}")

        instance = {
            "id": instance_id,
            "class": class_id,
            "label": label,
            "license_status": license_status,
            "summary": summary,
            "sources": sources,
            "attributes": {
                "origin": "official-public-docs",
                "topic": instance_id,
                "anchor": anchor,
            },
        }
        instances[instance_id] = instance
        added_instances += 1

        class_triple = ("class:" + class_id, "instance_of", instance_id)
        if class_triple not in relations:
            data["relations"].append(
                {
                    "source_id": "class:" + class_id,
                    "source_label": class_id,
                    "relation": "instance_of",
                    "relation_label": "instance of",
                    "target_id": instance_id,
                    "target_label": label,
                    "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
                }
            )
            relations[class_triple] = data["relations"][-1]
            added_relations += 1

        business_triple = (instance_id, relation, anchor)
        if business_triple in relations:
            continue
        anchor_instance = instances[anchor]
        data["relations"].append(
            {
                "source_id": instance_id,
                "source_label": label,
                "relation": relation,
                "relation_label": relation_labels.get(relation, relation),
                "target_id": anchor,
                "target_label": anchor_instance["label"],
                "channel_or_note": note,
            }
        )
        relations[business_triple] = data["relations"][-1]
        added_relations += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"added instances={added_instances} relations={added_relations} "
        f"total instances={len(data['instances'])} relations={len(data['relations'])} "
        f"boundaries={len(data['boundaries'])}"
    )


if __name__ == "__main__":
    main()
