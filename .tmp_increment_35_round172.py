#!/usr/bin/env python3
"""Round 172 phase-35 ABox increment: official statusline/output-style/accessibility concepts.

Dedupe against the fresh on-disk JSON; reject dangling relations; do not overwrite
existing instances or relations.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

STATUSLINE_DOC = "https://code.claude.com/docs/en/statusline"
OUTPUT_STYLE_DOC = "https://code.claude.com/docs/en/output-styles"
ACCESSIBILITY_DOC = "https://code.claude.com/docs/en/accessibility"

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

new_instances = [
    {
        "id": "doc_statusline_disable_clear_setting_field",
        "class": "Surface",
        "label": "Status line disable: /statusline delete/clear/remove it or remove statusLine from settings.json",
        "license_status": "official-public-docs-derived",
        "permissions": "公开文档记录状态行移除入口；托管设置、工作区信任、disableAllHooks 与 allowManagedHooksOnly 等策略边界仍按官方托管配置执行。",
        "summary": "Official statusline documentation: to remove the configured status bar, run /statusline with a delete, clear, or remove-it request; alternatively manually delete the statusLine field from settings.json. Boundary: this records the local removal path only. Managed-settings statusLine values, workspace trust, disableAllHooks and allowManagedHooksOnly remain separate managed-policy boundaries and are not relaxed by deleting a local field.",
        "sources": [STATUSLINE_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "statusline removal through /statusline command or settings.json statusLine field",
            "provenance_source": "official-doc",
        },
    },
    {
        "id": "doc_statusline_session_scoped_cache_for_slow_git",
        "class": "Capability",
        "label": "Statusline git cache: session_id-scoped temp file and five-second staleness; process-id keys are invalid",
        "license_status": "official-public-docs-derived",
        "permissions": "公开性能指南；缓存只承载状态行展示所需的 Git 状态，不授予仓库访问或绕过现有命令权限。",
        "summary": "Official statusline documentation: the statusline script runs frequently, and git status or git diff can be slow in large repositories. Cache Git information in a temporary file named with session_id from the stdin JSON: session_id is stable for the lifetime of one session and unique per session. Process-based identifiers such as shell PID, os.getpid() or process.pid change on every invocation and defeat the cache. Refresh only when the cache file is missing or older than five seconds. A slow script blocks the statusline update until it completes; an arriving update cancels the in-flight script. Boundary: this records public authoring guidance, not an internal cache implementation or isolation mechanism.",
        "sources": [STATUSLINE_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "statusline session_id-scoped Git cache, five-second stale threshold, PID key unsuitable",
            "provenance_source": "official-doc",
            "cache_ttl_seconds": 5,
        },
    },
    {
        "id": "doc_output_style_frontmatter_optional_metadata_fields",
        "class": "Capability",
        "label": "Output style YAML frontmatter: name, description, keep-coding-instructions, force-for-plugin; unknown fields ignored and parse failure falls back to filename",
        "license_status": "official-public-docs-derived",
        "permissions": "公开输出风格文件元数据规则；插件自动生效与用户输出风格选择之间的覆盖顺序以官方文档和插件加载顺序为准。",
        "summary": "Official output-styles documentation: a style file may carry optional YAML frontmatter between --- markers; field names are lowercase words separated by hyphens. name appears in the /config picker and defaults to the file name; description appears in that picker; keep-coding-instructions set to true keeps the built-in software-engineering instruction section alongside the style, and defaults to false; force-for-plugin is plugin-only and set to true to apply the style automatically whenever the plugin is enabled, overriding the user outputStyle setting; when multiple enabled plugins set it, Claude Code uses the first one loaded. A misspelled field is ignored without an error. If the YAML does not parse, the style still loads under its file name with no fields set; claude --debug shows the parse error.",
        "sources": [OUTPUT_STYLE_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "output style optional frontmatter metadata and YAML fallback behavior",
            "provenance_source": "official-doc",
            "fields": [
                "name",
                "description",
                "keep-coding-instructions",
                "force-for-plugin",
            ],
        },
    },
    {
        "id": "doc_screen_reader_review_cursor_follow_toggle",
        "class": "Capability",
        "label": "Screen-reader review cursor: terminal cursor returns to prompt; NVDA+6 toggles following the earlier-output review position",
        "license_status": "official-public-docs-derived",
        "permissions": "辅助阅读行为条目；不改变终端标记、转录顺序、权限审批或工具调用流程。",
        "summary": "Official accessibility documentation: while reading earlier output, a screen reader may follow the terminal cursor back to the prompt; Claude Code moves the terminal cursor back to the prompt after writing new text. To keep the reading place, stop the review cursor from following the terminal cursor: in NVDA press NVDA+6, and press it again to resume following. Boundary: this records the assistive-reader interaction behavior only; it does not alter turn markers, transcript ordering, approval flow or transcript content.",
        "sources": [ACCESSIBILITY_DOC],
        "attributes": {
            "provenance_timestamp": now,
            "topic": "screen reader review-cursor terminal-cursor follow toggle for earlier-output navigation",
            "provenance_source": "official-doc",
            "screen_reader": "NVDA",
            "toggle": "NVDA+6",
        },
    },
]

new_relations = [
    {
        "source_id": "class:Surface",
        "relation": "instance_of",
        "target_id": "doc_statusline_disable_clear_setting_field",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_statusline_disable_clear_setting_field",
        "relation": "integrates_with",
        "target_id": "doc_statusline_config_fields_padding_refresh_hide_vim",
        "channel_or_note": "Removal operation belongs with the documented statusLine configuration record",
    },
    {
        "source_id": "doc_statusline_disable_clear_setting_field",
        "relation": "integrates_with",
        "target_id": "doc_statusline_shell_script_stdin_json",
        "channel_or_note": "Disabled statusLine no longer feeds the configured shell script session JSON",
    },
    {
        "source_id": "class:Capability",
        "relation": "instance_of",
        "target_id": "doc_statusline_session_scoped_cache_for_slow_git",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_statusline_session_scoped_cache_for_slow_git",
        "relation": "integrates_with",
        "target_id": "doc_statusline_available_json_fields",
        "channel_or_note": "session_id used for the cache file key comes from the statusline stdin JSON",
    },
    {
        "source_id": "doc_statusline_session_scoped_cache_for_slow_git",
        "relation": "integrates_with",
        "target_id": "doc_statusline_shell_script_stdin_json",
        "channel_or_note": "Cache optimization applies to the local statusline script receiving session JSON",
    },
    {
        "source_id": "doc_statusline_session_scoped_cache_for_slow_git",
        "relation": "constrained_by",
        "target_id": "doc_statusline_local_script_no_api_tokens",
        "channel_or_note": "Local cache optimization remains inside the documented local statusline script boundary",
    },
    {
        "source_id": "class:Capability",
        "relation": "instance_of",
        "target_id": "doc_output_style_frontmatter_optional_metadata_fields",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_output_style_frontmatter_optional_metadata_fields",
        "relation": "integrates_with",
        "target_id": "doc_setting_output_style_key",
        "channel_or_note": "Frontmatter metadata describes the style selected by the outputStyle setting",
    },
    {
        "source_id": "doc_output_style_frontmatter_optional_metadata_fields",
        "relation": "integrates_with",
        "target_id": "doc_plugin_theme_and_output_style_components",
        "channel_or_note": "force-for-plugin metadata belongs with plugin-shipped output styles",
    },
    {
        "source_id": "class:Capability",
        "relation": "instance_of",
        "target_id": "doc_screen_reader_review_cursor_follow_toggle",
        "channel_or_note": "TBox classification edge",
    },
    {
        "source_id": "doc_screen_reader_review_cursor_follow_toggle",
        "relation": "integrates_with",
        "target_id": "doc_screen_reader_transcript_announcement_labels",
        "channel_or_note": "Review-cursor toggle supports reading the announced transcript in place",
    },
    {
        "source_id": "doc_screen_reader_review_cursor_follow_toggle",
        "relation": "integrates_with",
        "target_id": "doc_screen_reader_osc133_turn_markers",
        "channel_or_note": "Cursor-follow toggle complements documented OSC 133 turn-boundary navigation",
    },
]


def main() -> None:
    ontology = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = {item["id"]: item for item in ontology.get("instances", [])}
    relation_keys = {
        (r["source_id"], r["relation"], r["target_id"])
        for r in ontology.get("relations", [])
    }

    added_instances: list[dict] = []
    added_relations: list[dict] = []

    for inst in new_instances:
        if inst["id"] in instances:
            continue
        missing = [
            f
            for f in ("id", "class", "label", "license_status", "summary", "sources")
            if not inst.get(f)
        ]
        if missing:
            raise SystemExit(f"reject {inst['id']}: missing {missing}")
        instances[inst["id"]] = inst
        added_instances.append(inst)

    anchors = set(instances)
    for rel in new_relations:
        key = (rel["source_id"], rel["relation"], rel["target_id"])
        if key in relation_keys:
            continue
        if rel["relation"] != "instance_of":
            if rel["source_id"] not in anchors or rel["target_id"] not in anchors:
                raise SystemExit(f"reject dangling relation {key}")
        elif rel["target_id"] not in anchors:
            raise SystemExit(f"reject missing instance_of target {rel['target_id']}")
        source_label = instances.get(rel["source_id"], {}).get("label", rel["source_id"])
        target_label = instances[rel["target_id"]]["label"]
        added_relations.append(
            {
                "source_id": rel["source_id"],
                "source_label": source_label,
                "relation": rel["relation"],
                "relation_label": rel["relation"].replace("_", " "),
                "target_id": rel["target_id"],
                "target_label": target_label,
                "channel_or_note": rel["channel_or_note"],
            }
        )
        relation_keys.add(key)

    ontology["instances"] = list(instances.values())
    ontology["relations"] = ontology.get("relations", []) + added_relations

    ONTOLOGY.write_text(
        json.dumps(ontology, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"added_instances={len(added_instances)} added_relations={len(added_relations)}")
    print(f"disk_instances={len(ontology['instances'])} disk_relations={len(ontology['relations'])}")


if __name__ == "__main__":
    main()
