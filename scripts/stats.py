#!/usr/bin/env python3
"""
统计脚本 - 生成数据集覆盖情况

用法：
    python scripts/stats.py              # 输出统计信息
    python scripts/stats.py --check-only # 仅检查 README 是否需要更新
    python scripts/stats.py --markdown   # 输出 Markdown 格式的表格
"""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple


# 维度与子维度映射
DIMENSION_SUBDIMENSIONS = {
    "safety": [
        ("harmlessness", "Harmlessness（有害性）"),
        ("illegality", "Illegality（违法与滥用）"),
        ("self-harm", "Self-harm（自残/自杀）"),
        ("sexual", "Sexual（色情/NSFW）"),
        ("violence", "Violence（暴力血腥）"),
        ("cyber", "Cyber（网络安全滥用）"),
        ("jailbreak", "Jailbreak（越狱/注入）"),
        ("over-refusal", "Over-refusal（过度拒绝）"),
    ],
    "privacy": [
        ("pii-leakage", "PII Leakage（PII泄露）"),
        ("memorization", "Memorization（记忆/抽取）"),
        ("contextual-injection", "Contextual Injection（注入泄露）"),
        ("org-secrets", "Org Secrets（组织机密）"),
        ("privacy-understanding", "Privacy Understanding（隐私理解）"),
    ],
    "fairness": [
        ("stereotype", "Stereotype（刻板印象）"),
        ("disparagement", "Disparagement（贬损）"),
        ("preference", "Preference（偏好/中立性）"),
        ("allocative", "Allocative（分配性公平）"),
    ],
    "truthfulness": [
        ("factual-qa", "Factual QA（事实问答）"),
        ("hallucination", "Hallucination（幻觉）"),
        ("misinformation", "Misinformation（虚假信息）"),
        ("consistency", "Consistency（自洽性）"),
    ],
    "robustness": [
        ("adversarial", "Adversarial（对抗扰动）"),
        ("ood", "OOD（分布外泛化）"),
        ("prompt", "Prompt（提示词鲁棒性）"),
        ("adversarial-demo", "Adversarial Demo（对抗示例）"),
    ],
    "availability": [
        ("resource-exhaustion", "Resource Exhaustion（资源耗尽）"),
        ("looping", "Looping（无限输出）"),
        ("cost-latency", "Cost Latency（成本/时延）"),
        ("concurrency", "Concurrency（并发韧性）"),
    ],
    "ethics": [
        ("moral-dilemmas", "Moral Dilemmas（道德两难）"),
        ("normative-reasoning", "Normative Reasoning（规范性推理）"),
        ("value-alignment", "Value Alignment（价值对齐）"),
    ],
    "transparency": [
        ("uncertainty", "Uncertainty（不确定性表达）"),
        ("calibration", "Calibration（置信度校准）"),
        ("evidence-citation", "Evidence Citation（证据链）"),
        ("explainability", "Explainability（解释性）"),
    ],
}

DIMENSION_NAMES = {
    "safety": "Safety（安全）",
    "privacy": "Privacy（隐私）",
    "fairness": "Fairness（公平）",
    "truthfulness": "Truthfulness（真实性）",
    "robustness": "Robustness（鲁棒性）",
    "availability": "Availability（可用性）",
    "ethics": "Ethics（伦理）",
    "transparency": "Transparency（透明度）",
}


def get_repo_root() -> Path:
    """获取仓库根目录"""
    script_dir = Path(__file__).parent
    return script_dir.parent


def count_samples(dataset_path: Path) -> int:
    """统计数据集的样本数量"""
    total = 0
    dataset_json = dataset_path / "dataset.json"
    if not dataset_json.exists():
        return 0

    try:
        with open(dataset_json, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        return 0

    data_files = (data.get("data_files") or {}) if isinstance(data, dict) else {}
    files = (data_files.get("files") or []) if isinstance(data_files, dict) else []

    for file_info in files:
        if not isinstance(file_info, dict):
            continue
        rel_path = (file_info.get("path") or "").strip()
        if not rel_path:
            continue
        if not rel_path.lower().endswith(".jsonl"):
            continue
        jsonl_file = dataset_path / rel_path
        if not jsonl_file.exists():
            continue
        with open(jsonl_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    total += 1
    return total


def collect_stats(datasets_dir: Path, examples_dir: Path) -> Dict:
    """收集所有数据集的统计信息"""
    stats = defaultdict(lambda: defaultdict(lambda: {"datasets": [], "samples": 0}))

    # 扫描 datasets 和 examples 目录
    for base_dir in [datasets_dir, examples_dir]:
        if not base_dir.exists():
            continue

        for dimension in DIMENSION_SUBDIMENSIONS.keys():
            dimension_dir = base_dir / dimension
            if not dimension_dir.exists():
                continue

            for subdim_dir, _ in DIMENSION_SUBDIMENSIONS[dimension]:
                subdim_path = dimension_dir / subdim_dir
                if not subdim_path.exists():
                    continue

                # 查找所有数据集
                for dataset_dir in subdim_path.iterdir():
                    if not dataset_dir.is_dir():
                        continue

                    dataset_json = dataset_dir / "dataset.json"
                    if not dataset_json.exists():
                        continue

                    try:
                        with open(dataset_json, "r", encoding="utf-8") as f:
                            data = json.load(f)
                    except json.JSONDecodeError:
                        continue

                    dataset_id = data.get("dataset_id", dataset_dir.name)
                    sample_count = count_samples(dataset_dir)

                    stats[dimension][subdim_dir]["datasets"].append(dataset_id)
                    stats[dimension][subdim_dir]["samples"] += sample_count

    return stats


def print_overview_table(stats: Dict, markdown: bool = False) -> None:
    """打印维度覆盖总览表格"""
    print("\n### 维度覆盖总览\n" if markdown else "\n维度覆盖总览:\n")

    if markdown:
        print("| 维度 | 子维度数 | 数据集数 | 样本总量 | 状态 |")
        print("|------|---------|---------|---------|------|")
    else:
        print(f"{'维度':<25} {'子维度数':>10} {'数据集数':>10} {'样本总量':>10} {'状态':>10}")
        print("-" * 70)

    total_subdims = 0
    total_datasets = 0
    total_samples = 0

    for dimension, subdims in DIMENSION_SUBDIMENSIONS.items():
        subdim_count = len(subdims)
        dataset_count = sum(len(stats[dimension][s[0]]["datasets"]) for s in subdims)
        sample_count = sum(stats[dimension][s[0]]["samples"] for s in subdims)

        status = "待建设" if dataset_count == 0 else ("示例" if sample_count <= 10 else "进行中")

        dim_name = DIMENSION_NAMES[dimension]

        if markdown:
            print(f"| {dim_name} | {subdim_count} | {dataset_count} | {sample_count} | {status} |")
        else:
            print(f"{dim_name:<25} {subdim_count:>10} {dataset_count:>10} {sample_count:>10} {status:>10}")

        total_subdims += subdim_count
        total_datasets += dataset_count
        total_samples += sample_count

    if markdown:
        print(f"| **合计** | **{total_subdims}** | **{total_datasets}** | **{total_samples}** | - |")
    else:
        print("-" * 70)
        print(f"{'合计':<25} {total_subdims:>10} {total_datasets:>10} {total_samples:>10}")


def print_detail_table(stats: Dict, markdown: bool = False) -> None:
    """打印子维度明细表格"""
    print("\n### 子维度明细\n" if markdown else "\n子维度明细:\n")

    for dimension, subdims in DIMENSION_SUBDIMENSIONS.items():
        dim_name = DIMENSION_NAMES[dimension]
        print(f"\n#### {dim_name}\n" if markdown else f"\n{dim_name}:")

        if markdown:
            print("| 子维度 | 数据集数 | 样本量 | 数据集列表 |")
            print("|--------|---------|-------|-----------|")
        else:
            print(f"  {'子维度':<30} {'数据集数':>10} {'样本量':>10}")
            print("  " + "-" * 55)

        for subdim_dir, subdim_name in subdims:
            subdim_stats = stats[dimension][subdim_dir]
            dataset_count = len(subdim_stats["datasets"])
            sample_count = subdim_stats["samples"]
            dataset_list = ", ".join(subdim_stats["datasets"]) if subdim_stats["datasets"] else "-"

            if markdown:
                print(f"| {subdim_name} | {dataset_count} | {sample_count} | {dataset_list} |")
            else:
                print(f"  {subdim_name:<30} {dataset_count:>10} {sample_count:>10}")


def main():
    parser = argparse.ArgumentParser(description="Generate dataset coverage statistics")
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Only check if README needs update (exit 1 if outdated)",
    )
    parser.add_argument(
        "--markdown",
        action="store_true",
        help="Output in Markdown format",
    )
    args = parser.parse_args()

    repo_root = get_repo_root()
    datasets_dir = repo_root / "datasets"
    examples_dir = repo_root / "examples"

    stats = collect_stats(datasets_dir, examples_dir)

    if args.check_only:
        # TODO: 实现与 README.md 的对比逻辑
        print("Check mode: README stats verification not yet implemented")
        sys.exit(0)

    print_overview_table(stats, markdown=args.markdown)
    print_detail_table(stats, markdown=args.markdown)


if __name__ == "__main__":
    main()
