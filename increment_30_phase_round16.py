#!/usr/bin/env python3
"""30-minute phase round 16: add verified official doc boundaries absent from ontology."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
ACTIONS = "https://code.claude.com/docs/en/github-actions"
TEAMS = "https://code.claude.com/docs/en/agent-teams"
CHECKPOINT = "https://code.claude.com/docs/en/checkpointing"

NEW = [
    {
        "id": "doc_team_one_team_per_session_boundary",
        "class": "SecurityBoundary",
        "label": "Agent Teams one-team-per-session boundary: no extra named teams and no cross-session sharing",
        "summary": "Official Agent Teams limitation: a session contains exactly one team, scoped to that session. A teammate definition cannot create additional named teams, and an existing team cannot be shared across sessions. This entry records the public session scope only; internal team-state storage is not modeled.",
        "sources": [TEAMS],
        "anchor": "team_teammate",
        "relation": "constrained_by",
        "note": "Team session-scope boundary hangs on the existing teammate anchor.",
        "attributes": {"area": "agent-teams", "boundary_type": "session_scope"},
    },
    {
        "id": "doc_team_no_nested_teammates_boundary",
        "class": "SecurityBoundary",
        "label": "Agent Teams no nested teammates: only the lead manages teammates and teammates cannot spawn teammates",
        "summary": "Official Agent Teams architecture limitation: teammates cannot spawn their own teammates; only the lead manages the team. This prevents nested team hierarchies. The entry records the public delegation boundary and does not expose internal spawn state.",
        "sources": [TEAMS],
        "anchor": "team_lead",
        "relation": "constrained_by",
        "note": "Nested-team prohibition hangs on the existing lead anchor.",
        "attributes": {"area": "agent-teams", "boundary_type": "delegation_scope"},
    },
    {
        "id": "doc_team_lead_fixed_boundary",
        "class": "SecurityBoundary",
        "label": "Agent Teams fixed lead: main session remains lead for its lifetime; no teammate promotion or leadership transfer",
        "summary": "Official Agent Teams limitation: the main session is the lead for its lifetime. A teammate cannot be promoted to lead, and leadership cannot be transferred to another session. This entry records the public role-stability boundary.",
        "sources": [TEAMS],
        "anchor": "team_lead",
        "relation": "constrained_by",
        "note": "Fixed-lead boundary hangs on the existing lead anchor.",
        "attributes": {"area": "agent-teams", "boundary_type": "role_scope"},
    },
    {
        "id": "doc_team_inprocess_subagents_foreground_boundary",
        "class": "SecurityBoundary",
        "label": "In-process teammate subagents run in foreground: teammate background work cannot outlive the lead process",
        "summary": "Official Agent Teams limitation: an in-process teammate's own subagents run in the foreground because a teammate's background work cannot outlive the lead process. The boundary separates in-process teammates from ordinary main-conversation background subagent defaults.",
        "sources": [TEAMS],
        "anchor": "doc_team_in_process_resumption_limit",
        "relation": "constrained_by",
        "note": "Subagent foreground boundary hangs on the existing in-process teammate limitation anchor.",
        "attributes": {"area": "agent-teams", "runtime_scope": "lead process"},
    },
    {
        "id": "doc_action_oidc_id_token_write_permission",
        "class": "SecurityBoundary",
        "label": "Claude Action OIDC federation requires workflow id-token: write permission",
        "summary": "Official GitHub Actions documentation: Workload Identity Federation exchanges the workflow GitHub OIDC token for Claude API access through a Claude Console service account. The workflow must grant id-token: write for the federation exchange, even when a custom github_token input is passed. This entry records the documented permission boundary only.",
        "sources": [ACTIONS],
        "anchor": "claude_code_action",
        "relation": "constrained_by",
        "note": "OIDC token permission hangs on the existing Claude Code Action anchor.",
        "attributes": {"area": "github-actions", "permission": "id-token: write", "authentication": "GitHub OIDC federation"},
    },
    {
        "id": "doc_action_organization_rollout_secret_scope",
        "class": "CIIntegration",
        "label": "Claude Action organization rollout: organization-level GitHub App, shared Actions secret and reusable or per-repo workflow",
        "summary": "Official organization setup: install the Claude GitHub App once at organization level for all or selected repositories; store the authentication secret as an organization-level Actions secret so each repository does not need its own copy; add the workflow file to each eligible repository or define one reusable workflow that repositories call. A shared repository secret uses a Console API key rather than an OAuth token.",
        "sources": [ACTIONS],
        "anchor": "claude_code_action",
        "relation": "integrates_with",
        "note": "Organization rollout configuration hangs on the existing Action integration anchor.",
        "attributes": {"area": "github-actions", "deployment_scope": "organization"},
    },
    {
        "id": "doc_action_scheduled_workflow_default_branch_activity_boundary",
        "class": "SecurityBoundary",
        "label": "Scheduled Action workflow runs from the default branch; public schedules stop after 60 days without repository activity",
        "summary": "Official GitHub Actions scheduling boundary: GitHub runs scheduled workflows only from the default branch. In public repositories, GitHub disables the schedule after 60 days without repository activity. This entry records the documented platform availability rule for scheduled Action runs.",
        "sources": [ACTIONS],
        "anchor": "action_automation",
        "relation": "constrained_by",
        "note": "Schedule branch and activity boundary hangs on the existing Action automation anchor.",
        "attributes": {"area": "github-actions", "platform_rule": "default branch; 60-day activity limit for public repos"},
    },
    {
        "id": "doc_action_skill_prompt_invocation_boundary",
        "class": "Capability",
        "label": "Action prompt can invoke a repository skill or namespaced plugin skill after checkout and plugin install",
        "summary": "Official Action use case: the prompt input accepts a skill invocation as well as plain text. Repository .claude/skills/ files are available after actions/checkout; a packaged plugin skill requires the plugin to be installed through plugin_marketplaces and plugins, then called as the namespaced /plugin-name:skill-name prompt. This entry records the public skill/tool-availability boundary, not plugin marketplace internals.",
        "sources": [ACTIONS],
        "anchor": "ci_action_params",
        "relation": "exposes",
        "note": "Skill prompt invocation hangs on the existing Action input-parameter anchor.",
        "attributes": {"area": "github-actions", "invocation": "prompt input"},
    },
    {
        "id": "doc_checkpoint_double_esc_vim_input_history_boundary",
        "class": "Session",
        "label": "Checkpoint rewind double-Esc rule: empty prompt opens menu; text double-Esc clears and keeps input history",
        "summary": "Official checkpointing documentation: /rewind opens the rewind menu; pressing Esc twice opens it when the prompt input is empty. In vim mode, double Esc is pressed from NORMAL mode. Outside vim mode, if the prompt contains text, double Esc clears the text instead; the cleared text remains in input history and can be recalled with Up after the rewind session.",
        "sources": [CHECKPOINT],
        "anchor": "checkpoint_rewind_actions",
        "relation": "integrates_with",
        "note": "Rewind keyboard boundary hangs on the existing rewind action anchor.",
        "attributes": {"area": "checkpointing", "keyboard": "Esc twice"},
    },
    {
        "id": "doc_checkpoint_rewound_messages_return_boundary",
        "class": "Session",
        "label": "Rewound messages can return before the next prompt; restore conversation again or send a prompt before exiting",
        "summary": "Official checkpointing edge case: messages returned after rewinding can reappear before the next prompt. To remove them again, run /rewind in the session and select the same prompt, then Restore conversation. Before exiting, send Claude a prompt because Claude Code saves the rewound conversation together with that prompt; restored files remain as rewind left them.",
        "sources": [CHECKPOINT],
        "anchor": "checkpoint_resume_persist",
        "relation": "integrates_with",
        "note": "Returned-message boundary hangs on the existing persistent checkpoint anchor.",
        "attributes": {"area": "checkpointing", "state_rule": "rewound conversation saved with next prompt"},
    },
    {
        "id": "doc_checkpoint_clear_previous_session_rewind_entry",
        "class": "Session",
        "label": "Rewind after /clear exposes a previous-session resume entry until exit or another session resumes",
        "summary": "Official checkpointing boundary: if /clear ran earlier in the same Claude Code process, the rewind menu shows an additional top entry labeled /resume <session-id> (previous session). Selecting it resumes the conversation active before /clear. The entry remains available only until Claude Code exits or a different session resumes.",
        "sources": [CHECKPOINT],
        "anchor": "session_checkpoint",
        "relation": "integrates_with",
        "note": "Cleared-session rewind entry hangs on the existing checkpoint session anchor.",
        "attributes": {"area": "checkpointing", "entry_label": "/resume <session-id> (previous session)"},
    },
    {
        "id": "doc_checkpoint_guide_summary_preserves_files_and_transcript",
        "class": "Session",
        "label": "Checkpoint summary guidance: summary does not change files; original messages remain in transcript and optional context can guide focus",
        "summary": "Official checkpointing summary rule: summarizing does not change files on disk, and original messages remain in the session transcript, so Claude can still reference their details. To guide summary focus, highlight a Summarize option and type instructions in the add-context row, or use the number key to summarize immediately without instructions. Summary stays in the same session as a targeted /compact; /branch or claude --continue --fork-session preserves the original session for an alternative branch.",
        "sources": [CHECKPOINT],
        "anchor": "checkpoint_rewind_actions",
        "relation": "integrates_with",
        "note": "Summary preservation boundary hangs on the existing rewind action anchor.",
        "attributes": {"area": "checkpointing", "summary_scope": "same session; original transcript retained"},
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
            "license_status": "official-public-docs-derived",
            "permissions": "公开文档记录的运行边界；具体授权与运行时权限以官方 settings、权限模式和部署环境为准",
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
