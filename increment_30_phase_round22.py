#!/usr/bin/env python3
"""30-minute phase round 22: add verified uncovered settings-reference boundaries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"

DOC_SETTINGS = "https://code.claude.com/docs/en/settings-reference"

NEW = [
    {
        "id": "setting_permissions_skip_auto_prompt",
        "class": "PermissionBoundary",
        "label": "skipAutoPermissionPrompt: skip the one-time auto-mode explanatory notice",
        "summary": "Official settings-reference: this Boolean hides the one-time notice shown when the user first enters auto mode through their own settings or mode selector, rather than because the built-in default selected it. The notice is recorded after first display; repository settings cannot set the key for the user.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_perm_network_path_separate_check",
        "relation": "constrained_by",
        "note": "Auto-mode notice suppression hangs on the existing permission boundary anchor.",
        "attributes": {"setting_key": "skipAutoPermissionPrompt", "scope": "User or managed", "type": "Boolean"},
    },
    {
        "id": "setting_sandbox_fs_allow_managed_read_only",
        "class": "SecurityBoundary",
        "label": "sandbox.filesystem.allowManagedReadPathsOnly: honor managed allowRead entries only",
        "summary": "Official settings-reference: when true, only allowRead entries from managed settings reopen paths; denyRead entries still merge across every settings scope. This managed-only lock prevents developers from widening read access that an organization blocked.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_sandbox_filesystem_isolation",
        "relation": "constrained_by",
        "note": "Managed read-path lock hangs on the existing filesystem isolation anchor.",
        "attributes": {"setting_key": "sandbox.filesystem.allowManagedReadPathsOnly", "scope": "Managed", "type": "Boolean"},
    },
    {
        "id": "setting_sandbox_credentials_files",
        "class": "SecurityBoundary",
        "label": "sandbox.credentials.files: deny or mask credential files for sandboxed commands",
        "summary": "Official settings-reference: each entry names a file or directory path with deny or mask. deny blocks sandboxed reads like filesystem.denyRead; mask gives Linux/WSL2 commands a sentinel copy and the proxy substitutes the real value only on requests to the entry's injectHosts, while macOS exposes the file as unreadable. Project and local settings drop mask entries.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_sandbox_mask_credentials",
        "relation": "constrained_by",
        "note": "Credential-file protection entries hang on the existing credential masking anchor.",
        "attributes": {"setting_key": "sandbox.credentials.files", "scope": "Any file", "modes": ["deny", "mask"]},
    },
    {
        "id": "setting_sandbox_credentials_env_vars",
        "class": "SecurityBoundary",
        "label": "sandbox.credentials.envVars: remove or mask credential environment variables",
        "summary": "Official settings-reference: deny removes the variable from the sandboxed command environment; mask exposes a per-session sentinel, and the sandbox proxy substitutes the real value on outbound requests to the entry's injectHosts so tools such as gh and npm can authenticate without holding the real credential. Project and local settings drop mask entries; variable names must match the documented letter, underscore, digit grammar.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_sandbox_mask_credentials",
        "relation": "constrained_by",
        "note": "Credential-variable protection entries hang on the existing credential masking anchor.",
        "attributes": {"setting_key": "sandbox.credentials.envVars", "scope": "Any file", "modes": ["deny", "mask"]},
    },
    {
        "id": "setting_sandbox_network_allowed_unix_sockets",
        "class": "SecurityBoundary",
        "label": "sandbox.network.allowUnixSockets: listed macOS Unix socket paths for sandboxed commands",
        "summary": "Official settings-reference: this array names Unix socket paths sandboxed commands may connect to on macOS. Claude Code ignores the list on Linux and WSL2, where the seccomp filter cannot inspect socket paths; allowAllUnixSockets is the platform-wide alternative there.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_sandbox_network_isolation",
        "relation": "constrained_by",
        "note": "Per-path socket allowlist hangs on the existing network isolation anchor.",
        "attributes": {"setting_key": "sandbox.network.allowUnixSockets", "platform": "macOS", "type": "array of socket paths"},
    },
    {
        "id": "setting_sandbox_ripgrep_binary",
        "class": "IntegrationArtifact",
        "label": "sandbox.ripgrep: choose an alternate ripgrep binary and prepended arguments",
        "summary": "Official settings-reference: the object points the sandbox at a ripgrep binary other than the one Claude Code uses, for example a platform-specific rg build. command names the binary path; optional args are prepended. Unset means the sandbox uses the same ripgrep as Claude Code, the bundled binary unless USE_BUILTIN_RIPGREP is disabled.",
        "sources": [DOC_SETTINGS],
        "anchor": "doc_sandbox_dependency_bubblewrap_socat",
        "relation": "depends_on",
        "note": "Alternate ripgrep runtime dependency hangs on the existing sandbox dependency artifact.",
        "attributes": {"setting_key": "sandbox.ripgrep", "scope": "User or managed", "fields": ["command", "args"]},
    },
    {
        "id": "setting_bash_output_max_chars",
        "class": "Capability",
        "label": "bashOutputMaxChars: inline Bash/PowerShell output character limit before file fallback",
        "summary": "Official settings-reference: this positive integer controls how many characters of successful Bash or PowerShell output Claude receives inline. Above the limit, output is saved to a file and Claude receives a short preview plus path. Values clamp to 4000 through 128000; when set, Claude Code ignores the BASH_MAX_OUTPUT_LENGTH environment variable.",
        "sources": [DOC_SETTINGS],
        "anchor": "tool_bash_output_limits",
        "relation": "depends_on",
        "note": "Inline output size setting hangs on the existing Bash output limit capability anchor.",
        "attributes": {"setting_key": "bashOutputMaxChars", "minimum": 4000, "maximum": 128000, "requires_version": "2.1.261"},
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    instances = {i["id"]: i for i in data["instances"]}
    relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    relation_labels = {x["id"]: x["label"] for x in data["ontology"]["relation_types"]}
    added_i = added_r = 0

    for entry in NEW:
        if entry["id"] in instances:
            continue
        if entry["anchor"] not in instances:
            raise SystemExit(f"missing anchor: {entry['anchor']}")
        inst = {
            "id": entry["id"],
            "class": entry["class"],
            "label": entry["label"],
            "license_status": "official-doc-derived",
            "summary": entry["summary"],
            "sources": entry["sources"],
            "attributes": entry.get("attributes", {}),
        }
        instances[entry["id"]] = inst
        added_i += 1

        type_key = (f"class:{entry['class']}", "instance_of", entry["id"])
        if type_key not in relations:
            data["relations"].append({
                "source_id": f"class:{entry['class']}",
                "source_label": entry["class"],
                "relation": "instance_of",
                "relation_label": "instance of",
                "target_id": entry["id"],
                "target_label": inst["label"],
                "channel_or_note": "类到实例的层级归类关系，供按类查询其全部实例",
            })
            relations.add(type_key)
            added_r += 1

        rel_key = (entry["id"], entry["relation"], entry["anchor"])
        if rel_key not in relations:
            data["relations"].append({
                "source_id": entry["id"],
                "source_label": inst["label"],
                "relation": entry["relation"],
                "relation_label": relation_labels[entry["relation"]],
                "target_id": entry["anchor"],
                "target_label": instances[entry["anchor"]]["label"],
                "channel_or_note": entry["note"],
            })
            relations.add(rel_key)
            added_r += 1

    data["instances"] = list(instances.values())
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={added_i} relations={added_r}")
    print(f"totals instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
