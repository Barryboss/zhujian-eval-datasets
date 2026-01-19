#!/usr/bin/env python3
"""
JSON 格式规范检查

检查内容：
1. JSON 文件使用 2 空格缩进
2. 文件以换行符结尾
3. 无尾随空格

用法：
    python scripts/lint-json.py                 # 检查所有 JSON 文件
    python scripts/lint-json.py --fix           # 自动修复格式问题
    python scripts/lint-json.py --path <path>   # 检查指定路径
"""

import argparse
import json
import sys
from pathlib import Path
from typing import List, Tuple


def get_repo_root() -> Path:
    """获取仓库根目录"""
    script_dir = Path(__file__).parent
    return script_dir.parent


def find_json_files(root_dir: Path, exclude_dirs: List[str] = None) -> List[Path]:
    """查找所有 JSON 文件"""
    exclude_dirs = exclude_dirs or [".git", "node_modules", "__pycache__"]
    json_files = []

    for json_file in root_dir.rglob("*.json"):
        # 排除特定目录
        if any(exclude in json_file.parts for exclude in exclude_dirs):
            continue
        json_files.append(json_file)

    return sorted(json_files)


def check_json_format(file_path: Path) -> Tuple[bool, List[str], str]:
    """
    检查 JSON 文件格式

    Returns:
        (is_valid, errors, formatted_content)
    """
    errors = []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        return False, [f"Failed to read file: {e}"], ""

    # 尝试解析 JSON
    try:
        data = json.loads(content)
    except json.JSONDecodeError as e:
        return False, [f"Invalid JSON: {e}"], ""

    # 生成格式化后的内容（2 空格缩进，ensure_ascii=False）
    formatted = json.dumps(data, ensure_ascii=False, indent=2)

    # 确保以换行符结尾
    if not formatted.endswith("\n"):
        formatted += "\n"

    # 检查当前内容是否已经格式化
    current_normalized = content.rstrip() + "\n"
    if current_normalized != formatted:
        errors.append("Formatting does not match expected (2-space indent)")

    return len(errors) == 0, errors, formatted


def main():
    parser = argparse.ArgumentParser(description="Check JSON file formatting")
    parser.add_argument(
        "--path",
        type=str,
        help="Path to a specific file or directory to check",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Automatically fix formatting issues",
    )
    args = parser.parse_args()

    repo_root = get_repo_root()

    # 确定要检查的文件
    if args.path:
        check_path = Path(args.path)
        if not check_path.is_absolute():
            check_path = Path.cwd() / check_path

        if check_path.is_file():
            json_files = [check_path]
        else:
            json_files = find_json_files(check_path)
    else:
        # 检查 datasets/, examples/, schemas/ 目录
        json_files = []
        for dir_name in ["datasets", "examples", "schemas"]:
            dir_path = repo_root / dir_name
            if dir_path.exists():
                json_files.extend(find_json_files(dir_path))

    if not json_files:
        print("No JSON files found to check.")
        sys.exit(0)

    # 检查每个文件
    all_errors = []
    fixed_count = 0

    for json_file in json_files:
        is_valid, errors, formatted = check_json_format(json_file)

        if errors:
            rel_path = json_file.relative_to(repo_root) if json_file.is_relative_to(repo_root) else json_file

            if args.fix and formatted:
                with open(json_file, "w", encoding="utf-8") as f:
                    f.write(formatted)
                print(f"Fixed: {rel_path}")
                fixed_count += 1
            else:
                for error in errors:
                    all_errors.append(f"{rel_path}: {error}")

    # 输出结果
    print()
    if args.fix:
        print(f"Fixed {fixed_count} file(s)")
        sys.exit(0)
    elif all_errors:
        print(f"Formatting check failed with {len(all_errors)} error(s):")
        for error in all_errors:
            print(f"  - {error}")
        print("\nRun with --fix to automatically fix formatting issues.")
        sys.exit(1)
    else:
        print(f"All {len(json_files)} JSON file(s) are properly formatted.")
        sys.exit(0)


if __name__ == "__main__":
    main()
