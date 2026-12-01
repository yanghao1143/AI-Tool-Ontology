#!/usr/bin/env python3
"""Verify Qwen3Guard Apache-2.0 source evidence and refine boundary notes."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"
ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))

for inst in ont["instances"]:
    if inst["id"] == "model_qwen3guard":
        inst["license_status"] = "open-weight-apache-2.0"
        inst["permissions"] = (
            "Qwen3Guard 各开放权重模型按官方技术报告与模型卡记录为 Apache-2.0；权重分发以 Hugging Face 与 ModelScope 为准。"
            "阿里云 AI Guardrails 托管服务由该模型技术提供，其商业服务条款、计费与使用政策与开放权重模型分开记录。"
        )
        inst["summary"] = (
            "Qwen3Guard 是 Qwen 家族的多语言安全护栏模型系列，基于 Qwen3 微调；包含 Gen（离线安全分类、标注与奖励场景）"
            "与 Stream（响应生成过程中的实时流式 token 级检测）两个变体，覆盖 0.6B、4B、8B 规模，用于提示与响应的安全分类。"
            "本体仅记录官方公开系列定位、变体与分发边界，不收录未公开训练数据细节、内部判定规则或密钥常量。"
        )
        inst["sources"] = [
            "https://github.com/QwenLM/Qwen3Guard",
            "https://qwenlm.github.io/blog/qwen3guard/",
            "https://huggingface.co/Qwen",
            "https://modelscope.cn/organization/qwen",
        ]
        inst["attributes"]["distribution"] = ["open-weight on Hugging Face", "open-weight on ModelScope"]
    if inst["id"] == "repo_qwen3guard_github":
        inst["license_status"] = "open-source-repository-apache-2.0-verify-weight-model-card"
        inst["sources"] = [
            "https://github.com/QwenLM/Qwen3Guard",
            "https://qwenlm.github.io/blog/qwen3guard/",
        ]

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print("refined Qwen3Guard evidence and boundary notes")
