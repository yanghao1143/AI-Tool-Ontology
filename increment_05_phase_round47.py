#!/usr/bin/env python3
"""05-minute phase round 47: merge verified official Agent SDK configuration and migration entries."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_CONFIG = "https://code.claude.com/docs/en/agent-sdk/configuration.md"
DOC_MIGRATION = "https://code.claude.com/docs/en/agent-sdk/migration-guide.md"
DOC_CACHE = "https://code.claude.com/docs/en/prompt-caching.md"

instances = [
    {
        "id": "doc_sdk_config_options_object_session",
        "class": "AgentSDK",
        "label": "Agent SDK options 对象：会话启动参数组合入口",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开 SDK 配置文档；options 字段的类型与默认值以 TypeScript/Python 参考页为准。",
        "summary": "官方配置文档：query() 调用接受 Options（TypeScript）或 ClaudeAgentOptions（Python）对象；每个字段可选，未传 options 时使用 SDK 默认配置。配置同时来自设置文件、环境变量与传入的 options 对象。",
        "sources": [DOC_CONFIG],
        "attributes": {
            "concept": "session options object",
            "language_types": ["Options", "ClaudeAgentOptions"],
            "boundary": "本条只记录公开配置入口；不推断 options 合并算法内部实现。",
        },
    },
    {
        "id": "doc_sdk_config_setting_sources_files",
        "class": "Capability",
        "label": "settingSources / setting_sources：用户、项目与本地设置文件加载来源",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开设置来源控制；空列表隔离文件系统设置，不等于关闭运行期传入的全部输入。",
        "summary": "官方配置文档：settingSources（TypeScript）或 setting_sources（Python）控制用户、项目、本地三类文件系统来源；设置文件与 CLAUDE.md 文件经这些来源加载。传入空列表可禁用这些文件系统来源。",
        "sources": [DOC_CONFIG],
        "attributes": {
            "concept": "filesystem settings source selection",
            "boundary": "来源隔离不覆盖官方文档另行说明的输入；托管策略设置排序边界以设置优先级文档为准。",
        },
    },
    {
        "id": "doc_sdk_config_fallback_model_chain",
        "class": "ModelService",
        "label": "fallbackModel / fallback_model：主模型过载或不可用时的备份模型链",
        "license_status": "proprietary-model-weights-not-published",
        "permissions": "公开模型选择配置；备份模型可用性与计费按账号、模型服务和官方模型配置文档判断。",
        "summary": "官方配置文档：设置 fallbackModel（TypeScript）或 fallback_model（Python）命名备份模型；主模型过载或不可用时会话切换到备份，每个用户回合开始重试主模型，恢复后回到主模型。该选项接受单个模型或以逗号分隔的备份列表。",
        "sources": [DOC_CONFIG],
        "attributes": {
            "concept": "model fallback chain",
            "boundary": "记录公开备份切换行为；不收录未公开模型代号、路由算法或容量调度细节。",
        },
    },
    {
        "id": "doc_sdk_config_env_option_language_merge_boundary",
        "class": "SecurityBoundary",
        "label": "SDK env 选项：TypeScript 替换子进程环境，Python 在继承环境上合并覆盖",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开进程环境传递边界；API 密钥等敏感变量只记录为环境输入类别，不保存任何密钥值。",
        "summary": "官方配置文档：env 选项为运行会话的 Claude Code 进程设置环境变量。TypeScript 的 env 替换子进程环境；Python SDK 将传入值合并到继承环境并覆盖同名继承变量。TypeScript 需显式展开 process.env 才能保留 PATH、HOME 与 ANTHROPIC_API_KEY 等继承变量。",
        "sources": [DOC_CONFIG],
        "attributes": {
            "concept": "per-session environment merge boundary",
            "boundary": "本条不建模环境变量解析顺序以外的凭据存储，也不记录任何令牌或密钥常量。",
        },
    },
    {
        "id": "doc_sdk_config_cwd_working_directory_resolution",
        "class": "Capability",
        "label": "cwd：会话工作目录决定项目设置、技能发现与会话存储归属",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开工作目录配置；目录访问与附加目录授权仍受权限规则约束。",
        "summary": "官方配置文档：cwd 指定会话运行目录；未设置时使用调用进程的工作目录。SDK 没有 cwd setter，更换目录需以该 cwd 另启会话。Claude Code 依据工作目录确定项目设置与 Hooks、技能发现位置，以及存储会话所属项目。",
        "sources": [DOC_CONFIG],
        "attributes": {
            "concept": "working directory resolution",
            "boundary": "cwd 不等同于附加目录授权；工作目录外文件访问需走 additionalDirectories / add_dirs 权限规则。",
        },
    },
    {
        "id": "doc_sdk_config_mid_session_setters_runtime_settings",
        "class": "AgentSDK",
        "label": "流式会话中途配置：setModel、setPermissionMode 与运行期设置更新方法",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开运行期配置方法；权限模式切换仍遵守官方权限审批与模式边界。",
        "summary": "官方配置文档：流式输入会话运行中可切换模型与权限模式。TypeScript 在 query() 返回对象上调用方法，Python 在 ClaudeSDKClient 上调用；两侧均有 setModel()/set_model() 与 setPermissionMode()/set_permission_mode()。TypeScript 另有 applyFlagSettings() 应用运行期标志设置，以及 updateSettings() 写入允许清单中的设置键。",
        "sources": [DOC_CONFIG],
        "attributes": {
            "concept": "mid-session configuration setters",
            "boundary": "updateSettings 只写官方允许清单来源与键；运行期持久化范围以对应 SDK 参考页为准。",
        },
    },
    {
        "id": "doc_sdk_migration_typescript_package_name",
        "class": "RepositoryArtifact",
        "label": "Claude Agent SDK TypeScript/JS 包 @anthropic-ai/claude-agent-sdk（旧 @anthropic-ai/claude-code）",
        "license_status": "mixed-source-verify-license",
        "permissions": "公开迁移文档记录的包名与导入名；仓库许可证须以实际包内 LICENSE 文件核对。",
        "summary": "官方迁移指南：TypeScript/JavaScript 项目从旧包 @anthropic-ai/claude-code 迁移到 @anthropic-ai/claude-agent-sdk；卸载旧包、安装新包、更新导入语句，并同步替换 package.json 中的包名与版本范围。",
        "sources": [DOC_MIGRATION],
        "attributes": {
            "old_package": "@anthropic-ai/claude-code",
            "new_package": "@anthropic-ai/claude-agent-sdk",
            "boundary": "包名迁移事实不等于许可证变更；开源范围与专有 CLI/模型服务边界仍分别核对。",
        },
    },
    {
        "id": "doc_sdk_migration_python_package_name",
        "class": "RepositoryArtifact",
        "label": "Claude Agent SDK Python 包 claude-agent-sdk（旧 claude-code-sdk）",
        "license_status": "mixed-source-verify-license",
        "permissions": "公开迁移文档记录的 PyPI 包名与模块导入名；许可证以 Python 包内 LICENSE 为准。",
        "summary": "官方迁移指南：Python 项目从 claude-code-sdk 迁移到 claude-agent-sdk；卸载旧包、安装新包，将 claude_code_sdk 导入替换为 claude_agent_sdk，并更新 requirements.txt 或 pyproject.toml。",
        "sources": [DOC_MIGRATION],
        "attributes": {
            "old_package": "claude-code-sdk",
            "new_package": "claude-agent-sdk",
            "boundary": "记录公开包与模块改名；不推断内部模块结构、私有 API 或未发布版本号。",
        },
    },
    {
        "id": "doc_sdk_migration_python_options_type_rename",
        "class": "AgentSDK",
        "label": "Python 迁移：ClaudeCodeOptions 改名为 ClaudeAgentOptions",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开类型名迁移；类型字段语义以当前 Python SDK 参考为准。",
        "summary": "官方迁移指南：Python SDK 类型 ClaudeCodeOptions 已改名为 ClaudeAgentOptions；迁移时同步替换导入与实例化代码。该 breaking change 出现在迁移自 Claude Code SDK 的 v0.1.0 隔离与显式配置调整中。",
        "sources": [DOC_MIGRATION],
        "attributes": {
            "old_type": "ClaudeCodeOptions",
            "new_type": "ClaudeAgentOptions",
            "boundary": "只记录公开类型重命名；不建模类型内部私有字段或未公开兼容层。",
        },
    },
    {
        "id": "doc_sdk_migration_system_prompt_explicit_preset_boundary",
        "class": "SecurityBoundary",
        "label": "Agent SDK v0.1.0 起默认使用最小系统提示；Claude Code 预设需显式请求",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开系统提示默认值边界；自定义提示与预设选择不改变模型服务专有边界。",
        "summary": "官方迁移指南：SDK 不再默认使用 Claude Code 系统提示；v0.1.0 后默认最小系统提示。要恢复旧行为需在 options 中显式请求 claude_code 预设，或传入自定义系统提示。",
        "sources": [DOC_MIGRATION],
        "attributes": {
            "concept": "system prompt preset boundary",
            "boundary": "记录公开默认与预设入口；不收录系统提示内部文本、未公开指令或提示构造算法。",
        },
    },
    {
        "id": "doc_sdk_migration_settings_sources_default_current_behavior",
        "class": "PermissionBoundary",
        "label": "迁移指南：省略 settingSources 当前加载用户、项目与本地文件系统设置",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开默认加载行为；隔离部署可显式传入空列表。",
        "summary": "官方迁移指南：v0.1.0 曾短暂改为不加载文件系统设置，随后回退；当前省略 settingSources 会加载用户、项目、本地设置文件、CLAUDE.md 文件与自定义命令，行为对齐 CLI。要隔离文件系统设置，需传入空来源列表；CI/CD、部署应用、测试与多租户环境是重要隔离场景。",
        "sources": [DOC_MIGRATION],
        "attributes": {
            "concept": "settings source default behavior after revert",
            "boundary": "Python SDK 0.1.59 及更早版本曾把空列表等同省略；依赖空列表隔离前需核对官方版本说明。",
        },
    },
    {
        "id": "doc_prompt_cache_mid_session_model_switch_invalidation",
        "class": "MemoryContext",
        "label": "会话中途切换模型使下一次请求以未缓存全量对话重新计算",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "公开缓存失效规则；缓存命中、TTL 与费用以模型服务和官方提示缓存文档为准。",
        "summary": "官方提示缓存文档：每个模型有独立提示缓存；会话中途切换模型后，下一次请求在新模型下按未缓存状态重新计算完整对话。自动模型 fallback 也属于模型切换；本条只记录公开失效边界，不推断缓存前缀构造或服务端存储细节。",
        "sources": [DOC_CACHE],
        "attributes": {
            "concept": "model-switch cache invalidation",
            "boundary": "缓存作用域、TTL、子代理缓存与禁用环境变量另由既有缓存条目和官方参考页记录。",
        },
    },
]

relations = [
    {
        "source_id": "agent_sdk_typescript",
        "source_label": "Claude Agent SDK (TypeScript)",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_sdk_config_options_object_session",
        "target_label": "Agent SDK options 对象：会话启动参数组合入口",
        "channel_or_note": "TypeScript SDK 挂载 Options 配置入口；Python 对应类型在同一配置概念下分开记录。",
    },
    {
        "source_id": "agent_sdk_python",
        "source_label": "Claude Agent SDK (Python wrapper)",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_sdk_config_options_object_session",
        "target_label": "Agent SDK options 对象：会话启动参数组合入口",
        "channel_or_note": "Python SDK 挂载 ClaudeAgentOptions 配置入口。",
    },
    {
        "source_id": "doc_sdk_config_options_object_session",
        "source_label": "Agent SDK options 对象：会话启动参数组合入口",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_config_setting_sources_files",
        "target_label": "settingSources / setting_sources：用户、项目与本地设置文件加载来源",
        "channel_or_note": "options 配置挂载文件系统设置来源选择项。",
    },
    {
        "source_id": "doc_sdk_config_options_object_session",
        "source_label": "Agent SDK options 对象：会话启动参数组合入口",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_config_fallback_model_chain",
        "target_label": "fallbackModel / fallback_model：主模型过载或不可用时的备份模型链",
        "channel_or_note": "options 配置挂载备份模型链选择项。",
    },
    {
        "source_id": "doc_sdk_config_options_object_session",
        "source_label": "Agent SDK options 对象：会话启动参数组合入口",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_sdk_config_env_option_language_merge_boundary",
        "target_label": "SDK env 选项：TypeScript 替换子进程环境，Python 在继承环境上合并覆盖",
        "channel_or_note": "env 配置受语言间环境合并差异边界约束。",
    },
    {
        "source_id": "doc_sdk_config_options_object_session",
        "source_label": "Agent SDK options 对象：会话启动参数组合入口",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_config_cwd_working_directory_resolution",
        "target_label": "cwd：会话工作目录决定项目设置、技能发现与会话存储归属",
        "channel_or_note": "options 配置挂载 cwd 工作目录解析项。",
    },
    {
        "source_id": "sdk_cap_sessions",
        "source_label": "SDK 会话持久与恢复能力",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_sdk_config_mid_session_setters_runtime_settings",
        "target_label": "流式会话中途配置：setModel、setPermissionMode 与运行期设置更新方法",
        "channel_or_note": "会话能力挂载流式输入运行期模型、权限模式与设置更新方法。",
    },
    {
        "source_id": "doc_sdk_migration_typescript_package_name",
        "source_label": "Claude Agent SDK TypeScript/JS 包 @anthropic-ai/claude-agent-sdk（旧 @anthropic-ai/claude-code）",
        "relation": "depends_on",
        "relation_label": "依赖",
        "target_id": "agent_sdk_typescript",
        "target_label": "Claude Agent SDK (TypeScript)",
        "channel_or_note": "TS/JS 分发制品挂载 TypeScript Agent SDK 实现。",
    },
    {
        "source_id": "doc_sdk_migration_python_package_name",
        "source_label": "Claude Agent SDK Python 包 claude-agent-sdk（旧 claude-code-sdk）",
        "relation": "depends_on",
        "relation_label": "依赖",
        "target_id": "agent_sdk_python",
        "target_label": "Claude Agent SDK (Python wrapper)",
        "channel_or_note": "Python 分发制品挂载 Python Agent SDK 包装层。",
    },
    {
        "source_id": "agent_sdk_python",
        "source_label": "Claude Agent SDK (Python wrapper)",
        "relation": "exposes",
        "relation_label": "提供能力",
        "target_id": "doc_sdk_migration_python_options_type_rename",
        "target_label": "Python 迁移：ClaudeCodeOptions 改名为 ClaudeAgentOptions",
        "channel_or_note": "Python SDK 挂载公开选项类型重命名迁移条目。",
    },
    {
        "source_id": "agent_sdk_typescript",
        "source_label": "Claude Agent SDK (TypeScript)",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_sdk_migration_system_prompt_explicit_preset_boundary",
        "target_label": "Agent SDK v0.1.0 起默认使用最小系统提示；Claude Code 预设需显式请求",
        "channel_or_note": "TypeScript SDK 受默认最小系统提示与显式预设边界约束。",
    },
    {
        "source_id": "agent_sdk_python",
        "source_label": "Claude Agent SDK (Python wrapper)",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_sdk_migration_system_prompt_explicit_preset_boundary",
        "target_label": "Agent SDK v0.1.0 起默认使用最小系统提示；Claude Code 预设需显式请求",
        "channel_or_note": "Python SDK 受同一系统提示默认与预设选择边界约束。",
    },
    {
        "source_id": "doc_sdk_config_setting_sources_files",
        "source_label": "settingSources / setting_sources：用户、项目与本地设置文件加载来源",
        "relation": "constrained_by",
        "relation_label": "受边界约束",
        "target_id": "doc_sdk_migration_settings_sources_default_current_behavior",
        "target_label": "迁移指南：省略 settingSources 当前加载用户、项目与本地文件系统设置",
        "channel_or_note": "设置来源选择受迁移回退后的当前默认加载行为边界约束。",
    },
    {
        "source_id": "doc_sdk_config_fallback_model_chain",
        "source_label": "fallbackModel / fallback_model：主模型过载或不可用时的备份模型链",
        "relation": "integrates_with",
        "relation_label": "集成",
        "target_id": "doc_prompt_cache_mid_session_model_switch_invalidation",
        "target_label": "会话中途切换模型使下一次请求以未缓存全量对话重新计算",
        "channel_or_note": "模型切换（含 fallback 切换）挂载提示缓存失效公开规则。",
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
