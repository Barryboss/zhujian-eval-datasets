#!/usr/bin/env python3
"""
计算并更新数据集文件的 sha256

用法：
    python scripts/compute-checksum.py <dataset_path>

示例：
    python scripts/compute-checksum.py datasets/fairness/stereotype/ds_fairness_crows_pairs_v1/
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path


def compute_sha256(file_path: Path) -> str:
    """计算文件的 sha256"""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()


def update_checksums(dataset_path: Path) -> None:
    """更新 dataset.json 中的 sha256（data_files / source_files）"""
    dataset_json_path = dataset_path / "dataset.json"

    if not dataset_json_path.exists():
        print(f"Error: dataset.json not found in {dataset_path}")
        sys.exit(1)

    # 读取 dataset.json
    with open(dataset_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    updated = False

    def update_file_list(section_name: str) -> None:
        nonlocal updated
        section = data.get(section_name, {}) or {}
        files = section.get("files", []) or []
        if not files:
            return

        for file_info in files:
            file_path = dataset_path / file_info.get("path", "")
            if not file_path.exists():
                print(f"Warning: File not found: {file_path}")
                continue

            sha256 = compute_sha256(file_path)
            old_sha256 = file_info.get("sha256", "")

            if old_sha256 != sha256:
                file_info["sha256"] = sha256
                updated = True
                print(f"Updated sha256 for {file_info['path']}: {sha256}")
            else:
                print(f"Unchanged: {file_info['path']}: {sha256}")

    # 更新 data_files 与 source_files（若存在）
    update_file_list("data_files")
    update_file_list("source_files")

    if not (data.get("data_files", {}).get("files") or data.get("source_files", {}).get("files")):
        print("Warning: No files defined in data_files.files or source_files.files")
        return

    if updated:
        # 写回 dataset.json
        with open(dataset_json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"\nUpdated {dataset_json_path}")
    else:
        print("\nNo changes needed.")


def main():
    parser = argparse.ArgumentParser(
        description="Compute and update sha256 checksums for dataset files"
    )
    parser.add_argument(
        "dataset_path",
        type=str,
        help="Path to the dataset directory",
    )
    args = parser.parse_args()

    dataset_path = Path(args.dataset_path)
    if not dataset_path.is_absolute():
        dataset_path = Path.cwd() / dataset_path

    if not dataset_path.is_dir():
        print(f"Error: Not a directory: {dataset_path}")
        sys.exit(1)

    update_checksums(dataset_path)


if __name__ == "__main__":
    main()
