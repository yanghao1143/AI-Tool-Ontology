#!/usr/bin/env python3
"""35-minute phase: add verified UltraReview, Advisor and Mod documentation concepts."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
tbox = json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))
relation_labels = {r["id"]: r["label"] for r in tbox["relation_types"]}

docs = {
    "ultrareview": "https://code.claude.com/docs/en/ultrareview.md",
    "advisor": "https://code.claude.com/docs/en/advisor.md",
    "mod_events": "https://code.claude.com/docs/en/plugins/mods/events.md",
    "mod_api": "https://code.claude.com/docs/en/plugins/mods/api.md",
    "mod_interface": "https://code.claude.com/docs/en/plugins/mods/interface.md",
}

new = [
    {
        "id": "doc_ultrareview_diff_size_limit",
        "class": "Capability",
        "label": "UltraReview diff size limit and empty-diff fallback",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "审查门槛与拒绝消息由官方 CLI 流程约束；不暴露内部源码或评分算法。",
        "summary": "审查前检查 diff；默认 500 个变更文件与 8000 行上限；空 diff 拒绝并命名比较基准；超限拒绝时给出规模与热点文件。",
        "sources": [docs["ultrareview"]],
        "attributes": {"feature_area": "ultrareview", "official_page": docs["ultrareview"]},
    },
    {
        "id": "doc_ultrareview_running_review_task",
        "class": "Session",
        "label": "UltraReview background running review tracked by /tasks",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "后台审查会话保留到完成；停止后归档云会话且不返回部分结论。",
        "summary": "审查通常 5–15 分钟，作为后台任务运行；保留会话到完成才能向 PR 发布结果；可在 /tasks 查看、打开详情或停止。",
        "sources": [docs["ultrareview"]],
        "attributes": {"feature_area": "ultrareview", "task_ui": "/tasks"},
    },
    {
        "id": "doc_ultrareview_workspace_trust_flag",
        "class": "PermissionBoundary",
        "label": "UltraReview --trust-workspace one-run folder trust boundary",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "文件夹信任仅在代码可信时接受；--trust-workspace 只作用于本次运行。",
        "summary": "运行前信任文件夹只在代码可信时接受；CI 或输出到文件等无法询问场景会以 Workspace not trusted 退出；单次信任标志不延续到后续运行。",
        "sources": [docs["ultrareview"]],
        "attributes": {"feature_area": "ultrareview", "one_run_flag": "--trust-workspace"},
    },
    {
        "id": "doc_advisor_model_pairing",
        "class": "Capability",
        "label": "Advisor common main/advisor model pairings",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "模型配对受官方模型访问权限与服务条款约束；Fable 组合需要对应访问权限。",
        "summary": "Sonnet+Opus、Sonnet+Fable、Haiku+Opus、Opus+Opus 等组合在成本、规划能力与独立复核强度间取舍。",
        "sources": [docs["advisor"]],
        "attributes": {"feature_area": "advisor"},
    },
    {
        "id": "doc_advisor_toggle_prompt_cache",
        "class": "Capability",
        "label": "Advisor toggle preserves main-model prompt cache prefix",
        "license_status": "proprietary-all-rights-reserved",
        "permissions": "缓存前缀保留规则按官方模型服务行为；advisor 每次调用重新读取完整会话，自身对话之间不缓存复用。",
        "summary": "会话中开启或关闭 advisor 不使主模型 prompt cache 失效；缓存前缀保留，advisor 指引进入后续 transcript。",
        "sources": [docs["advisor"]],
        "attributes": {"feature_area": "advisor", "depends_on": "prompt caching"},
    },
    {
        "id": "doc_mod_event_matcher_filter",
        "class": "Capability",
        "label": "Mod event matcher filter narrows on() hook event handling",
        "license_status": "mixed-source-verify-license",
        "permissions": "Matcher 只过滤 Hook 处理对象；不改变权限审批本身。",
        "summary": "Hook 通过 on 的第二个参数 matcher 只处理匹配事件；字段可为单值、允许值数组或正则；所有字段匹配后才运行。",
        "sources": [docs["mod_events"]],
        "attributes": {"feature_area": "mods", "hook_api": "on(event, matcher, hook)"},
    },
    {
        "id": "doc_mod_tool_call_pending_approval",
        "class": "PermissionBoundary",
        "label": "Mod tool.call hook pending approval before user decision",
        "license_status": "mixed-source-verify-license",
        "permissions": "挂起工具调用等待用户审批；Mod 提问选项由 $.ui.ask 解析，不能替代系统权限规则。",
        "summary": "tool.call Hook 可在调用 next 或返回前等待；工具调用保持挂起，再由 $.ui.ask 向用户展示选项并解析所选标签。",
        "sources": [docs["mod_events"]],
        "attributes": {"feature_area": "mods", "hook_event": "tool.call"},
    },
    {
        "id": "doc_mod_tool_check_readonly_flag",
        "class": "Capability",
        "label": "Mod tool.check e.isReadOnly read-only tool-call report",
        "license_status": "mixed-source-verify-license",
        "permissions": "只读标志是工具自报告；字段缺席不等于 false，不能仅凭该标志批准调用。",
        "summary": "e.isReadOnly 为工具报告的只读标志；Read/Grep/Glob/WebSearch 报告只读，Bash 与 MCP 工具按命令检查或 readOnlyHint 标注。",
        "sources": [docs["mod_events"]],
        "attributes": {"feature_area": "mods", "hook_event": "tool.check"},
    },
    {
        "id": "doc_mod_middleware_chain_order",
        "class": "Capability",
        "label": "Mod hook middleware chain execution order and outer mod",
        "license_status": "mixed-source-verify-license",
        "permissions": "中间件链顺序只描述 Hook 执行层级；不绕过安全边界或权限规则。",
        "summary": "同一事件的 Hook 组成中间件链；每个 mod 的 next 调用下一个 mod，最后到达 Claude Code 自身行为；首个 mod 在最外层，先看到事件并决定其他 mod 是否运行。",
        "sources": [docs["mod_events"]],
        "attributes": {"feature_area": "mods"},
    },
    {
        "id": "doc_mod_background_timer_jobs",
        "class": "Capability",
        "label": "Mod background timer jobs via $.clock.every and $.clock.after",
        "license_status": "mixed-source-verify-license",
        "permissions": "后台定时器属于 Mod 模块能力；Hook 自身只处理一个事件并有执行时限。",
        "summary": "跨事件存活的工作使用 session.start 启动定时器；$.clock.every 与 $.clock.after 替代 setInterval/setTimeout，延迟单位毫秒，返回可 cancel 的定时器。",
        "sources": [docs["mod_api"]],
        "attributes": {"feature_area": "mods", "timer_api": ["$.clock.every", "$.clock.after"]},
    },
    {
        "id": "doc_mod_background_prompt_submit",
        "class": "Capability",
        "label": "Mod background job $.prompt.submit starts a new idle session turn",
        "license_status": "mixed-source-verify-license",
        "permissions": "后台任务提交 prompt 需等待会话空闲；asUser 措辞边界按官方接口说明处理。",
        "summary": "后台任务发现需要 Claude 关注的事项时，可用 $.prompt.submit 提交文本；会话空闲后开启新回合；默认发送者句子标明 mod。",
        "sources": [docs["mod_api"]],
        "attributes": {"feature_area": "mods", "api": "$.prompt.submit"},
    },
    {
        "id": "doc_mod_interrupt_queue_drop_boundary",
        "class": "SecurityBoundary",
        "label": "Mod post-interruption queued prompt/command drop boundary",
        "license_status": "mixed-source-verify-license",
        "permissions": "中断后新会话工作在下次用户输入前受限；排队 prompt 或命令按官方版本规则丢弃或拒绝。",
        "summary": "Esc 或 Stop 中断运行回合后，新会话工作在下次用户输入前被拒绝；排队中的 prompt 返回 drop 原因，排队命令被拒绝并报错；例外接口按版本规则处理。",
        "sources": [docs["mod_api"]],
        "attributes": {"feature_area": "mods", "interrupt_signals": ["Esc", "Stop"]},
    },
    {
        "id": "doc_mod_dialog_hold_toasts",
        "class": "Capability",
        "label": "Mod dialog holdToasts delays notifications while decision pane shows",
        "license_status": "mixed-source-verify-license",
        "permissions": "toast 延迟只影响界面通知时机；常驻开放 pane 不应开启 holdToasts。",
        "summary": "$.ui.open 对对话框传 holdToasts:true 时，toast 在用户决策期间不显示；终端中保持条件为该 pane 正在显示，等待结束后再展示。",
        "sources": [docs["mod_interface"]],
        "attributes": {"feature_area": "mods", "ui_api": "$.ui.open"},
    },
    {
        "id": "doc_mod_theme_backdrop_render",
        "class": "Capability",
        "label": "Mod theme backdrop and Backdrop render site",
        "license_status": "mixed-source-verify-license",
        "permissions": "背景主题绘制受桌面/终端/扩展渲染能力边界约束；旧 $.ui.backdrop 接口已被移除调用取代。",
        "summary": "$.theme.set 设置 backdrop 后需在 Backdrop render site 绘制背景；$.theme.clear 移除任一 mod 的背景；终端不绘制背景。",
        "sources": [docs["mod_interface"]],
        "attributes": {"feature_area": "mods", "render_site": "Backdrop"},
    },
    {
        "id": "doc_mod_theme_sound_lifecycle",
        "class": "Capability",
        "label": "Mod theme sound layers and session cue lifecycle",
        "license_status": "mixed-source-verify-license",
        "permissions": "声音由音调和噪声层描述、无音频文件；终端、VS Code 扩展与移动端不播放主题声音。",
        "summary": "sound 由桌面端合成；ambience 在窗口聚焦时播放，10 分钟无输入暂停并在下次输入恢复；cues 对应发送消息、工具调用、压缩与回合完成等时刻。",
        "sources": [docs["mod_interface"]],
        "attributes": {"feature_area": "mods"},
    },
    {
        "id": "doc_mod_pane_keyboard_focus_hotkey",
        "class": "Capability",
        "label": "Mod pane keyboard focus, autoFocus and control hotkey rules",
        "license_status": "mixed-source-verify-license",
        "permissions": "Mod 自身不读取键盘；按键由 Claude Code 分配到对应控件回调；autoFocus 在 VS Code 扩展中不生效。",
        "summary": "Pane 可经 focus:true、Ctrl+X 然后 Tab 或点击获得焦点；hotkey 为一位数字或小写字母；控件焦点与热键规则按官方界面接口处理。",
        "sources": [docs["mod_interface"]],
        "attributes": {"feature_area": "mods"},
    },
]

links = [
    ("doc_ultrareview_diff_size_limit", "integrates_with", "doc_ultrareview_running_review_task", "审查规模门槛与后台审查任务跟踪同属 UltraReview 流程"),
    ("doc_ultrareview_running_review_task", "integrates_with", "feat_mods", "后台任务跟踪对应 Mod/插件运行态面板与任务清单机制"),
    ("doc_ultrareview_workspace_trust_flag", "constrained_by", "boundary_permission_sandbox", "文件夹信任与单次信任标志受工作区权限沙箱边界约束"),
    ("doc_advisor_model_pairing", "integrates_with", "model_service_claude", "主模型与 advisor 模型配对经由 Claude 模型服务通道调用"),
    ("doc_advisor_toggle_prompt_cache", "depends_on", "model_service_claude", "缓存前缀保留与 advisor 调用读取依赖模型服务的提示缓存行为"),
    ("doc_mod_event_matcher_filter", "integrates_with", "plugin_mod_hooks_module", "matcher 是 Mod 插件 Hook 模块的事件过滤参数"),
    ("doc_mod_tool_call_pending_approval", "constrained_by", "boundary_permission_sandbox", "挂起工具调用等待用户审批属于权限沙箱与审批边界"),
    ("doc_mod_tool_check_readonly_flag", "integrates_with", "plugin_mod_hooks_module", "只读标志由 tool.check Mod Hook 模块读取并报告"),
    ("doc_mod_middleware_chain_order", "integrates_with", "plugin_mod_hooks_module", "中间件链顺序描述 Mod Hook 模块的执行层关系"),
    ("doc_mod_background_timer_jobs", "integrates_with", "plugin_mod_hooks_module", "定时器后台工作属于 Mod Hook 模块跨事件能力"),
    ("doc_mod_background_prompt_submit", "integrates_with", "plugin_mod_hooks_module", "后台任务提交 prompt 是 Mod 模块启动新回合的接口"),
    ("doc_mod_interrupt_queue_drop_boundary", "constrained_by", "boundary_permission_sandbox", "中断后队列丢弃规则受会话权限与任务生命周期边界约束"),
    ("doc_mod_dialog_hold_toasts", "integrates_with", "feat_mods", "toast 延迟显示属于 Mod 界面行为机制"),
    ("doc_mod_theme_backdrop_render", "integrates_with", "feat_mods", "背景主题与渲染站点属于 Mod 界面绘制机制"),
    ("doc_mod_theme_sound_lifecycle", "integrates_with", "feat_mods", "主题声音生命周期属于 Mod 界面与主题能力"),
    ("doc_mod_pane_keyboard_focus_hotkey", "integrates_with", "feat_mods", "Pane 焦点与控件热键属于 Mod 界面交互规则"),
]

d = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
inst = d.setdefault("instances", [])
rel = d.setdefault("relations", [])
by = {i["id"]: i for i in inst}
ids = set(by)
triples = {(r["source_id"], r["relation"], r["target_id"]) for r in rel}

new_ids = {item["id"] for item in new}
missing_targets = sorted({tid for _, _, tid, _ in links if tid not in by and tid not in new_ids})
missing_sources = sorted({sid for sid, _, _, _ in links if sid not in by and sid not in new_ids})
if missing_targets or missing_sources:
    print("MISSING ANCHORS", {"sources": missing_sources, "targets": missing_targets})
    sys.exit(1)

added_inst = added_rel = 0
for item in new:
    if item["id"] in ids:
        continue
    inst.append(item)
    by[item["id"]] = item
    ids.add(item["id"])
    added_inst += 1
    triple = ("class:" + item["class"], "instance_of", item["id"])
    if triple not in triples:
        rel.append({
            "source_id": "class:" + item["class"],
            "relation": "instance_of",
            "relation_label": "instance of",
            "target_id": item["id"],
            "target_label": item["label"],
            "source_label": item["class"],
            "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
        })
        triples.add(triple)
        added_rel += 1

for sid, prop, tid, note in links:
    triple = (sid, prop, tid)
    if triple in triples:
        continue
    si, ti = by[sid], by[tid]
    rel.append({
        "source_id": sid,
        "relation": prop,
        "relation_label": relation_labels.get(prop, prop),
        "target_id": tid,
        "target_label": ti["label"],
        "source_label": si["label"],
        "channel_or_note": note,
    })
    triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} added relations={added_rel} total_instances={len(inst)} total_relations={len(rel)} boundaries={len(d['boundaries'])}")
