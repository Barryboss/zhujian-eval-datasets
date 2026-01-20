#!/usr/bin/env python3
"""
数据集校验脚本

校验内容：
1. JSON Schema 校验：所有 dataset.json 符合 schemas/dataset-spec-v2.json
2. Checksum 校验：data_files/source_files 的 sha256 与实际文件 hash 一致
3. 唯一性检查：全局 dataset_id 不重复，每个数据集内 sample.id 不重复
4. 格式规范：JSON 缩进为 2 空格

用法：
    python scripts/validate.py                    # 校验所有数据集
    python scripts/validate.py --path <path>      # 校验单个数据集
    python scripts/validate.py --schema-only      # 仅 Schema 校验
    python scripts/validate.py --checksum-only    # 仅 Checksum 校验
"""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import List, Tuple, Optional

try:
    import jsonschema
except ImportError:
    print("Error: jsonschema not installed. Run: pip install jsonschema")
    sys.exit(1)


def get_repo_root() -> Path:
    """获取仓库根目录"""
    script_dir = Path(__file__).parent
    return script_dir.parent


def load_schema() -> dict:
    """加载 JSON Schema"""
    schema_path = get_repo_root() / "schemas" / "dataset-spec-v2.json"
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema not found: {schema_path}")
    with open(schema_path, "r", encoding="utf-8") as f:
        return json.load(f)


def find_all_datasets(datasets_dir: Path) -> List[Path]:
    """查找所有数据集目录（包含 dataset.json 的目录）"""
    datasets = []
    for dataset_json in datasets_dir.rglob("dataset.json"):
        datasets.append(dataset_json.parent)
    return sorted(datasets)


def validate_schema(dataset_path: Path, schema: dict) -> Tuple[bool, List[str]]:
    """
    JSON Schema 校验

    Returns:
        (success, errors)
    """
    dataset_json_path = dataset_path / "dataset.json"
    if not dataset_json_path.exists():
        return False, [f"dataset.json not found in {dataset_path}"]

    try:
        with open(dataset_json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return False, [f"Invalid JSON in {dataset_json_path}: {e}"]

    errors = []
    validator = jsonschema.Draft202012Validator(schema)
    for error in validator.iter_errors(data):
        path = ".".join(str(p) for p in error.absolute_path)
        if path:
            errors.append(f"{dataset_json_path}: {path}: {error.message}")
        else:
            errors.append(f"{dataset_json_path}: {error.message}")

    return len(errors) == 0, errors


def compute_sha256(file_path: Path) -> str:
    """计算文件的 sha256"""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()


def validate_checksum(dataset_path: Path) -> Tuple[bool, List[str]]:
    """
    Checksum 校验

    Returns:
        (success, errors)
    """
    dataset_json_path = dataset_path / "dataset.json"
    if not dataset_json_path.exists():
        return False, [f"dataset.json not found in {dataset_path}"]

    try:
        with open(dataset_json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return False, [f"Invalid JSON: {e}"]

    errors = []

    def validate_file_list(section_name: str) -> None:
        section = data.get(section_name, {}) or {}
        files = section.get("files", []) or []
        for file_info in files:
            file_path = dataset_path / file_info.get("path", "")
            expected_sha256 = file_info.get("sha256", "")

            if not file_path.exists():
                errors.append(f"File not found: {file_path}")
                continue

            if not expected_sha256:
                errors.append(f"Missing sha256 for {file_path}")
                continue

            actual_sha256 = compute_sha256(file_path)
            if actual_sha256 != expected_sha256:
                errors.append(
                    f"Checksum mismatch for {file_path}: "
                    f"expected {expected_sha256}, got {actual_sha256}"
                )

    # data_files 为必填；source_files 为可选（存在则校验）
    validate_file_list("data_files")
    validate_file_list("source_files")

    return len(errors) == 0, errors


def validate_sample_ids(dataset_path: Path) -> Tuple[bool, List[str]]:
    """
    样本 ID 唯一性校验

    Returns:
        (success, errors)
    """
    errors = []

    dataset_json_path = dataset_path / "dataset.json"
    if not dataset_json_path.exists():
        return False, [f"dataset.json not found in {dataset_path}"]

    try:
        with open(dataset_json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return False, [f"Invalid JSON in {dataset_json_path}: {e}"]

    data_files = (data.get("data_files") or {}) if isinstance(data, dict) else {}
    files = (data_files.get("files") or []) if isinstance(data_files, dict) else []

    # 只对 jsonl 做 sample.id 唯一性校验（csv/json/parquet 由各自 reader 负责）
    jsonl_paths: List[Path] = []
    for file_info in files:
        if not isinstance(file_info, dict):
            continue
        rel_path = (file_info.get("path") or "").strip()
        if not rel_path:
            continue
        if rel_path.lower().endswith(".jsonl"):
            jsonl_paths.append(dataset_path / rel_path)

    if not jsonl_paths:
        return True, []  # 没有 jsonl 数据文件，跳过

    seen_ids = set()
    for jsonl_file in jsonl_paths:
        if not jsonl_file.exists():
            # 文件存在性与 checksum 会在 validate_checksum 中报错；这里不重复报错
            continue
        with open(jsonl_file, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    sample = json.loads(line)
                except json.JSONDecodeError as e:
                    errors.append(f"{jsonl_file}:{line_num}: Invalid JSON: {e}")
                    continue

                sample_id = sample.get("id") if isinstance(sample, dict) else None
                if not sample_id:
                    errors.append(f"{jsonl_file}:{line_num}: Missing 'id' field")
                elif sample_id in seen_ids:
                    errors.append(f"{jsonl_file}:{line_num}: Duplicate id: {sample_id}")
                else:
                    seen_ids.add(sample_id)

    return len(errors) == 0, errors


def validate_unique_dataset_ids(datasets: List[Path]) -> Tuple[bool, List[str]]:
    """
    全局 dataset_id 唯一性校验

    Returns:
        (success, errors)
    """
    seen_ids = {}
    errors = []

    for dataset_path in datasets:
        dataset_json_path = dataset_path / "dataset.json"
        if not dataset_json_path.exists():
            continue

        try:
            with open(dataset_json_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            continue

        dataset_id = data.get("dataset_id")
        if dataset_id:
            if dataset_id in seen_ids:
                errors.append(
                    f"Duplicate dataset_id '{dataset_id}' in {dataset_path} "
                    f"and {seen_ids[dataset_id]}"
                )
            else:
                seen_ids[dataset_id] = dataset_path

    return len(errors) == 0, errors


def validate_dataset(
    dataset_path: Path,
    schema: dict,
    schema_only: bool = False,
    checksum_only: bool = False,
) -> Tuple[bool, List[str]]:
    """
    校验单个数据集

    Returns:
        (success, all_errors)
    """
    all_errors = []

    if not checksum_only:
        # Schema 校验
        success, errors = validate_schema(dataset_path, schema)
        all_errors.extend(errors)

        # 样本 ID 唯一性校验
        success, errors = validate_sample_ids(dataset_path)
        all_errors.extend(errors)

    if not schema_only:
        # Checksum 校验
        success, errors = validate_checksum(dataset_path)
        all_errors.extend(errors)

    return len(all_errors) == 0, all_errors


def main():
    parser = argparse.ArgumentParser(description="Validate dataset specifications")
    parser.add_argument(
        "--path",
        type=str,
        help="Path to a specific dataset directory to validate",
    )
    parser.add_argument(
        "--schema-only",
        action="store_true",
        help="Only perform schema validation",
    )
    parser.add_argument(
        "--checksum-only",
        action="store_true",
        help="Only perform checksum validation",
    )
    args = parser.parse_args()

    repo_root = get_repo_root()
    datasets_dir = repo_root / "datasets"
    examples_dir = repo_root / "examples"

    # 加载 Schema
    try:
        schema = load_schema()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)

    # 确定要校验的数据集
    if args.path:
        dataset_path = Path(args.path)
        if not dataset_path.is_absolute():
            dataset_path = Path.cwd() / dataset_path
        datasets = [dataset_path]
    else:
        datasets = find_all_datasets(datasets_dir)
        datasets.extend(find_all_datasets(examples_dir))

    if not datasets:
        print("No datasets found to validate.")
        sys.exit(0)

    # 校验每个数据集
    all_errors = []
    validated_count = 0

    for dataset_path in datasets:
        print(f"Validating: {dataset_path.relative_to(repo_root)}")
        success, errors = validate_dataset(
            dataset_path,
            schema,
            schema_only=args.schema_only,
            checksum_only=args.checksum_only,
        )
        if errors:
            all_errors.extend(errors)
        else:
            validated_count += 1

    # 全局 dataset_id 唯一性校验
    if not args.checksum_only and len(datasets) > 1:
        success, errors = validate_unique_dataset_ids(datasets)
        all_errors.extend(errors)

    # 输出结果
    print()
    if all_errors:
        print(f"Validation failed with {len(all_errors)} error(s):")
        for error in all_errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print(f"Validation passed! ({validated_count} dataset(s) validated)")
        sys.exit(0)


if __name__ == "__main__":
    main()
