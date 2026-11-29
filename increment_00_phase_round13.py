#!/usr/bin/env python3
"""Cron 17623624891394 round 13: append verified official settings-reference concepts.

Rules:
- Re-read the disk JSON before writing; dedupe by ID, label and relation triple.
- Only official public documentation sources; every instance must anchor to an existing ID.
- No internal source layout, unreleased algorithm detail, secret, bypass or speculative fact.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "claude_code_ontology.json"
SETTINGS = "https://code.claude.com/docs/en/settings-reference.md"

NEW = [
    {
        "id": "setting_always_thinking_enabled",
        "class": "Capability",
        "label": "alwaysThinkingEnabled: per-session extended-thinking on/off setting and model/provider limit",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: alwaysThinkingEnabled=false turns extended thinking off for every session; true has no effect because thinking is on by default. On models that always think, false has no effect; third-party providers omit the thinking parameter instead of disabling adaptive reasoning. MAX_THINKING_TOKENS overrides this key for one session.",
        "sources": [SETTINGS],
        "attributes": {"setting": "alwaysThinkingEnabled", "type": "boolean", "session_override": "MAX_THINKING_TOKENS"},
        "anchor": "setting_advisor_model",
        "relation": "integrates_with",
        "note": "Model response setting anchored to existing advisor-model settings entry.",
    },
    {
        "id": "setting_fast_mode_per_session_opt_in",
        "class": "Capability",
        "label": "fastModePerSessionOptIn: require each session to opt in to saved fast mode",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: when fastModePerSessionOptIn is true, a saved fastMode=true no longer enables fast mode at session start; each session must run /fast if desired. A fastMode value passed through --settings still counts unless managed settings set this key. Team or Enterprise owners can deploy it through server-managed settings; managed setting refuses /fast on in non-interactive, VS Code extension and cloud sessions.",
        "sources": [SETTINGS],
        "attributes": {"setting": "fastModePerSessionOptIn", "type": "boolean", "default": "false"},
        "anchor": "cfg_fast_mode",
        "relation": "integrates_with",
        "note": "Per-session opt-in rule anchored to existing fastMode setting entry.",
    },
    {
        "id": "setting_skip_dangerous_mode_permission_prompt",
        "class": "PermissionMode",
        "label": "skipDangerousModePermissionPrompt: suppress confirmation before entering bypassPermissions",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: skipDangerousModePermissionPrompt=true skips the confirmation dialog before a session enters bypassPermissions, whether via --dangerously-skip-permissions or defaultMode. The dialog normally appears; an untrusted repository cannot skip it. Background sessions count only user and managed settings. This records the confirmation-skip boundary, not a bypass mechanism.",
        "sources": [SETTINGS],
        "attributes": {"setting": "skipDangerousModePermissionPrompt", "type": "boolean", "mode": "bypassPermissions"},
        "anchor": "perm_bypass",
        "relation": "constrained_by",
        "note": "Dangerous-mode confirmation gate anchored to existing bypassPermissions mode.",
    },
    {
        "id": "setting_sandbox_ignore_violations",
        "class": "SecurityBoundary",
        "label": "sandbox.ignoreViolations: suppress expected denied-path violation reports without removing the block",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: ignoreViolations maps command substrings to violation substrings, usually paths, so expected probes such as a tool checking /etc/hosts do not appear as violations. The sandbox still blocks the access; only the report is suppressed. Project and local settings have limits under an admin-required sandbox.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.ignoreViolations", "structure": "command-substring to violation-substring array"},
        "anchor": "doc_sandbox_os_enforcement",
        "relation": "constrained_by",
        "note": "Violation reporting suppression anchored to OS-level sandbox enforcement.",
    },
    {
        "id": "setting_sandbox_weaker_nested_sandbox",
        "class": "SecurityBoundary",
        "label": "sandbox.enableWeakerNestedSandbox: reuse container /proc instead of mounting a fresh one",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: inside an unprivileged Docker container, bubblewrap cannot mount a fresh /proc. enableWeakerNestedSandbox=true bind-mounts the container's existing /proc, exposing process information a fresh mount would hide. The official boundary states this reduces security and should be used only when the outer container already provides isolation; Linux and WSL2 only.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.enableWeakerNestedSandbox", "platforms": ["Linux", "WSL2"], "security_effect": "reduced isolation"},
        "anchor": "doc_sandbox_os_enforcement",
        "relation": "constrained_by",
        "note": "Weakened nested-container isolation anchored to OS sandbox primitives.",
    },
    {
        "id": "setting_sandbox_weaker_network_isolation",
        "class": "SecurityBoundary",
        "label": "sandbox.enableWeakerNetworkIsolation: macOS trustd access for Go CLI TLS verification behind a MITM proxy",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: enableWeakerNetworkIsolation lets macOS sandboxed commands reach com.apple.trustd.agent so Go tools such as gh, gcloud and terraform can verify TLS when network.httpProxyPort is used with a MITM proxy and custom CA. The documentation states this opens a potential data-exfiltration path through the trust service; without a MITM proxy, excludedCommands is the recommended alternative.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.enableWeakerNetworkIsolation", "macos_service": "com.apple.trustd.agent"},
        "anchor": "doc_sandbox_network_isolation",
        "relation": "constrained_by",
        "note": "Weakened macOS network isolation anchored to existing sandbox network isolation.",
    },
    {
        "id": "setting_sandbox_allow_apple_events",
        "class": "SecurityBoundary",
        "label": "sandbox.allowAppleEvents: permit macOS Apple Events from sandboxed commands",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: allowAppleEvents lets open, osascript and URL-opening tools send Apple Events on macOS; without it they fail with error -600. The documentation states this removes code-execution isolation: sandboxed commands can launch other unsandboxed applications and send AppleScript to running apps, subject to macOS TCC automation consent. Use excludedCommands for a single trusted tool when isolation must be kept.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.allowAppleEvents", "scope": "User or managed", "platform": "macOS"},
        "anchor": "doc_sandbox_os_enforcement",
        "relation": "constrained_by",
        "note": "Apple Events isolation widening anchored to OS-level sandbox enforcement.",
    },
    {
        "id": "setting_sandbox_allow_nested_user_namespaces",
        "class": "SecurityBoundary",
        "label": "sandbox.allowNestedUserNamespaces: permit Linux/WSL2 user-namespace creation with explicit loss of boundary reliance",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: allowNestedUserNamespaces lets Chromium/Electron sandboxes, nested bubblewrap and unshare create namespaces on Linux and WSL2. Enabling it turns off a security boundary: sandboxed code can end up outside the sandbox, and protected paths or credential-files entries must not be relied on to stop a malicious command. Project/local true values are ignored; a subprocess env-scrub setting also ignores true from every source.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.allowNestedUserNamespaces", "platforms": ["Linux", "WSL2"], "required_version": "2.1.305"},
        "anchor": "doc_sandbox_os_enforcement",
        "relation": "constrained_by",
        "note": "Nested namespace permission anchored to OS sandbox enforcement and its loss-of-isolation warning.",
    },
    {
        "id": "setting_sandbox_bwrap_path",
        "class": "IntegrationArtifact",
        "label": "sandbox.bwrapPath: managed absolute path to a bubblewrap binary outside PATH",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: bwrapPath points the Linux/WSL2 sandbox at a bubblewrap binary installed outside PATH, such as a vendored copy on an air-gapped host. Claude Code uses it for startup dependency checks and each sandboxed command wrap. Only managed settings may set it; relative paths are dropped and fall back to PATH lookup.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.bwrapPath", "scope": "Managed", "required_platforms": ["Linux", "WSL2"]},
        "anchor": "doc_sandbox_dependency_bubblewrap_socat",
        "relation": "depends_on",
        "note": "Managed bubblewrap path anchored to existing sandbox dependency entry.",
    },
    {
        "id": "setting_sandbox_socat_path",
        "class": "IntegrationArtifact",
        "label": "sandbox.socatPath: managed absolute path to the socat proxy binary outside PATH",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: socatPath points the sandbox network proxy at a socat binary installed outside PATH. Only managed settings may set it; relative paths are dropped and PATH lookup remains the fallback. This records the binary-location boundary, not network permissions themselves.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.socatPath", "scope": "Managed", "required_platforms": ["Linux", "WSL2"]},
        "anchor": "doc_sandbox_dependency_bubblewrap_socat",
        "relation": "depends_on",
        "note": "Managed socat path anchored to existing sandbox dependency entry.",
    },
    {
        "id": "setting_sandbox_credentials_plaintext_inject",
        "class": "SecurityBoundary",
        "label": "sandbox.credentials.allowPlaintextInject: allow masked-credential injection on plain HTTP",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: allowPlaintextInject permits mask substitution on plain HTTP as well as TLS-terminated HTTPS. On plain HTTP the upstream identity is unverified and the credential travels in cleartext, so the official guidance leaves it off outside trusted test networks. The setting honors only user, managed and --settings sources for mask behavior.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.credentials.allowPlaintextInject", "default": "false"},
        "anchor": "doc_sandbox_mask_credentials",
        "relation": "constrained_by",
        "note": "Plain HTTP credential injection boundary anchored to credential masking.",
    },
    {
        "id": "setting_sandbox_credentials_aws_pairs",
        "class": "SecurityBoundary",
        "label": "sandbox.credentials.awsPairs: group custom-named masked variables into one AWS SigV4 credential",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: awsPairs links accessKeyIdVar, secretAccessKeyVar and optional sessionTokenVar entries for non-standard AWS variable names; the conventional AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and AWS_SESSION_TOKEN trio pairs automatically. Each named variable must be a whole-value mask envVars entry without extract or decode, and fills one slot across all pairs. The proxy re-signs only on hosts named in the access key entry's injectHosts.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.credentials.awsPairs", "required_version": "2.1.224"},
        "anchor": "doc_sandbox_mask_credentials",
        "relation": "constrained_by",
        "note": "Custom AWS credential pairing anchored to credential masking and signing boundary.",
    },
    {
        "id": "setting_sandbox_credentials_sigv4",
        "class": "SecurityBoundary",
        "label": "sandbox.credentials.sigv4: deny or passthrough policy for non-resignable AWS request forms",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: sigv4 chooses what the proxy does with streaming aws-chunked uploads, presigned URLs and SigV4A asymmetric signatures that it cannot re-sign. Each form can be deny, which fails the request, or passthrough, which forwards the request signed with the masked placeholder so AWS rejects it. This applies only to requests signed with a masked pair's placeholder access key ID; unset defaults to deny for every form.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.credentials.sigv4", "forms": ["streaming", "presigned", "sigv4a"], "required_version": "2.1.224"},
        "anchor": "doc_sandbox_mask_credentials",
        "relation": "constrained_by",
        "note": "Non-resignable AWS request policy anchored to credential masking.",
    },
    {
        "id": "setting_sandbox_network_all_unix_sockets",
        "class": "SecurityBoundary",
        "label": "sandbox.network.allowAllUnixSockets: allow every sandboxed Unix/VM socket connection",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: allowAllUnixSockets=true permits sandboxed commands to connect to every Unix socket; on Linux and WSL2 it also permits AF_VSOCK VM sockets. The Linux/WSL2 seccomp filter otherwise blocks AF_UNIX calls when present; on macOS only paths listed in allowUnixSockets are permitted. On WSL2, true also reopens the interop socket used to launch Windows binaries such as cmd.exe and powershell.exe.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.network.allowAllUnixSockets", "families": ["AF_UNIX", "AF_VSOCK"]},
        "anchor": "doc_sandbox_network_isolation",
        "relation": "constrained_by",
        "note": "Socket-wide allow rule anchored to existing sandbox network isolation.",
    },
    {
        "id": "setting_sandbox_network_allow_local_binding",
        "class": "SecurityBoundary",
        "label": "sandbox.network.allowLocalBinding: macOS sandboxed port listening and localhost connections",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: allowLocalBinding lets macOS sandboxed commands listen on network ports, for example to start a dev server, and connect to any localhost port. A command listening on a non-loopback address can accept connections from other machines. The key has no effect on Linux and WSL2, where each sandboxed command has its own loopback interface.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.network.allowLocalBinding", "platform": "macOS"},
        "anchor": "doc_sandbox_network_isolation",
        "relation": "constrained_by",
        "note": "Local binding permission anchored to sandbox network isolation.",
    },
    {
        "id": "setting_sandbox_network_allow_mach_lookup",
        "class": "SecurityBoundary",
        "label": "sandbox.network.allowMachLookup: list permitted macOS XPC/Mach service names",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: allowMachLookup lists additional XPC and Mach service names the macOS sandbox may look up, such as services used by the iOS Simulator or Playwright. A trailing single wildcard matches a prefix; a standalone wildcard matches every service. Listed services reachable from the sandbox are not confined by the sandbox as to what those services do for the command.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.network.allowMachLookup", "type": "array of service names"},
        "anchor": "doc_sandbox_network_isolation",
        "relation": "constrained_by",
        "note": "Mach/XPC service allowlist anchored to network isolation.",
    },
    {
        "id": "setting_sandbox_network_allow_managed_domains_only",
        "class": "SecurityBoundary",
        "label": "sandbox.network.allowManagedDomainsOnly: lock domain allowlist to managed settings",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: when allowManagedDomainsOnly is true, the sandbox honors only allowedDomains and WebFetch(domain:...) rules from managed settings, ignores domains from user, project, local and --settings files, and blocks non-allowed domains automatically instead of prompting. Denied domains still merge from every loaded source. While true, the sandbox is admin-required and only managed settings can set a proxy port.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.network.allowManagedDomainsOnly", "scope": "Managed"},
        "anchor": "doc_sandbox_network_isolation",
        "relation": "constrained_by",
        "note": "Managed-only domain lock anchored to existing network isolation boundary.",
    },
    {
        "id": "setting_sandbox_network_http_proxy_port",
        "class": "IntegrationArtifact",
        "label": "sandbox.network.httpProxyPort: custom local HTTP proxy for sandboxed traffic",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: httpProxyPort points the sandbox at a local TCP HTTP proxy instead of Claude Code's own proxy, used by organizations to inspect HTTPS, apply filtering or log requests. Once a proxy takes over filtering, Claude Code stops applying its domain lists and network prompts to traffic sent there. Set socksProxyPort too if the proxy must also carry SOCKS; unset means Claude Code runs its own HTTP proxy.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.network.httpProxyPort", "type": "local TCP port"},
        "anchor": "doc_sandbox_custom_proxy",
        "relation": "integrates_with",
        "note": "HTTP proxy port anchored to existing custom-proxy documentation entry.",
    },
    {
        "id": "setting_sandbox_network_socks_proxy_port",
        "class": "IntegrationArtifact",
        "label": "sandbox.network.socksProxyPort: custom local SOCKS5 proxy for sandboxed traffic",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: socksProxyPort points the sandbox at a local SOCKS5 proxy instead of Claude Code's own SOCKS proxy. The proxy takes over filtering, and Claude Code stops applying domain lists and network prompts to traffic sent there. With only one of HTTP and SOCKS proxy set, Claude Code still runs its own proxy for the other protocol; unset means its own SOCKS proxy runs.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.network.socksProxyPort", "type": "local TCP port", "proxy": "SOCKS5"},
        "anchor": "doc_sandbox_custom_proxy",
        "relation": "integrates_with",
        "note": "SOCKS proxy port anchored to existing custom-proxy documentation entry.",
    },
    {
        "id": "setting_sandbox_network_tls_terminate",
        "class": "SecurityBoundary",
        "label": "sandbox.network.tlsTerminate: sandbox proxy TLS termination for HTTPS inspection and masked credentials",
        "license_status": "official-document-derived-entry",
        "summary": "Official settings-reference: tlsTerminate makes the sandbox proxy terminate TLS so it can read HTTPS request contents. The feature is experimental; mask credential substitution requires it. An empty object generates an ephemeral session certificate authority, or caCertPath and caKeyPath select an own CA. A repository cannot enable it or supply a CA; among honored sources the highest-precedence value wins: managed settings, --settings, then user settings.",
        "sources": [SETTINGS],
        "attributes": {"setting": "sandbox.network.tlsTerminate", "experimental": True, "fields": ["caCertPath", "caKeyPath"]},
        "anchor": "doc_sandbox_mask_credentials",
        "relation": "constrained_by",
        "note": "TLS termination boundary anchored to credential masking, because mask injection depends on it.",
    },
]


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    existing_instances = {i["id"]: i for i in data["instances"]}
    existing_labels = {i["label"].lower() for i in data["instances"]}
    existing_relations = {(r["source_id"], r["relation"], r["target_id"]) for r in data["relations"]}
    anchor_ids = set(existing_instances)

    added_instances = []
    added_relations = []

    for item in NEW:
        if item["id"] in existing_instances:
            continue
        if item["label"].lower() in existing_labels:
            continue
        if item["anchor"] not in anchor_ids:
            raise SystemExit(f"Missing anchor: {item['anchor']}")

        instance = {
            "id": item["id"],
            "class": item["class"],
            "label": item["label"],
            "license_status": item["license_status"],
            "summary": item["summary"],
            "sources": item["sources"],
            "attributes": item["attributes"],
        }
        data["instances"].append(instance)
        existing_instances[item["id"]] = instance
        added_instances.append(instance)

        triple = (item["id"], item["relation"], item["anchor"])
        if triple not in existing_relations:
            anchor = next(i for i in data["instances"] if i["id"] == item["anchor"])
            relation = {
                "source_id": item["id"],
                "source_label": item["label"],
                "relation": item["relation"],
                "relation_label": item["relation"],
                "target_id": item["anchor"],
                "target_label": anchor["label"],
                "channel_or_note": item["note"],
            }
            data["relations"].append(relation)
            existing_relations.add(triple)
            added_relations.append(relation)

    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"added instances={len(added_instances)} relations={len(added_relations)}")
    print(f"total instances={len(data['instances'])} relations={len(data['relations'])} boundaries={len(data['boundaries'])}")


if __name__ == "__main__":
    main()
