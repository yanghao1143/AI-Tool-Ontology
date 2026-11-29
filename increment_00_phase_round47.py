#!/usr/bin/env python3
"""Round 47: verified Agent SDK message/input, SessionStore behavior and changelog boundaries."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
DOC_STREAM = "https://code.claude.com/docs/en/agent-sdk/streaming-output"
DOC_INPUT = "https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode"
DOC_STORE = "https://code.claude.com/docs/en/agent-sdk/session-storage"
DOC_LEGAL = "https://code.claude.com/docs/en/legal-and-compliance"
CHANGELOG = "https://code.claude.com/docs/en/changelog"
DOC_DEPLOY = "https://code.claude.com/docs/en/secure-deployment"
DOC_SECURITY = "https://code.claude.com/docs/en/security-guidance"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {x["id"] for x in data["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}

new_instances = [
    {
        "id": "doc_sdk_compact_boundary_message_type",
        "class": "AgentSDK",
        "label": "SDK compact-boundary message: SDKCompactBoundaryMessage in TypeScript; Python SystemMessage subtype compact_boundary",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public SDK stream-message type contract; no internal transcript storage implementation.",
        "summary": "Official streaming-output documentation lists the compact boundary message as a normal non-StreamEvent loop message: TypeScript exposes SDKCompactBoundaryMessage, while Python uses a SystemMessage whose subtype is compact_boundary. It marks where conversation history was compacted, complementing the already-recorded System, Assistant, User, Stream and Result message types.",
        "sources": [DOC_STREAM],
        "attributes": {
            "typescript_type": "SDKCompactBoundaryMessage",
            "python_type": "SystemMessage",
            "python_subtype": "compact_boundary",
        },
    },
    {
        "id": "doc_sdk_typescript_stream_input_queue_callbacks",
        "class": "AgentSDK",
        "label": "TypeScript streaming input queue: pushMessage() adds messages, closeInput() closes the chat, userMessages() reads the queue as an SDKUserMessage generator",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public Agent SDK application-input contract; queue state belongs to the host application wrapper.",
        "summary": "Official streaming-input documentation describes the TypeScript host-side queue: the input handler calls pushMessage(text) for each user message, closeInput() when the chat closes, and userMessages() is the async generator passed as query()'s prompt. The generator reads from the queue and waits when it is empty until a message arrives or the chat closes.",
        "sources": [DOC_INPUT],
        "attributes": {
            "queue_functions": ["pushMessage()", "closeInput()", "userMessages()"],
            "message_type": "SDKUserMessage",
        },
    },
    {
        "id": "doc_sdk_user_message_priority_same_response",
        "class": "AgentSDK",
        "label": "SDK follow-up message priority field controls when a message pushed during a response shares that response",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public SDK message-ordering field; this records dispatch semantics, not an internal scheduling algorithm.",
        "summary": "Official streaming-input documentation states messages pushed while a response is running can share one response. The SDKUserMessage priority field chooses when Claude reads the queued message; otherwise queued messages follow the documented message versus command/shell-command dispatch order.",
        "sources": [DOC_INPUT],
        "attributes": {
            "field": "priority",
            "applies_to": "messages pushed during an active response",
        },
    },
    {
        "id": "doc_sdk_interrupt_error_during_execution_pending_messages",
        "class": "AgentSDK",
        "label": "interrupt() ends the active response with error_during_execution; unread messages still reach Claude after that result",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public interruption lifecycle for Python ClaudeSDKClient and TypeScript Query objects; session stays open after interruption.",
        "summary": "Official streaming-input documentation: calling interrupt() stops a response partway through and keeps the session open. That response finishes with an error_during_execution result; messages already sent but not yet read still reach Claude after the interrupted response ends. In Python, a receive_response loop ends at the interrupted ResultMessage, and the next message is sent after it arrives.",
        "sources": [DOC_INPUT],
        "attributes": {
            "result_subtype": "error_during_execution",
            "python_client": "ClaudeSDKClient.interrupt()",
            "typescript_object": "Query returned by query()",
        },
    },
    {
        "id": "doc_sdk_session_store_append_uuid_deduplication",
        "class": "SecurityBoundary",
        "label": "SessionStore append must deduplicate by entry.uuid; entries without a uuid are retained because retries can redeliver a batch",
        "license_status": "official-public-documentation-entry",
        "permissions": "External adapter persistence contract; prevents duplicate transcript entries, not an internal source-code algorithm.",
        "summary": "Official SessionStore documentation warns an append() retry can redeliver entries that already landed. Adapter implementations should deduplicate by entry.uuid, while keeping every entry that has no uuid. The best-effort mirror also emits mirror_error after retries fail and drops the batch without interrupting the agent.",
        "sources": [DOC_STORE],
        "attributes": {
            "dedupe_key": "entry.uuid",
            "retry_policy": "up to two retries after the first append attempt",
            "warning_message": "mirror_error",
        },
    },
    {
        "id": "doc_sdk_session_store_retention_adapter_responsibility",
        "class": "SecurityBoundary",
        "label": "SessionStore never deletes entries itself; retention expiry, lifecycle cleanup and compliance policy are the adapter's responsibility",
        "license_status": "official-public-documentation-entry",
        "permissions": "Data-retention boundary for external transcript adapters; local CLAUDE_CONFIG_DIR transcripts follow cleanupPeriodDays independently.",
        "summary": "Official SessionStore documentation states the SDK never deletes from the store on its own. The adapter must apply its backend expiry, lifecycle mechanism, or scheduled cleanup according to compliance requirements. A run resumed from the store leaves no local transcript, so for those runs the store's retention is the only retention.",
        "sources": [DOC_STORE],
        "attributes": {
            "store_retention": "adapter-managed",
            "local_transcript_retention": "cleanupPeriodDays sweep",
        },
    },
    {
        "id": "doc_sdk_store_mirror_conflicting_persist_checkpoint_options",
        "class": "SecurityBoundary",
        "label": "SessionStore mirror conflicts with persistSession: false and file checkpointing; the SDK throws at startup if combined",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public startup option-compatibility boundary; prevents a mirror with no local-write source or non-mirrored file backups.",
        "summary": "Official SessionStore documentation records two incompatible options: TypeScript persistSession: false turns off the local writes the mirror is built from, and Python has no equivalent; enableFileCheckpointing writes file backups directly to local disk and the SDK does not mirror them. Combining either with a store causes the SDK to throw at startup.",
        "sources": [DOC_STORE],
        "attributes": {
            "conflicting_options": ["persistSession: false", "enableFileCheckpointing"],
            "failure_stage": "startup",
        },
    },
    {
        "id": "doc_deployment_vm_isolation_strength_performance_complexity_tradeoff",
        "class": "SecurityBoundary",
        "label": "VM isolation tier: Firecracker/QEMU VMs provide excellent isolation with high overhead and medium-to-high operational complexity",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public deployment isolation-tradeoff guidance; no host kernel or internal runtime implementation detail.",
        "summary": "Official secure-deployment documentation compares isolation technologies: sandbox runtime has very low overhead and low complexity, Docker containers are setup-dependent with low overhead, gVisor adds medium/high overhead, while VMs such as Firecracker or QEMU offer excellent isolation when correctly configured but have high overhead and medium-to-high complexity. Claude Code or the Agent SDK application runs inside whichever isolation boundary is selected.",
        "sources": [DOC_DEPLOY],
        "attributes": {
            "examples": ["Firecracker", "QEMU"],
            "strength": "excellent with correct setup",
            "performance_overhead": "high",
            "complexity": "medium/High",
        },
    },
    {
        "id": "doc_deployment_container_readonly_code_host_sensitive_mount_boundary",
        "class": "SecurityBoundary",
        "label": "Hardened container mounts code read-only; sensitive host directories such as ~/.ssh, ~/.aws and ~/.config must not be mounted",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public filesystem hardening boundary; recorded at deployment-policy level, not as a host secret.",
        "summary": "Official secure-deployment documentation shows a workspace code mount with :ro so the agent can analyze but not modify code, and warns against mounting sensitive host directories such as ~/.ssh, ~/.aws, or ~/.config. This complements the existing dropped-capabilities, seccomp, root-filesystem, network, memory, CPU and PID limit entries.",
        "sources": [DOC_DEPLOY],
        "attributes": {
            "read_only_mount": "/workspace:ro",
            "excluded_host_paths": ["~/.ssh", "~/.aws", "~/.config"],
        },
    },
    {
        "id": "doc_deployment_container_proxy_socket_network_none_allowlist",
        "class": "Channel",
        "label": "With --network none, a host-side proxy socket carries outbound traffic; proxy allowlists, injected credentials and traffic logging are deployment controls",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public network egress channel boundary; credentials remain outside the container and proxy-side.",
        "summary": "Official secure-deployment documentation: --network none blocks DNS and direct external connections inside the container. A proxy runs on the host and exposes a Unix socket mounted into the container, so outbound requests leave through that proxy. The proxy may enforce domain allowlists, inject credentials and log traffic; the allowlist still permits any request to an allowed domain, so operators list only needed domains.",
        "sources": [DOC_DEPLOY],
        "attributes": {
            "container_network": "--network none",
            "transport": "Unix proxy socket",
            "proxy_controls": ["domain allowlist", "credential injection", "traffic logging"],
        },
    },
    {
        "id": "doc_legal_credential_oauth_subscription_vs_api_key_developer_boundary",
        "class": "SecurityBoundary",
        "label": "OAuth tokens are for subscription purchasers; developers building products use API-key authentication, with separate third-party provider credential management",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public authentication and credential-use policy; this records the official use-case boundary, not token material.",
        "summary": "Official legal-and-compliance documentation: OAuth authentication is intended exclusively for Free, Pro, Max, Ultra, Team and Enterprise subscription purchasers and ordinary subscription use. Developers building products or services that interact with Claude capabilities, including Agent SDK applications, authenticate with API keys. Customers may still provision and manage their own API keys or third-party inference-provider credentials; Anthropic may enforce restrictions without prior notice.",
        "sources": [DOC_LEGAL],
        "attributes": {
            "oauth_scope": "subscription purchaser ordinary use",
            "developer_scope": "API-key authentication",
        },
    },
    {
        "id": "entry_2_1_332_foundry_default_sonnet_5_5_deploy_or_env_override",
        "class": "ModelService",
        "label": "Microsoft Foundry default model is Sonnet 5.5; deploy claude-sonnet-5-5 or set ANTHROPIC_DEFAULT_SONNET_MODEL to a deployed model",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public changelog model-policy fact; model service binding remains under Anthropic commercial terms.",
        "summary": "Official 2.1.332 changelog states Microsoft Foundry's default model changed to Sonnet 5.5. Operators deploy claude-sonnet-5-5, or set ANTHROPIC_DEFAULT_SONNET_MODEL to a model they have deployed. This complements the separate Foundry sonnet/opus alias mapping entry.",
        "sources": [CHANGELOG],
        "attributes": {
            "platform": "Microsoft Foundry",
            "default_model": "Sonnet 5.5",
            "override_env": "ANTHROPIC_DEFAULT_SONNET_MODEL",
        },
    },
    {
        "id": "entry_2_1_332_claude_p_sdk_hosted_session_startup_memory",
        "class": "Capability",
        "label": "claude -p and SDK-hosted sessions reduce memory use at the start of a conversation",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public changelog memory-usage improvement; records lifecycle scope, not internal allocator details.",
        "summary": "Official 2.1.332 changelog improves memory use of claude -p and SDK-hosted sessions at the start of a conversation. This complements the existing separate improvements for resuming long conversations and startup with MCP servers that list many tools; it concerns initial session memory rather than resumed transcript size.",
        "sources": [CHANGELOG],
        "attributes": {
            "affected_modes": ["claude -p", "SDK-hosted session"],
            "scope": "start of a conversation",
        },
    },
    {
        "id": "entry_2_1_332_named_pipe_no_writer_timed_out_20_seconds",
        "class": "Session",
        "label": "Read, @-mentions and compaction fail after 20 seconds on a named pipe with no writer, such as a locked secrets-manager .env mount",
        "license_status": "official-public-documentation-entry",
        "permissions": "Public changelog timeout boundary; prevents hanging on an unattached local pipe.",
        "summary": "Official 2.1.332 changelog fixes Read, @-mentions and compaction hanging on a named pipe that nothing writes to, for example a .env mounted by a locked secrets manager. The read now fails after a 20-second timeout instead of waiting indefinitely.",
        "sources": [CHANGELOG],
        "attributes": {
            "timeout_seconds": 20,
            "affected_paths": ["Read", "@-mentions", "compaction"],
        },
    },
]

relations = [
    ("doc_sdk_compact_boundary_message_type", "integrates_with", "doc_sdk_agent_loop_message_types", "Compact-boundary message attaches to the existing SDK loop message-type anchor.", DOC_STREAM),
    ("doc_sdk_typescript_stream_input_queue_callbacks", "integrates_with", "doc_sdk_streaming_input_session_mode", "TypeScript queue callbacks attach to the existing streaming-input session anchor.", DOC_INPUT),
    ("doc_sdk_typescript_stream_input_queue_callbacks", "integrates_with", "agent_sdk_typescript", "Host-side queue wrapper belongs to the TypeScript Agent SDK surface.", DOC_INPUT),
    ("doc_sdk_user_message_priority_same_response", "integrates_with", "doc_sdk_typescript_stream_input_queue_callbacks", "Message priority field applies to the documented TypeScript SDKUserMessage queue input.", DOC_INPUT),
    ("doc_sdk_interrupt_error_during_execution_pending_messages", "integrates_with", "doc_sdk_streaming_input_session_mode", "Interrupt lifecycle attaches to the existing open-session streaming-input anchor.", DOC_INPUT),
    ("doc_sdk_session_store_append_uuid_deduplication", "integrates_with", "doc_sdk_session_store_mirror_best_effort", "UUID deduplication attaches to the existing best-effort mirror retry and mirror_error boundary.", DOC_STORE),
    ("doc_sdk_session_store_retention_adapter_responsibility", "constrained_by", "doc_sdk_session_store_compaction_message_chain", "Store retention policy hangs on the SessionStore transcript chain anchor; raw versus compacted history remains a separate documented behavior.", DOC_STORE),
    ("doc_sdk_store_mirror_conflicting_persist_checkpoint_options", "constrained_by", "doc_sdk_session_store_mirror_best_effort", "Startup incompatibility attaches to the existing mirror-write SessionStore boundary.", DOC_STORE),
    ("doc_deployment_vm_isolation_strength_performance_complexity_tradeoff", "constrained_by", "doc_deployment_gvisor_userspace_syscall_intercept_kernel_attack_surface", "VM tier attaches to the existing gVisor/kernel-isolation comparison anchor.", DOC_DEPLOY),
    ("doc_deployment_container_readonly_code_host_sensitive_mount_boundary", "integrates_with", "doc_deployment_container_hardening_cap_drop_read_only_network_pids_memory_cpu", "Read-only code mount and excluded host paths attach to the existing hardened-container controls entry.", DOC_DEPLOY),
    ("doc_deployment_container_proxy_socket_network_none_allowlist", "connects_via", "doc_deployment_container_hardening_cap_drop_read_only_network_pids_memory_cpu", "Host proxy socket channel connects the hardened no-network container to outbound proxy egress.", DOC_DEPLOY),
    ("doc_legal_credential_oauth_subscription_vs_api_key_developer_boundary", "constrained_by", "model_service_claude", "Credential-use policy bounds authentication against the Claude model-service anchor.", DOC_LEGAL),
    ("entry_2_1_332_foundry_default_sonnet_5_5_deploy_or_env_override", "integrates_with", "doc_deployment_microsoft_foundry_azure", "Foundry default-model policy attaches to the existing Microsoft Foundry deployment anchor.", CHANGELOG),
    ("entry_2_1_332_claude_p_sdk_hosted_session_startup_memory", "integrates_with", "doc_sdk_streaming_input_session_mode", "Headless/SDK startup-memory scope attaches to the existing Agent SDK session input anchor.", CHANGELOG),
    ("entry_2_1_332_named_pipe_no_writer_timed_out_20_seconds", "constrained_by", "doc_sdk_session_store_compaction_message_chain", "Pipe timeout applies to transcript/compaction operations and hangs on the session transcript anchor.", CHANGELOG),
]

allowed_classes = {
    "Vendor", "ModelService", "CodingAgent", "APISurface", "Capability", "Protocol",
    "MemoryContext", "PermissionBoundary", "PluginSkill", "IntegrationArtifact", "Product",
    "AgentSDK", "ClientSDK", "SDKImplementation", "CIIntegration", "SecurityBoundary",
    "RepositoryArtifact", "Tool", "Session", "Surface", "Channel", "HookEvent", "Skill",
    "Plugin", "MemoryFile", "PermissionMode",
}
added_inst = 0
for inst in new_instances:
    if inst["id"] in existing_ids:
        continue
    missing = [k for k in ("id", "class", "label", "license_status", "summary") if not inst.get(k)]
    if missing:
        raise RuntimeError(f"Incomplete instance {inst['id']}: {missing}")
    if inst["class"] not in allowed_classes:
        raise RuntimeError(f"Unapproved TBox class for {inst['id']}: {inst['class']}")
    data["instances"].append(inst)
    existing_ids.add(inst["id"])
    added_inst += 1

added_rel = 0
for source, relation, target, note, source_url in relations:
    if source not in existing_ids or target not in existing_ids:
        raise RuntimeError(f"Missing anchor for relation {source} -> {relation} -> {target}")
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    source_label = next(i["label"] for i in data["instances"] if i["id"] == source)
    target_label = next(i["label"] for i in data["instances"] if i["id"] == target)
    data["relations"].append({
        "source_id": source,
        "source_label": source_label,
        "relation": relation,
        "relation_label": relation,
        "target_id": target,
        "target_label": target_label,
        "channel_or_note": note,
        "sources": [source_url],
    })
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added_instances={added_inst} added_relations={added_rel} total_instances={len(data['instances'])} total_relations={len(data['relations'])}")
