#!/usr/bin/env python3
"""Round 271: add verified Model Studio / Qwen ecosystem ABox entries."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]}

new_instances = [
    {
        "id": "product_openagentpack",
        "class": "Product",
        "label": "OpenAgentPack Managed-Agent IaC Control Plane (`agents` CLI / SDK)",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 source license applies to the repository and published packages; Managed Agent runtime, provider credentials, billing and cloud service terms remain separate Model Studio / provider documentation.",
        "summary": "Official Model Studio open-source control plane for managed AI agents: one `agents.yaml` or directory project declares model, instructions, tools, skills, environment, files and credential references; the CLI runs validate → plan → apply, supports drift recovery and provider portability, and includes a TypeScript SDK. Bailian is one documented provider alongside other supported providers.",
        "sources": [
            "https://github.com/modelstudioai/OpenAgentPack",
            "https://github.com/modelstudioai/OpenAgentPack/blob/main/LICENSE",
            "https://www.npmjs.com/package/@openagentpack/cli",
            "https://www.npmjs.com/package/@openagentpack/sdk",
        ],
        "attributes": {
            "organization": "modelstudioai",
            "repository": "OpenAgentPack",
            "package_cli": "@openagentpack/cli",
            "package_sdk": "@openagentpack/sdk",
            "boundary_note": "Open-source toolkit license does not transfer the hosted Managed Agent service, model permissions or cloud billing terms.",
        },
    },
    {
        "id": "repo_openagentpack_github",
        "class": "RepositoryArtifact",
        "label": "modelstudioai/OpenAgentPack Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Repository Apache-2.0 LICENSE and package manifests govern source and published packages; cloud provider configuration and API keys are not stored in the declaration beyond documented variable references.",
        "summary": "Official source repository for OpenAgentPack: declarative agent assets, Git/YAML review workflow, Terraform-style state and plan/apply, project Build/Publish snapshots, Playground session preview, provider adapters and the TypeScript SDK.",
        "sources": [
            "https://github.com/modelstudioai/OpenAgentPack",
            "https://github.com/modelstudioai/OpenAgentPack/blob/main/LICENSE",
        ],
        "attributes": {"host": "GitHub", "organization": "modelstudioai", "repository": "OpenAgentPack"},
    },
    {
        "id": "product_openagentkit",
        "class": "Product",
        "label": "OpenAgentKit Managed-Agent Application Delivery Kit",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 repository and package license; the self-hosted kit connects to hosted Managed Agents, whose runtime, permissions, sessions and billing follow Model Studio documentation and cloud service terms.",
        "summary": "Official Model Studio delivery kit for Managed Agent applications: self-hosted plaza web/H5 experience, admin console, Kit Server, reusable chat UI components, session runtime, React hooks and development skills. It exposes streaming messages, history, attachments, tool approvals, multi-agent cards, files and usage/quota management.",
        "sources": [
            "https://github.com/modelstudioai/OpenAgentKit",
            "https://github.com/modelstudioai/OpenAgentKit/blob/main/LICENSE",
            "https://modelstudioai.github.io/OpenAgentKit/",
        ],
        "attributes": {
            "organization": "modelstudioai",
            "repository": "OpenAgentKit",
            "runtime_packages": ["@openagentkit/sdk", "@openagentpack/kit-chat-ui", "@openagentpack/kit-server"],
            "boundary_note": "Kit source and SDK license are separate from the hosted Managed Agent runtime and Model Studio service terms.",
        },
    },
    {
        "id": "repo_openagentkit_github",
        "class": "RepositoryArtifact",
        "label": "modelstudioai/OpenAgentKit Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Repository Apache-2.0 LICENSE governs source; third-party dependencies remain under their own package licenses.",
        "summary": "Official source repository for OpenAgentKit, including web experience app, admin console, Kit Server, chat UI components, protocol/SDK session packages, developer skills, architecture/protocol documentation and examples.",
        "sources": [
            "https://github.com/modelstudioai/OpenAgentKit",
            "https://github.com/modelstudioai/OpenAgentKit/blob/main/LICENSE",
        ],
        "attributes": {"host": "GitHub", "organization": "modelstudioai", "repository": "OpenAgentKit"},
    },
    {
        "id": "product_openwork",
        "class": "Product",
        "label": "OpenWork Local-First ModelStudio Agent Desktop Application",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 source license applies to the desktop application; agent model calls, tools, local project access and permission confirmations are governed by the connected ModelStudio service and the desktop permission controls.",
        "summary": "Official ModelStudio local-first desktop application for AI agent workflows: multi-session management, local project workspaces, agent conversation and tool-call visibility, code execution and debugging, file/artifact preview, MCP and external tool connections, reusable skills, automated workflows and permission-mode controls for macOS, Windows and Linux.",
        "sources": [
            "https://github.com/modelstudioai/openwork",
            "https://github.com/modelstudioai/openwork/blob/main/LICENSE",
            "https://help.aliyun.com/zh/model-studio/",
        ],
        "attributes": {
            "organization": "modelstudioai",
            "repository": "openwork",
            "runtime_platforms": ["macOS", "Windows", "Linux"],
            "foundation_note": "README states OpenWork is adapted from Craft Agents OSS and builds on the Qwen Code agent runtime.",
        },
    },
    {
        "id": "repo_openwork_github",
        "class": "RepositoryArtifact",
        "label": "modelstudioai/openwork Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 repository license; third-party dependencies listed in package manifests retain their own licenses.",
        "summary": "Official source repository for OpenWork, the desktop workspace around an agent runtime: sessions, project context, file previews, permission confirmation, external data sources, tool connections, skills and long-running task management.",
        "sources": [
            "https://github.com/modelstudioai/openwork",
            "https://github.com/modelstudioai/openwork/blob/main/LICENSE",
        ],
        "attributes": {"host": "GitHub", "organization": "modelstudioai", "repository": "openwork"},
    },
    {
        "id": "repo_modelstudio_cmaas_github",
        "class": "RepositoryArtifact",
        "label": "dashscope/dashscope-confidential-maas Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 repository license covers SDK, CLI, proxy and audit source; confidential inference node attestation, TEE isolation, encryption and Model Studio gateway access follow Alibaba Cloud official documentation and service terms.",
        "summary": "Official Confidential Model as a Service (CMaaS) solution repository for Model Studio: attested TEE inference with secure channels, remote attestation and verified software provenance. It includes the Go client SDK, session manager, reference CLI, OpenAI-compatible and Anthropic-compatible proxies and an offline transparency-report audit tool.",
        "sources": [
            "https://github.com/dashscope/dashscope-confidential-maas",
            "https://github.com/dashscope/dashscope-confidential-maas/blob/main/LICENSE",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "dashscope",
            "repository": "dashscope-confidential-maas",
            "components": ["Go client SDK", "CLI", "OpenAI-compatible proxy", "Anthropic-compatible proxy", "audit tool"],
        },
    },
]

for inst in new_instances:
    if inst["id"] in instances:
        continue
    instances[inst["id"]] = inst

product_repo_pairs = [
    ("product_openagentpack", "repo_openagentpack_github"),
    ("product_openagentkit", "repo_openagentkit_github"),
    ("product_openwork", "repo_openwork_github"),
]

def add_rel(source_id, relation, target_id, note):
    source_label = source_id.replace("class:", "") if source_id.startswith("class:") else instances[source_id]["label"]
    target_label = instances[target_id]["label"]
    key = (source_id, relation, target_id)
    if key not in relations:
        relations[key] = {
            "source_id": source_id,
            "source_label": source_label,
            "relation": relation,
            "relation_label": relation.replace("_", " "),
            "target_id": target_id,
            "target_label": target_label,
            "channel_or_note": note,
        }

for product, repo in product_repo_pairs:
    add_rel(f"class:{instances[product]['class']}", "instance_of", product, "TBox classification edge")
    add_rel(f"class:{instances[repo]['class']}", "instance_of", repo, "TBox classification edge")
    add_rel("vendor_alibaba", "offers", product, "Alibaba Model Studio ecosystem official product entry.")
    add_rel(product, "documented_by", repo, "Product is documented by its official source repository.")
    add_rel(repo, "documented_by", product, "Repository documentation supports the official product entry.")

cmaas = instances["repo_modelstudio_cmaas_github"]
add_rel(f"class:{cmaas['class']}", "instance_of", cmaas["id"], "TBox classification edge")
add_rel("vendor_alibaba", "offers", cmaas["id"], "Alibaba Model Studio official confidential inference solution repository.")

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(data['relations'])}")
