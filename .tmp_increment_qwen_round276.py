#!/usr/bin/env python3
"""Round 276: add verified Alibaba / AgentScope / Model Studio ABox entries."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
instances = {i["id"]: i for i in data["instances"]}
relations = {(r["source_id"], r["relation"], r["target_id"]): r for r in data["relations"]}

new_instances = [
    {
        "id": "model_piccolo_decision_family",
        "class": "ModelService",
        "label": "AgentScope Piccolo Open-Weight Decision Model Family (4B / 9B / 27B and VL checkpoints)",
        "license_status": "open-weight-apache-2.0-verify-per-model-card",
        "permissions": "Repository and checkpoint licenses follow the official GitHub LICENSE and Hugging Face model cards; Model Studio / DashScope hosted inference, API keys, permissions and billing are separate cloud service terms.",
        "summary": "Piccolo is the AgentScope open-weight decision model family. Given a state, question and candidate options, the model returns structured decisions and candidate probabilities for tool review, context retention, data workflows and interactive environments. Foundation and VL checkpoints cover 4B, 9B and 27B sizes; README cards identify Qwen3.5 base models and Apache-2.0 distribution on Hugging Face and ModelScope.",
        "sources": [
            "https://github.com/agentscope-ai/Piccolo",
            "https://raw.githubusercontent.com/agentscope-ai/Piccolo/main/README.md",
            "https://raw.githubusercontent.com/agentscope-ai/Piccolo/main/LICENSE",
            "https://huggingface.co/agentscope-ai/Piccolo-27B",
            "https://www.modelscope.cn/collections/AgentScope/Piccolo",
        ],
        "attributes": {
            "organization": "agentscope-ai",
            "framework": "AgentScope",
            "model_family": "Piccolo",
            "checkpoints": ["4B", "9B", "27B", "VL variants"],
            "base_model_family": "Qwen3.5",
            "deployment_boundary": "Open-weight checkpoints are separate from hosted Model Studio / DashScope inference and service terms.",
        },
    },
    {
        "id": "repo_piccolo_github",
        "class": "RepositoryArtifact",
        "label": "agentscope-ai/Piccolo Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 repository source license governs code and documentation; model checkpoint cards on Hugging Face and ModelScope remain the checkpoint license evidence.",
        "summary": "Official source repository for the Piccolo decision-model family, including model guide, decision playground references, foundation/VL checkpoint metadata and local-run workflow examples.",
        "sources": [
            "https://github.com/agentscope-ai/Piccolo",
            "https://raw.githubusercontent.com/agentscope-ai/Piccolo/main/README.md",
            "https://raw.githubusercontent.com/agentscope-ai/Piccolo/main/LICENSE",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "agentscope-ai",
            "repository": "Piccolo",
            "artifact_type": "official decision-model source repository",
        },
    },
    {
        "id": "product_agentteams",
        "class": "Product",
        "label": "AgentTeams Collaborative Multi-Agent Runtime Platform",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 repository license covers the platform source; worker harness credentials, model access, gateway traffic, file storage and any deployed service follow the official repository documentation and connected platform terms.",
        "summary": "AgentTeams is an open-source collaborative multi-agent runtime platform. Its Manager-Workers architecture keeps multiple Agents in a controlled, auditable Matrix room with human visibility and intervention; it orchestrates separate Agent containers rather than implementing the underlying Agent logic itself.",
        "sources": [
            "https://github.com/agentscope-ai/AgentTeams",
            "https://raw.githubusercontent.com/agentscope-ai/AgentTeams/main/README.md",
            "https://raw.githubusercontent.com/agentscope-ai/AgentTeams/main/LICENSE",
        ],
        "attributes": {
            "organization": "agentscope-ai",
            "architecture": "Manager-Workers",
            "collaboration_protocol": "Matrix room",
            "artifact_type": "collaborative multi-agent runtime platform",
            "boundary_note": "The repository orchestrates worker containers; it does not itself provide the underlying worker agent runtime.",
        },
    },
    {
        "id": "repo_agentteams_github",
        "class": "RepositoryArtifact",
        "label": "agentscope-ai/AgentTeams Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 repository license; third-party worker harnesses, gateways, storage and IM components retain their own documented licenses and service boundaries.",
        "summary": "Official source repository for AgentTeams, covering team delivery workflows, Manager/Worker recovery, task-room archival, approval controls, runtime diagnostics, dashboard coordination and the documented worker runtime integrations.",
        "sources": [
            "https://github.com/agentscope-ai/AgentTeams",
            "https://raw.githubusercontent.com/agentscope-ai/AgentTeams/main/README.md",
            "https://raw.githubusercontent.com/agentscope-ai/AgentTeams/main/LICENSE",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "agentscope-ai",
            "repository": "AgentTeams",
        },
    },
    {
        "id": "skill_modelstudio_skills",
        "class": "Skill",
        "label": "Model Studio Official Agent Skills Collection",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Skill source repository follows its Apache-2.0 LICENSE; skills that invoke the Bailian CLI still require a Model Studio API Key and remain subject to hosted platform permissions, model access and billing terms.",
        "summary": "The Model Studio skills repository is the official curated and verified Agent Skills collection for Alibaba Cloud Model Studio (DashScope). The core bailian-cli skill remains in the modelstudioai/cli repository; this repository supplies optional first-party extensions and curated third-party skills covering creation, development, design, documentation and testing workflows for compatible AI agents.",
        "sources": [
            "https://github.com/modelstudioai/skills",
            "https://raw.githubusercontent.com/modelstudioai/skills/main/README.md",
            "https://raw.githubusercontent.com/modelstudioai/skills/main/LICENSE",
            "https://help.aliyun.com/zh/model-studio/",
            "https://help.aliyun.com/en/model-studio/",
        ],
        "attributes": {
            "platform": "Model Studio / DashScope",
            "framework": "Bailian CLI",
            "artifact_type": "official skill pack collection",
            "target_assistants": ["Claude Code", "Cursor", "compatible AI coding assistants"],
            "boundary_note": "Open skill-pack source license does not transfer hosted Model Studio API, model permission or billing terms.",
        },
    },
    {
        "id": "repo_modelstudio_skills_github",
        "class": "RepositoryArtifact",
        "label": "modelstudioai/skills Official GitHub Repository",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "Apache-2.0 repository LICENSE governs the skill-pack source; third-party curated skills retain their own upstream licensing and provenance.",
        "summary": "Official source repository for the Model Studio verified Agent Skills collection, including optional CLI-linked extension skills and curated third-party workflow packs grouped by development, design, documentation, video production and testing use cases.",
        "sources": [
            "https://github.com/modelstudioai/skills",
            "https://raw.githubusercontent.com/modelstudioai/skills/main/README.md",
            "https://raw.githubusercontent.com/modelstudioai/skills/main/LICENSE",
        ],
        "attributes": {
            "host": "GitHub",
            "organization": "modelstudioai",
            "repository": "skills",
        },
    },
    {
        "id": "integration_dashscope_claude_code_config",
        "class": "IntegrationArtifact",
        "label": "DashScope Claude Code Router Configuration Package (`@dashscope-js/claude-code-config`)",
        "license_status": "apache-2.0-open-source-repository-verify-license",
        "permissions": "The Node package source follows its Apache-2.0 LICENSE; the separate Claude Code CLI, claude-code-router host package, DashScope API Key, model permissions and cloud billing terms are governed by their own official documentation.",
        "summary": "`@dashscope-js/claude-code-config` is the official DashScope configuration package for claude-code-router. It supplies default DashScope routing configuration and the `ccr-dashscope` executable; the README requires Node.js >= 14 and a DashScope API Key. This bridge configuration artifact is distinct from the DashScope model client SDKs.",
        "sources": [
            "https://github.com/dashscope/claude-code-config",
            "https://raw.githubusercontent.com/dashscope/claude-code-config/main/README.md",
            "https://raw.githubusercontent.com/dashscope/claude-code-config/main/package.json",
            "https://raw.githubusercontent.com/dashscope/claude-code-config/main/LICENSE",
        ],
        "attributes": {
            "organization": "dashscope",
            "repository": "claude-code-config",
            "package": "@dashscope-js/claude-code-config",
            "executable": "ccr-dashscope",
            "runtime": "Node.js >= 14",
            "artifact_type": "router configuration integration package",
        },
    },
]

for inst in new_instances:
    if inst["id"] not in instances:
        instances[inst["id"]] = inst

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

pairs = [
    ("model_piccolo_decision_family", "repo_piccolo_github"),
    ("product_agentteams", "repo_agentteams_github"),
    ("skill_modelstudio_skills", "repo_modelstudio_skills_github"),
]
for product, repo in pairs:
    add_rel(f"class:{instances[product]['class']}", "instance_of", product, "TBox classification edge")
    add_rel(f"class:{instances[repo]['class']}", "instance_of", repo, "TBox classification edge")
    add_rel("vendor_alibaba", "offers", product, "Alibaba Model Studio / AgentScope ecosystem official product entry.")
    add_rel("vendor_alibaba", "offers", repo, "Alibaba Model Studio / AgentScope official source repository.")
    add_rel(product, "documented_by", repo, "Product or skill entry is documented by its official source repository.")
    add_rel(repo, "documented_by", product, "Repository documentation supports the official product or skill entry.")

config = instances["integration_dashscope_claude_code_config"]
add_rel(f"class:{config['class']}", "instance_of", config["id"], "TBox classification edge")
add_rel("vendor_alibaba", "offers", config["id"], "DashScope official router configuration integration package.")
add_rel("product_model_studio", "integrates_with", config["id"], "Model Studio platform connects through the documented DashScope router configuration package.")
add_rel("repo_piccolo_github", "integrates_with", "agent_sdk_agentscope", "Piccolo repository supports AgentScope-based agent workflows.")
add_rel("repo_modelstudio_skills_github", "integrates_with", "product_model_studio", "Skill pack repository integrates with the Model Studio platform and Bailian CLI.")

data["instances"] = list(instances.values())
data["relations"] = list(relations.values())
ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={len(new_instances)} relations={len(data['relations'])}")
