"""Phase 05 round100 controlled increment: 2.1.329/330 changelog UI/retry gaps.

Read-only disk recheck before write; merge then save. Sources: official public
changelog (https://code.claude.com/docs/en/changelog). No internal source,
algorithm, model codename or secret recorded.
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
ONTO = os.path.join(ROOT, "claude_code_ontology.json")

with open(ONTO, encoding="utf-8") as f:
    ont = json.load(f)

existing_ids = {i["id"] for i in ont["instances"]}
existing_labels = {i["label"].lower() for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}

CHANGELOG = "https://code.claude.com/docs/en/changelog"

new_instances = [
    {
        "id": "entry_2_1_329_vscode_ime_composing_focus_permission_prompt",
        "class": "Surface",
        "label": "VS Code IME composing keys no longer move focus or decline a permission prompt (#106358)",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.329 changelog fix: while an input method editor (IME) is composing, pressed keys no longer move focus onto or decline a permission prompt, run menu rows, or close dialogs. Records the public input-method keyboard/permission-prompt boundary; IME engine internals excluded.",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.329",
            "issue": "anthropics/claude-code#106358",
        },
    },
    {
        "id": "entry_2_1_329_vscode_ime_up_key_composing_text_overwrite",
        "class": "Surface",
        "label": "VS Code Up key no longer replaces text an IME is composing in the message box (#101294)",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.329 changelog fix: pressing Up no longer places an earlier recalled message over the text an input method editor is currently composing in the message box. Records the public Up-key history/composition boundary; distinct from the 2.1.332 composing-word underline fix.",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.329",
            "issue": "anthropics/claude-code#101294",
        },
    },
    {
        "id": "entry_2_1_329_managed_settings_approval_frozen_screen_resume_picker",
        "class": "Capability",
        "label": "Managed-settings approval no longer leaves a frozen screen behind resume picker or trust dialog",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.329 changelog fix: approving managed settings no longer leaves an empty frozen screen when the --resume picker, folder trust dialog, or another setup screen was still waiting. Records the startup dialog/waiting-screen boundary; managed policy file contents and approval internals excluded.",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.329",
        },
    },
    {
        "id": "entry_2_1_329_fullscreen_panel_question_cutoff_short_window_layout",
        "class": "Surface",
        "label": "Fullscreen panels and questions no longer cut off; short windows keep /help, history search and tasks-list rows and titles",
        "license_status": "official-changelog-derived",
        "summary": "Official 2.1.329 changelog fix: panels and questions are no longer cut off at the prompt in fullscreen; in short windows the /help menu, history search, and background tasks list keep their rows or titles, and dialog tables no longer wrap improperly. Records a TUI/IDE layout visibility boundary, not a new runtime.",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.329",
        },
    },
    {
        "id": "entry_2_1_330_maxtokens_limit_automatic_retry_restored",
        "class": "Capability",
        "label": "Automatic retry restored when max_tokens exceeds a model or gateway output-token limit",
        "license_status": "official-changelog-derived",
        "summary": "Official changelog history: 2.1.326-style automatic retry at the max_tokens error limit was removed in 2.1.329, then reverted/restored in 2.1.330. Behind a gateway whose model accepts fewer output tokens, CLAUDE_CODE_MAX_OUTPUT_TOKENS can be set to that limit. Records the retry-versus-output-token-limit boundary; retry budget internals remain with the model-call retry anchor.",
        "sources": [CHANGELOG],
        "attributes": {
            "origin": "official-changelog",
            "version": "2.1.330",
            "prior_version_removed": "2.1.329",
        },
    },
]

added_inst = []
for inst in new_instances:
    if inst["id"] in existing_ids or inst["label"].lower() in existing_labels:
        continue
    ont["instances"].append(inst)
    added_inst.append(inst["id"])

RELATION_LABELS = {
    "integrates_with": "集成",
    "constrained_by": "受边界约束",
}

relations = [
    ("entry_2_1_329_vscode_ime_composing_focus_permission_prompt", "integrates_with", "doc_vscode_extension_page", "IME 键盘行为挂到 VS Code 扩展表面锚点"),
    ("entry_2_1_329_vscode_ime_up_key_composing_text_overwrite", "integrates_with", "doc_vscode_extension_page", "Up 键组合行为挂到 VS Code 扩展表面锚点"),
    ("entry_2_1_329_managed_settings_approval_frozen_screen_resume_picker", "integrates_with", "settings_managed", "托管设置审批等待屏幕挂到托管设置锚点"),
    ("entry_2_1_329_managed_settings_approval_frozen_screen_resume_picker", "constrained_by", "session_resume", "等待中的恢复选择器/信任对话框受会话恢复边界约束"),
    ("entry_2_1_329_fullscreen_panel_question_cutoff_short_window_layout", "integrates_with", "doc_tui_fullscreen_alternate_screen_renderer", "短窗口面板与问题可见性挂到全屏渲染器锚点"),
    ("entry_2_1_330_maxtokens_limit_automatic_retry_restored", "integrates_with", "feat_api_retry_budget_shared_whole_model_call", "max_tokens 限额重试挂到模型调用共享重试预算锚点"),
]

added_rel = []
for src, rel, tgt, note in relations:
    triple = (src, rel, tgt)
    if triple in existing_triples:
        continue
    if tgt not in existing_ids:
        raise SystemExit(f"missing anchor target for {src} -> {tgt}")
    ont["relations"].append({
        "source_id": src,
        "source_label": next(i["label"] for i in ont["instances"] if i["id"] == src),
        "relation": rel,
        "relation_label": RELATION_LABELS[rel],
        "target_id": tgt,
        "target_label": next(i["label"] for i in ont["instances"] if i["id"] == tgt),
        "channel_or_note": note,
    })
    added_rel.append(triple)

with open(ONTO, "w", encoding="utf-8") as f:
    json.dump(ont, f, ensure_ascii=False, indent=2)

print("added instances:", added_inst)
print("added relations:", len(added_rel))
print("totals:", len(ont["instances"]), len(ont["relations"]), len(ont["boundaries"]))
