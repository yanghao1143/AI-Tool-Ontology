#!/usr/bin/env python3
import json
from pathlib import Path

p = Path("claude_code_ontology.json")
d = json.loads(p.read_text(encoding="utf-8"))
inst = d["instances"]
rel = d["relations"]
ids = {i["id"] for i in inst}
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}
src = "https://code.claude.com/docs/en/changelog"
class_labels = {c["id"]: c["label"] for c in d["ontology"]["classes"]}
rel_labels = {r["id"]: r["label"] for r in d["ontology"]["relation_types"]}

new = [
    {
        "id": "fix_terminal_code_block_render_freeze",
        "class": "Surface",
        "label": "短代码块未闭合 script 标签与深层 ${} 替换导致渲染冻结修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：含大量未闭合 <script> 标签或深层嵌套 ${} 替换的短代码块，不再冻结终端；同一渲染缺陷也修复已发布 Artifact 页面在读者浏览器标签页中的崩溃。边界：仅修正界面文本渲染，不改变代码块内容、模型输出或 Artifact 数据。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "rendering", "surface": "terminal"},
    },
    {
        "id": "fix_plugin_async_handler_session_end",
        "class": "Plugin",
        "label": "插件界面处理器异步抛错结束监督/后台会话修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：插件 on-screen handler 异步抛错时，不再结束监督会话与后台会话。边界：隔离插件界面异常，不授予插件中断会话生命周期的权限。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "plugin-ui-error-boundary"},
    },
    {
        "id": "fix_plugin_pane_invalid_url_render",
        "class": "Plugin",
        "label": "插件面板 localhost、@路径、大写主机与 file: 路径空白渲染修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：链接使用 localhost、路径中的 @、大写主机名或 file: 路径时，插件面板不再绘制空白。边界：只修正链接渲染识别；不安全文件或网络访问仍受既有插件与权限策略约束。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "plugin-pane-url-rendering"},
    },
    {
        "id": "fix_mod_client_fault_isolation",
        "class": "Plugin",
        "label": "Mod Client 绘制失败独立隔离并触发 ui.fault",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Mod Client 在绘制期间失败时只隔离自身，不再拖垮周围 Mod 绘制；失败以 ui.fault 形式暴露。边界：故障隔离作用于界面组件，不改变 Mod 的后台逻辑或数据访问范围。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "mod-ui-fault-boundary"},
    },
    {
        "id": "fix_mod_region_growth_interface_error",
        "class": "Plugin",
        "label": "无高度 Mod 区域持续增长导致接口错误结束会话修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：未保留高度的插件区域持续增长时，不再引发 unrecoverable interface error 并结束会话。边界：修正布局尺寸边界处理，不扩展插件可写入的界面区域。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "mod-layout-lifecycle"},
    },
    {
        "id": "fix_vscode_new_conversation_view_scope",
        "class": "Surface",
        "label": "VS Code 新建会话快捷键只作用于当前 Claude 视图修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Cmd/Ctrl+N 新建对话只在当前可见 Claude 视图开始会话，不再向每个可见 Claude 视图都启动对话。边界：修正快捷键视图归属，不改变会话隔离或权限模式。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "vscode-view-scope", "shortcut": "Cmd/Ctrl+N"},
    },
    {
        "id": "fix_vscode_archive_next_session_resume",
        "class": "Surface",
        "label": "归档当前会话后聊天窗口误恢复下一会话修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：归档当前展示的会话后，聊天视图启动新对话，而不是恢复下一个已保存会话。边界：修正会话选择器的归档后状态，不删除或迁移已归档 transcript。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "vscode-session-picker"},
    },
    {
        "id": "fix_slack_configure_save_error_clarity",
        "class": "Channel",
        "label": "Slack 频道配置页保存错误提示区分过长指令与失去访问权限",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Slack Configure 页保存失败时，频道指令过长提示应缩短指令；失去访问权限导致的保存被拒不再提示重试。边界：提示文案改进，不改变频道权限、连接器或仓库授权。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "channel": "Slack", "area": "channel-config-error"},
    },
    {
        "id": "fix_slack_auto_channel_remove_scope_guard",
        "class": "Channel",
        "label": "自动创建频道设置不再提供无效移除范围选项修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：对于自动创建设置的 Claude Tag 频道，管理员界面不再提供始终失败的 Remove this scope 选项。边界：仅移除无效管理入口，不改变频道加入范围或成员可见性。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "channel": "Slack", "area": "channel-admin-scope"},
    },
    {
        "id": "fix_cloud_admin_toggle_unrelated_setting_lock",
        "class": "Capability",
        "label": "云会话管理开关被无关安全设置加载失败连带锁定修复",
        "license_status": "changelog-derived",
        "summary": "2.1.289 修复：Cloud sessions 管理开关不再因无关安全设置正在加载或加载失败而保持锁定关闭。边界：修正管理设置之间的加载状态依赖，不降低安全设置自身的默认策略。",
        "sources": [src],
        "attributes": {"version": "2.1.289", "area": "cloud-admin-settings"},
    },
]

links = [
    ("fix_terminal_code_block_render_freeze", "integrates_with", "surface_terminal", "渲染冻结修复作用于终端界面与 Artifact 读者页面"),
    ("fix_plugin_async_handler_session_end", "integrates_with", "plugin_bundle", "异步界面处理器异常由插件打包单元承载"),
    ("fix_plugin_pane_invalid_url_render", "integrates_with", "plugin_bundle", "URL 渲染问题属于插件面板显示行为"),
    ("fix_mod_client_fault_isolation", "integrates_with", "plugin_bundle", "Mod Client 故障隔离属于插件组件边界"),
    ("fix_mod_region_growth_interface_error", "integrates_with", "plugin_bundle", "Mod 区域布局生命周期由插件打包单元管理"),
    ("fix_vscode_new_conversation_view_scope", "integrates_with", "surface_vscode", "新建会话快捷键归属 VS Code 扩展视图"),
    ("fix_vscode_archive_next_session_resume", "integrates_with", "session_picker", "归档后状态修正衔接会话选择器"),
    ("fix_vscode_archive_next_session_resume", "integrates_with", "surface_vscode", "会话归档后行为发生在 VS Code 扩展界面"),
    ("fix_slack_configure_save_error_clarity", "integrates_with", "chan_claude_slack", "配置保存提示属于 Claude in Slack 频道管理行为"),
    ("fix_slack_auto_channel_remove_scope_guard", "integrates_with", "chan_claude_slack", "无效范围选项属于 Claude Tag 频道管理入口"),
    ("fix_cloud_admin_toggle_unrelated_setting_lock", "integrates_with", "cloud_settings_scope", "管理开关加载状态纳入云会话设置可达范围规则"),
]

added_inst = 0
added_rel = 0
by_id = {i["id"]: i for i in inst}
for item in new:
    if item["id"] in ids:
        continue
    inst.append(item)
    ids.add(item["id"])
    by_id[item["id"]] = item
    added_inst += 1
    triple = ("class:" + item["class"], "instance_of", item["id"])
    if triple not in triples:
        rel.append({
            "source_id": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": item["id"],
            "target_label": item["label"],
            "source_label": class_labels.get(item["class"], item["class"]),
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    if sid not in by_id or tid not in by_id:
        raise SystemExit(f"missing link target: {sid} -> {tid}")
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si = by_id[sid]
    ti = by_id[tid]
    rel.append({
        "source_id": sid,
        "relation": prop,
        "relation_label": rel_labels[prop],
        "target_id": tid,
        "target_label": ti["label"],
        "source_label": si["label"],
        "channel_or_note": note,
    })
    triples.add(triple)
    added_rel += 1

p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
print("added instances", added_inst, "added relations", added_rel, "total", len(inst), len(rel), len(d["boundaries"]))
