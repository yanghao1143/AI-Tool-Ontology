#!/usr/bin/env python3
"""Phase 30 round 139: add verified skill and memory directory concepts."""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ONTOLOGY = BASE / "claude_code_ontology.json"

RELATION_LABELS = {
    "instance_of": "归类为",
    "integrates_with": "集成",
    "depends_on": "依赖",
}

instances = [
    {
        "id": "doc_skill_distribution_scopes",
        "class": "Skill",
        "label": "技能分发作用域：项目技能随版本控制提交、插件 skills/ 目录、托管设置组织级部署",
        "license_status": "official-public-documentation-entry",
        "summary": "官方 Skills 文档按受众区分三种分发范围：项目技能把 .claude/skills/ 提交进版本控制；插件在插件内创建 skills/ 目录；组织级技能通过托管设置部署。边界：该条目只记录分发位置与作用域，不声明许可证或跨组织认证。",
        "sources": ["https://code.claude.com/docs/en/skills"],
        "attributes": {
            "project_scope": ".claude/skills/ committed to version control",
            "plugin_scope": "skills/ directory inside a plugin",
            "managed_scope": "organization-wide deployment through managed settings",
        },
    },
    {
        "id": "doc_skill_visual_output_html_pattern",
        "class": "Skill",
        "label": "技能脚本生成交互式 HTML 可视化：目录树、文件计数侧边栏与文件类型条形图",
        "license_status": "official-public-documentation-entry",
        "summary": "Skills 可捆绑任意语言脚本，生成在浏览器打开的交互式 HTML 输出。官方代码库示例包含可折叠目录树、文件大小与按文件类型着色；侧边栏汇总文件数、目录数、总大小与文件类型数量，条形图按大小展示前八类文件。脚本路径经 ${CLAUDE_SKILL_DIR} 解析；此条目不记录脚本内部算法。",
        "sources": ["https://code.claude.com/docs/en/skills"],
        "attributes": {
            "output": "self-contained interactive HTML",
            "components": ["collapsible directory tree", "sidebar counts", "file-type bar chart"],
            "skill_dir_variable": "${CLAUDE_SKILL_DIR}",
        },
    },
    {
        "id": "doc_bundled_run_verify_recipe_skills",
        "class": "Skill",
        "label": "内置 /run、/verify、/run-skill-generator：运行应用、验证改动并把启动配方记录为项目技能",
        "license_status": "official-public-documentation-entry",
        "summary": "/run 启动并驱动应用观察改动；/verify 构建并运行应用确认代码改动有效，不回退到测试或类型检查；/run-skill-generator 记录可用的安装命令、环境变量与启动脚本，并落到 .claude/skills/run-<name>/。缺少现成配方时，/verify 可把可行记录写入仓库根目录或 monorepo 触及包目录下的 .claude/skills/verify/SKILL.md。",
        "sources": ["https://code.claude.com/docs/en/skills"],
        "attributes": {
            "run": "launch and drive the application",
            "verify": "build and run to confirm the change without relying on tests or type checks",
            "recipe_directory": ".claude/skills/run-<name>/",
            "verify_recipe_file": ".claude/skills/verify/SKILL.md",
        },
    },
    {
        "id": "doc_memory_default_project_directory_worktree_share",
        "class": "MemoryFile",
        "label": "默认自动记忆目录 ~/.claude/projects/<project>/memory：同一仓库 worktree 与子目录共享",
        "license_status": "local-markdown-files",
        "summary": "每个项目使用默认自动记忆目录 ~/.claude/projects/<project>/memory；<project> 路径由 Git 仓库派生，同一仓库内所有 worktree 与子目录共享一个自动记忆目录。目录包含 MEMORY.md 索引与按主题拆分的记忆文件。CLAUDE_CODE_PROJECT_DIR_NAME 与 autoMemoryDirectory 是另行建模的覆盖入口；本条目不替代其自定义路径规则。",
        "sources": ["https://code.claude.com/docs/en/memory"],
        "attributes": {
            "default_directory": "~/.claude/projects/<project>/memory/",
            "sharing_boundary": "same repository worktrees and subdirectories share one auto memory directory",
            "index_file": "MEMORY.md",
        },
    },
]

relations = [
    ("class:Skill", "instance_of", "doc_skill_distribution_scopes", "Skill 类到技能实例的归类边"),
    ("doc_skill_distribution_scopes", "integrates_with", "skill_standard_open_standard", "技能分发范围挂接到 Agent Skills 开放标准条目"),
    ("doc_skill_distribution_scopes", "integrates_with", "doc_large_codebase_package_scoped_skill_directory", "项目技能分发目录与包级技能目录边界相连"),
    ("class:Skill", "instance_of", "doc_skill_visual_output_html_pattern", "Skill 类到技能实例的归类边"),
    ("doc_skill_visual_output_html_pattern", "integrates_with", "skill_standard_open_standard", "HTML 可视化技能模式挂接到 Agent Skills 开放标准条目"),
    ("doc_skill_visual_output_html_pattern", "integrates_with", "skill_directory_supporting_files", "脚本与支撑文件经由技能目录变量引用"),
    ("class:Skill", "instance_of", "doc_bundled_run_verify_recipe_skills", "Skill 类到技能实例的归类边"),
    ("doc_bundled_run_verify_recipe_skills", "integrates_with", "skill_standard_open_standard", "内置运行/验证技能挂接到 Agent Skills 开放标准条目"),
    ("doc_bundled_run_verify_recipe_skills", "integrates_with", "doc_large_codebase_package_scoped_skill_directory", "记录下来的配方技能落到项目或包级技能目录"),
    ("class:MemoryFile", "instance_of", "doc_memory_default_project_directory_worktree_share", "MemoryFile 类到记忆目录实例的归类边"),
    ("doc_memory_default_project_directory_worktree_share", "integrates_with", "mem_memory_md_index", "默认记忆目录由 MEMORY.md 索引文件锚定"),
    ("doc_memory_default_project_directory_worktree_share", "integrates_with", "mem_custom_directory", "默认目录与 autoMemoryDirectory 自定义目录覆盖规则相连"),
]

def main() -> None:
    data = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
    existing_instances = {i["id"]: i for i in data.get("instances", [])}
    existing_labels = {i.get("label") for i in existing_instances.values()}
    existing_relations = {
        (r["source_id"], r["relation"], r["target_id"]): r
        for r in data.get("relations", [])
    }
    anchor_ids = set(existing_instances)
    anchor_ids.update(r["source_id"] for r in data.get("relations", []))
    anchor_ids.update(r["target_id"] for r in data.get("relations", []))

    added_instances = 0
    added_relations = 0
    anchor_ids.update(inst["id"] for inst in instances)

    for inst in instances:
        if inst["id"] in existing_instances:
            continue
        if inst["label"] in existing_labels:
            raise SystemExit(f"Duplicate label: {inst['label']}")
        data.setdefault("instances", []).append(inst)
        existing_instances[inst["id"]] = inst
        existing_labels.add(inst["label"])
        added_instances += 1

    for source, relation, target, note in relations:
        key = (source, relation, target)
        if key in existing_relations:
            continue
        if source not in anchor_ids:
            raise SystemExit(f"Missing relation source anchor: {source}")
        if target not in anchor_ids:
            raise SystemExit(f"Missing relation target anchor: {target}")
        source_label = existing_instances[source]["label"] if source in existing_instances else source
        target_label = existing_instances[target]["label"] if target in existing_instances else target
        record = {
            "source_id": source,
            "source_label": source_label,
            "relation": relation,
            "relation_label": RELATION_LABELS[relation],
            "target_id": target,
            "target_label": target_label,
            "channel_or_note": note,
        }
        data.setdefault("relations", []).append(record)
        existing_relations[key] = record
        added_relations += 1

    ONTOLOGY.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Added instances: {added_instances}; relations: {added_relations}")
    print(f"Disk totals: {len(data['instances'])} instances, {len(data['relations'])} relations, {len(data.get('boundaries', []))} boundaries")

if __name__ == "__main__":
    main()
