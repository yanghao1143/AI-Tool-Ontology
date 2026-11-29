#!/usr/bin/env python3
"""15-minute phase round 35: add verified public documentation concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ONTOLOGY = BASE / "claude_code_ontology.json"

DOC_PERM = "https://code.claude.com/docs/en/permission-modes"
DOC_MCP = "https://code.claude.com/docs/en/managed-mcp"
DOC_FAST = "https://code.claude.com/docs/en/fast-mode"
DOC_FULLSCREEN = "https://code.claude.com/docs/en/fullscreen"
DOC_WSL = "https://code.claude.com/docs/en/desktop-wsl"
DOC_LINUX = "https://code.claude.com/docs/en/desktop-linux"
DOC_ERRORS = "https://code.claude.com/docs/en/errors"

NEW_INSTANCES = [
    {
        "id": "doc_perm_startup_selection_order",
        "class": "PermissionMode",
        "label": "Permission mode startup selection order: CLI flag, settings defaultMode, built-in default",
        "license_status": "configuration-documentation",
        "summary": "Official permission-modes documentation: a new session resolves its mode from the --permission-mode/--dangerously-skip-permissions flag, then permissions.defaultMode in a settings file, then the built-in default. Project/local settings cannot force auto or bypassPermissions, and an unavailable auto mode falls back to Manual.",
        "sources": [DOC_PERM],
    },
    {
        "id": "doc_perm_p_mode_read_plan_approval",
        "class": "PermissionMode",
        "label": "Plan mode: reads and classifier-approved commands; edits blocked until a plan is approved",
        "license_status": "configuration-documentation",
        "summary": "Official permission-modes documentation: plan mode permits reads plus classifier-approved commands when auto mode is available; Claude Code blocks edits until the plan is reviewed and approved.",
        "sources": [DOC_PERM],
    },
    {
        "id": "doc_perm_dontask_preapproved_only",
        "class": "PermissionMode",
        "label": "dontAsk: pre-approved tools and reads only; every other prompt-worthy call is denied",
        "license_status": "configuration-documentation",
        "summary": "Official permission-modes documentation: dontAsk allows reads inside working directories and pre-approved tools; calls that would otherwise prompt are denied, while an installed mod may still approve selected calls. The mode targets locked-down CI and scripts.",
        "sources": [DOC_PERM],
    },
    {
        "id": "doc_perm_mcp_org_ask_connector_boundary",
        "class": "PermissionBoundary",
        "label": "Organization ask-rule connector tool remains a manual prompt boundary in every mode",
        "license_status": "configuration-documentation",
        "summary": "Official permission-modes documentation: connector tools an organization set to ask are governed as manual prompts in sessions where that setting reaches Claude Code. The ask treatment sits alongside explicit ask rules and user-interaction MCP tools; it is not removed by the selected baseline mode.",
        "sources": [DOC_PERM],
    },
    {
        "id": "doc_mcp_connector_requires_user_interaction",
        "class": "PermissionBoundary",
        "label": "MCP tool marked requiresUserInteraction requires approval rather than silent execution",
        "license_status": "configuration-documentation",
        "summary": "Official permission-modes documentation: built-in AskUserQuestion and MCP tools marked requiresUserInteraction are tools that require user interaction; they follow the approval boundary instead of being auto-executed by any mode.",
        "sources": [DOC_MCP],
    },
    {
        "id": "doc_mcp_approved_catalog_managed_only",
        "class": "PermissionBoundary",
        "label": "Approved-catalog MCP pattern: allowedMcpServers plus allowManagedMcpServersOnly blocks unlisted servers",
        "license_status": "configuration-documentation",
        "summary": "Official managed-MCP documentation: the approved-catalog pattern publishes an approved server list; users add listed servers while anything else is blocked. allowManagedMcpServersOnly keeps the allowlist authoritative to the managed settings scope; the denylist still merges from every scope.",
        "sources": [DOC_MCP],
    },
    {
        "id": "doc_mcp_disable_exclusive_empty_server_map",
        "class": "PermissionBoundary",
        "label": "Disable-MCP pattern: an empty managed-mcp.json server map loads no user-configured servers",
        "license_status": "configuration-documentation",
        "summary": "Official managed-MCP documentation: the disable-MCP pattern uses managed-mcp.json with an empty server map so ordinary configured servers do not load; servers that load under exclusive control are excepted by the documented rule.",
        "sources": [DOC_MCP],
    },
    {
        "id": "doc_fast_mode_speed_configuration_same_model",
        "class": "Capability",
        "label": "Fast mode: same model under a speed-prioritized API configuration, with unchanged quality and capabilities",
        "license_status": "official-public-docs-derived",
        "summary": "Official fast-mode documentation: fast mode is a high-speed configuration for supported models, using the same model with a different API configuration that prioritizes speed over cost efficiency; quality and capabilities remain the same. It applies to supported Fable and Opus models and is not available for Sonnet, Haiku or every other model.",
        "sources": [DOC_FAST],
    },
    {
        "id": "doc_fast_mode_opus_48_deprecation_removal_boundary",
        "class": "SecurityBoundary",
        "label": "Opus 4.8 fast-mode deprecation: support ended 2026-10-30 and API removal scheduled 2026-11-30",
        "license_status": "official-public-docs-derived",
        "summary": "Official fast-mode documentation: fast mode for Opus 4.8 was deprecated on October 30, 2026 and will be removed on November 30, 2026. After that date, requests are rejected if Opus 4.8 remains selected with fast mode on; the documented recovery is switching to Opus 5.5 or turning fast mode off.",
        "sources": [DOC_FAST],
    },
    {
        "id": "doc_tui_fullscreen_alternate_screen_renderer",
        "class": "Surface",
        "label": "Fullscreen renderer: terminal alternate-screen drawing, visible-message rendering and mouse support",
        "license_status": "official-public-docs-derived",
        "summary": "Official fullscreen documentation: fullscreen rendering is an alternative CLI rendering path that removes flicker, keeps memory usage flat in long conversations and adds mouse support. It draws on the terminal alternate screen buffer, like vim or htop, and renders only currently visible messages to reduce per-update terminal data.",
        "sources": [DOC_FULLSCREEN],
    },
    {
        "id": "doc_tui_screen_reader_classic_renderer_boundary",
        "class": "SecurityBoundary",
        "label": "Screen-reader sessions stay on the classic renderer; fullscreen remains allowed in attached background sessions",
        "license_status": "official-public-docs-derived",
        "summary": "Official fullscreen documentation: in screen-reader mode, Claude Code always uses the classic renderer except attached background sessions, which still render fullscreen. Running /tui fullscreen in any other screen-reader session prints an explanation and does not change the saved tui setting.",
        "sources": [DOC_FULLSCREEN],
    },
    {
        "id": "doc_desktop_wsl_distribution_session_boundary",
        "class": "PermissionBoundary",
        "label": "WSL 2 session: CLI process, tools and git execute inside the chosen distribution with Linux paths",
        "license_status": "configuration-documentation",
        "summary": "Official Desktop WSL documentation: a Windows Code session can run inside a WSL 2 distribution instead of Windows itself. The Claude Code process, its tools and git execute inside that distribution using its Linux toolchain and native Linux paths; WSL 1 is unsupported and git must be installed in the distribution.",
        "sources": [DOC_WSL],
    },
    {
        "id": "doc_desktop_wsl_trust_scope_plugins_limits",
        "class": "PermissionBoundary",
        "label": "WSL trust is per distribution and folder; plugins, terminal and connectors may be unavailable or limited",
        "license_status": "configuration-documentation",
        "summary": "Official Desktop WSL documentation: workspace trust is granted per distribution and folder, so trust in one distribution does not transfer to another distribution or the same Windows path. WSL sessions may lack the integrated terminal or connectors, plugins are not available in WSL sessions, and file-pane editing and attachments have documented limits. Managed devices may make WSL sessions unavailable under administrator control.",
        "sources": [DOC_WSL],
    },
    {
        "id": "doc_desktop_linux_cowork_kvm_qemu_requirement",
        "class": "IntegrationArtifact",
        "label": "Linux Cowork requires hardware virtualization, QEMU/UEFI packages and access to /dev/kvm",
        "license_status": "official-public-docs-derived",
        "summary": "Official Desktop Linux documentation: on Linux, Cowork runs dispatched and longer agentic tasks in a QEMU/KVM virtual machine hosted by the desktop app. Requirements include firmware-enabled hardware virtualization, qemu-system with UEFI firmware and virtiofsd, user access to /dev/kvm and /dev/vhost-vsock, and the kernel virtualization support modules.",
        "sources": [DOC_LINUX],
    },
    {
        "id": "doc_runtime_error_reference_surface_scope",
        "class": "Capability",
        "label": "Runtime error reference: CLI, Desktop app and cloud sessions share the same wrapped CLI error and recovery catalog",
        "license_status": "official-public-docs-derived",
        "summary": "Official error-reference documentation: except wrapper and IDE errors printed by the launching program, runtime errors and recovery steps apply across the CLI, Desktop app and cloud sessions because all three wrap the same Claude Code CLI. Most runtime errors map to an underlying Claude API error code; the reference covers meaning and recovery inside Claude Code rather than raw HTTP platform status definitions.",
        "sources": [DOC_ERRORS],
    },
]

RELATION_SPECS = [
    ("perm_default", "integrates_with", "doc_perm_startup_selection_order", "Startup precedence documents how each existing permission mode is selected"),
    ("perm_plan", "integrates_with", "doc_perm_p_mode_read_plan_approval", "Plan-mode baseline behavior mounted on the existing Plan anchor"),
    ("perm_dont_ask", "integrates_with", "doc_perm_dontask_preapproved_only", "dontAsk baseline mounted on the existing dontAsk anchor"),
    ("mcp_protocol", "constrained_by", "doc_perm_mcp_org_ask_connector_boundary", "Organization ask rule constrains how MCP connector tools are approved"),
    ("perm_rule_ask", "constrained_by", "doc_mcp_connector_requires_user_interaction", "Ask rule boundary applies to interactive MCP tools"),
    ("setting_mcp_allow_managed_only", "integrates_with", "doc_mcp_approved_catalog_managed_only", "Approved catalog pattern mounted on the existing managed-only allowlist anchor"),
    ("doc_setting_allowed_mcp_servers", "constrained_by", "doc_mcp_disable_exclusive_empty_server_map", "Empty exclusive managed map forms the disable-MCP boundary"),
    ("claude_code_cli", "exposes", "doc_fast_mode_speed_configuration_same_model", "Fast mode capability mounted on the CLI product anchor"),
    ("claude_code_cli", "constrained_by", "doc_fast_mode_opus_48_deprecation_removal_boundary", "Documented model-version availability boundary constrains the CLI fast-mode call"),
    ("surface_terminal", "integrates_with", "doc_tui_fullscreen_alternate_screen_renderer", "Fullscreen rendering path mounted on the existing terminal surface"),
    ("entry_2_1_327_tui_classic_renderer_name", "constrained_by", "doc_tui_screen_reader_classic_renderer_boundary", "Accessibility rendering boundary constrains the existing classic renderer anchor"),
    ("surface_desktop", "integrates_with", "doc_desktop_wsl_distribution_session_boundary", "WSL distribution session boundary mounted on the desktop surface"),
    ("doc_desktop_platform_installers", "constrained_by", "doc_desktop_wsl_trust_scope_plugins_limits", "WSL feature-availability and trust boundary mounted on the Desktop install anchor"),
    ("doc_desktop_platform_installers", "depends_on", "doc_desktop_linux_cowork_kvm_qemu_requirement", "Linux Cowork VM prerequisites mounted on the existing Desktop product anchor"),
    ("claude_code_cli", "exposes", "doc_runtime_error_reference_surface_scope", "Runtime error reference mounted as a documented CLI diagnostic capability"),
]


def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    instances = data["instances"]
    relations = data["relations"]
    existing_ids = {item["id"] for item in instances}
    existing_labels = {item["label"] for item in instances}
    existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in relations}

    added_instances = []
    for item in NEW_INSTANCES:
        if item["id"] in existing_ids or item["label"] in existing_labels:
            continue
        if any(a["id"] == item["id"] or a["label"] == item["label"] for a in added_instances):
            continue
        instances.append(item)
        added_instances.append(item)

    added_relations = []
    instance_by_id = {item["id"]: item for item in instances}
    for source_id, relation, target_id, note in RELATION_SPECS:
        triple = (source_id, relation, target_id)
        if triple in existing_triples:
            continue
        if source_id not in instance_by_id or target_id not in instance_by_id:
            raise RuntimeError(f"Missing relation endpoint for {triple}")
        relations.append({
            "source_id": source_id,
            "source_label": instance_by_id[source_id]["label"],
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target_id,
            "target_label": instance_by_id[target_id]["label"],
            "channel_or_note": note,
        })
        added_relations.append(relations[-1])

    existing_class_edges = {
        (r["source_id"], r["relation"], r["target_id"])
        for r in relations
        if r["relation"] == "instance_of"
    }
    for item in added_instances:
        edge = (f"class:{item['class']}", "instance_of", item["id"])
        if edge not in existing_class_edges:
            relations.append({
                "source_id": f"class:{item['class']}",
                "source_label": item["class"],
                "relation": "instance_of",
                "relation_label": "归类为",
                "target_id": item["id"],
                "target_label": item["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"added_instances={len(added_instances)} added_business_relations={len(added_relations)} total_instances={len(instances)} total_relations={len(relations)}")
    for item in added_instances:
        print("INSTANCE", item["id"], item["class"])
    for rel in added_relations:
        print("RELATION", rel["source_id"], rel["relation"], rel["target_id"])


if __name__ == "__main__":
    main()
