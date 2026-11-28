#!/usr/bin/env python3
"""45-minute ontology increment: 2.1.289 changelog concepts not already recorded."""
import json
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
SRC = "https://code.claude.com/docs/en/changelog"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = data["instances"]
relations = data["relations"]
existing_ids = {i["id"] for i in instances}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}
class_labels = {c["id"]: c.get("label", c["id"]) for c in data["ontology"]["classes"]}
rel_labels = {r["id"]: r["label"] for r in data["ontology"]["relation_types"]}

candidates = [
    {
        "id": "fix_compound_command_mod_approval_managed",
        "class": "PermissionMode",
        "label": "复合命令嵌套权限规则与用户安装 Mod 审批在托管机上的保持修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：deny/ask 规则作用于复合 shell 命令嵌套片段时，不再被用户安装 Mod 在受管机器上的审批覆盖；边界：只修复规则与 Mod 审批优先级，不改变命令沙箱隔离。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "permission-mod-approval"},
        "links": [
            ("integrates_with", "perm_compound_command", "复合命令拆分规则与 Mod 审批优先级配合"),
            ("integrates_with", "perm_hook_mod_rule_precedence", "规则、Hook 与 Mod 审批先后顺序适用本修复"),
            ("constrained_by", "boundary_permission_sandbox", "命令嵌套片段匹配结果仍受权限与沙箱边界约束"),
        ],
    },
    {
        "id": "fix_read_deny_symlink_ide_mention",
        "class": "PermissionMode",
        "label": "Read 拒绝规则覆盖 @提及与 IDE 符号链接选中文件",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Read deny 规则现适用于消息 @ 提及、IDE 中修改或选择的符号链接文件，避免经由链接路径绕过读取审批。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "permission-file-read"},
        "links": [
            ("integrates_with", "perm_symlink_path_matching", "符号链接请求路径与解析目标匹配规则覆盖该场景"),
            ("integrates_with", "tool_file_read", "Read 工具在 @提及与 IDE 选中文件上执行拒绝规则"),
            ("constrained_by", "boundary_permission_sandbox", "读取路径审批受权限与沙箱边界约束"),
        ],
    },
    {
        "id": "feat_plugin_code_pane_large_file_layout",
        "class": "Capability",
        "label": "插件代码面板大文件一次性最终宽度布局性能优化",
        "license_status": "changelog-derived",
        "summary": "2.1.289 改进：插件代码面板打开大文件时，按最终宽度只排列一次高亮视图，减少重复布局；边界：UI 渲染性能优化，不改变插件代码内容或权限。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-ui-performance"},
        "links": [
            ("integrates_with", "plugin_bundle", "优化作用于插件打包单元提供的代码面板视图"),
        ],
    },
    {
        "id": "fix_plugin_local_marketplace_stale_copy_reload",
        "class": "Capability",
        "label": "本地文件夹市场插件陈旧副本与符号链接 --plugin-dir 热重载修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：plugin list/eval/update 不再显示本地文件夹市场安装插件的陈旧副本；符号链接 --plugin-dir 的热重载恢复正常。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-marketplace-loader"},
        "links": [
            ("integrates_with", "plugin_marketplace", "本地文件夹市场条目的安装副本与刷新状态纳入修复"),
            ("integrates_with", "flag_plugin_dir", "--plugin-dir 符号链接目录的热重载路径纳入修复"),
            ("integrates_with", "plugin_load_layers", "磁盘缓存与会话加载层不再保留陈旧插件副本"),
        ],
    },
    {
        "id": "fix_installed_mods_upgrade_first_session_load",
        "class": "Capability",
        "label": "升级后首个会话已安装 Mod 未加载修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：安装的 Mod 不再在版本升级后的第一个会话缺失；边界：加载时序修复，不扩大 Mod 可修改行为的授权范围。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "mod-loading"},
        "links": [
            ("integrates_with", "feat_mods", "修复作用于 Claude Mods 的会话加载链路"),
            ("integrates_with", "plugin_load_layers", "升级后磁盘清单、缓存与会话加载层需一致恢复已安装 Mod"),
        ],
    },
    {
        "id": "fix_plugin_managed_mcp_signin_description_guard",
        "class": "SecurityBoundary",
        "label": "用户插件不得改写组织托管 MCP 服务器登录工具描述守卫",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：阻止用户安装插件改写组织托管 MCP 服务器 sign-in 工具的描述；边界：托管配置与第三方插件内容隔离，修复不披露或复制任何凭证。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "managed-mcp-tool-isolation"},
        "links": [
            ("integrates_with", "mcp_protocol", "隔离对象为 MCP 服务器及其登录工具对象"),
            ("integrates_with", "plugin_bundle", "用户插件对托管 MCP 工具描述的修改被边界拦截"),
            ("constrained_by", "boundary_permission_sandbox", "托管 MCP 工具与第三方插件之间的隔离受权限边界约束"),
        ],
    },
    {
        "id": "fix_bash_env_prefix_permission_rule",
        "class": "PermissionMode",
        "label": "Bash 环境变量前缀与裸赋值命令的权限规则匹配修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：沙箱自动允许命令时，Bash deny/ask 规则不再漏掉环境变量前缀带展开值（如 TZ=\"$HOME\" rm -rf build）或命令前裸变量赋值所包裹的命令；边界：只修正命令前缀匹配，不改变自动允许策略本身。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "permission-bash-prefix"},
        "links": [
            ("integrates_with", "tool_bash", "规则匹配作用于 Bash 命令及其前缀解析"),
            ("integrates_with", "perm_hook_mod_rule_precedence", "命令前缀规则与 Hook/Mod 审批优先级保持一致"),
            ("constrained_by", "boundary_permission_sandbox", "自动允许沙箱策略与命令审批边界共同约束该匹配行为"),
        ],
    },
    {
        "id": "fix_plugin_validate_marketplace_manifest_skip",
        "class": "Capability",
        "label": "plugin validate 同目录市场清单导致插件被跳过与误报修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：插件目录同时包含 marketplace 清单时，claude plugin validate 不再跳过该插件；同时修正 Anthropic 市场自有插件误判，以及 --json 中干净 plugin.json 的误报。",
        "sources": [SRC],
        "attributes": {"version": "2.1.289", "area": "plugin-validation"},
        "links": [
            ("integrates_with", "plugin_manifest", "校验同时识别 plugin.json 与同目录 marketplace 清单"),
            ("integrates_with", "plugin_marketplace", "市场清单存在时保留对插件本体的校验"),
            ("integrates_with", "feat_mcp_validate_checks", "插件校验流程与既有 MCP 配置校验检查同属加载前检查"),
        ],
    },
]

added_instances = 0
added_relations = 0
by_id = {i["id"]: i for i in instances}

for item in candidates:
    if item["id"] in existing_ids:
        continue
    links = item.pop("links")
    instances.append(item)
    existing_ids.add(item["id"])
    by_id[item["id"]] = item
    added_instances += 1

    class_triple = ("class:" + item["class"], "instance_of", item["id"])
    if class_triple not in existing_triples:
        relations.append({
            "source_id": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": item["id"],
            "target_label": item["label"],
            "source_label": class_labels.get(item["class"], item["class"]),
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        existing_triples.add(class_triple)
        added_relations += 1

    for relation, target_id, note in links:
        if target_id not in by_id:
            raise SystemExit(f"missing anchor instance: {target_id} for {item['id']}")
        triple = (item["id"], relation, target_id)
        if triple in existing_triples:
            continue
        relations.append({
            "source_id": item["id"],
            "relation": relation,
            "relation_label": rel_labels[relation],
            "target_id": target_id,
            "target_label": by_id[target_id]["label"],
            "source_label": item["label"],
            "channel_or_note": note,
        })
        existing_triples.add(triple)
        added_relations += 1

fd, tmp = tempfile.mkstemp(dir=ROOT, suffix=".json")
with open(fd, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
Path(tmp).replace(ONTOLOGY)

print(f"added instances={added_instances} added relations={added_relations}")
print(f"total instances={len(instances)} relations={len(relations)} boundaries={len(data['boundaries'])}")
