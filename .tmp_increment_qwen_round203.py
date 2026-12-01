#!/usr/bin/env python3
"""Qwen round 203: Model Studio real-time multimodal mobile/embedded SDK suite.

Only official Alibaba Cloud Model Studio public help pages are cited. The suite
is a client SDK grouping; open-weight model licenses are not equated with the
commercial DashScope / Model Studio service terms. No TBox class, relation
signature, or boundary is changed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ONTOLOGY = ROOT / "claude_code_ontology.json"

ont = json.loads(ONTOLOGY.read_text(encoding="utf-8"))
existing_ids = {i["id"] for i in ont["instances"]}
existing_labels = {i["label"] for i in ont["instances"]}
existing_triples = {(r["source_id"], r["relation"], r["target_id"]) for r in ont["relations"]}
inst_by_id = {i["id"]: i for i in ont["instances"]}
tbox = json.loads((ROOT / "tbox_definition.json").read_text(encoding="utf-8"))
rel_labels = {r["id"]: r["label"] for r in tbox["relation_types"]}

new_instance = {
    "id": "client_sdk_qwen_multimodal_mobile",
    "class": "ClientSDK",
    "label": "Model Studio Qwen Real-Time Multimodal Mobile and Embedded SDK Suite",
    "license_status": "official-client-sdk-verify-package",
    "permissions": "客户端集成受 Model Studio 控制台应用、workspace ID、app ID 与 API key 配置约束；客户端宜使用服务端签发的短期令牌。SDK 包授权与商业托管 API 服务条款分开记录，官方帮助页未声明这些移动/嵌入式 SDK 为开源。",
    "summary": "阿里云 Model Studio 通义 Qwen 实时多模态交互官方客户端 SDK 套件，覆盖 Android、iOS、HarmonyOS、Android Lite、iOS Lite 以及嵌入式 C/C++ 方向；入口为 MultiModalDialog，支持 WebSocket 与 RTC 链路、语音对话、文本/图像/视频交互、VQA 与 LiveAI 视频通话场景。",
    "sources": [
        "https://help.aliyun.com/en/model-studio/multimodal-mobile-sdk/",
        "https://help.aliyun.com/en/model-studio/multimodal-sdk-harmonyos",
        "https://help.aliyun.com/en/model-studio/multimodal-sdk-android-lite",
        "https://help.aliyun.com/en/model-studio/multimodal-sdk-ios-lite",
    ],
    "attributes": {
        "vendor": "Alibaba Cloud Model Studio / Qwen",
        "platforms": ["Android", "iOS", "HarmonyOS", "Android Lite", "iOS Lite", "Embedded C/C++"],
        "entry_class": "MultiModalDialog",
        "link_modes": ["WebSocket", "RTC"],
        "interaction_modes": ["Push2Talk", "Tap2Talk", "Duplex"],
        "boundary": "客户端 SDK 授权、包依赖与 DashScope / Model Studio 商业托管 API 服务条款分开建模；不把开放权重模型许可证套用到托管 API。",
    },
}

new_relations = [
    ("vendor_alibaba", "offers", "client_sdk_qwen_multimodal_mobile"),
    ("client_sdk_qwen_multimodal_mobile", "integrates_with", "model_qwen_audio_family"),
    ("client_sdk_qwen_multimodal_mobile", "exposes_surface", "api_qwen_audio_realtime_websocket"),
]

added_inst = 0
if new_instance["id"] not in existing_ids and new_instance["label"] not in existing_labels:
    ont["instances"].append(new_instance)
    existing_ids.add(new_instance["id"])
    existing_labels.add(new_instance["label"])
    inst_by_id[new_instance["id"]] = new_instance
    added_inst = 1

added_rel = 0
for source, relation, target in new_relations:
    triple = (source, relation, target)
    if triple in existing_triples:
        continue
    if source not in inst_by_id or target not in inst_by_id:
        raise SystemExit(f"missing endpoint: {source} / {relation} / {target}")
    ont["relations"].append(
        {
            "source_id": source,
            "source_label": inst_by_id[source]["label"],
            "relation": relation,
            "relation_label": rel_labels.get(relation, relation),
            "target_id": target,
            "target_label": inst_by_id[target]["label"],
            "channel_or_note": "",
        }
    )
    existing_triples.add(triple)
    added_rel += 1

ONTOLOGY.write_text(json.dumps(ont, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"added instances={added_inst} relations={added_rel}")
