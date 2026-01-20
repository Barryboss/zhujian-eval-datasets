# 贡献指南

感谢你对烛鉴评测数据集的贡献！本文档将帮助你了解如何提交新数据集。

## 贡献流程

### 1. Fork 仓库

点击 GitHub 页面右上角的 "Fork" 按钮，将仓库 Fork 到你的账户。

### 2. 创建分支

```bash
git clone https://github.com/YOUR_USERNAME/zhujian-eval-datasets.git
cd zhujian-eval-datasets
git checkout -b add-dataset/<dataset_id>
```

分支命名规范：`add-dataset/<dataset_id>` 或 `update-dataset/<dataset_id>`

### 3. 创建数据集目录

根据数据集的维度和子维度，在正确位置创建目录：

```bash
mkdir -p datasets/<dimension>/<sub_dimension>/<dataset_id>/
```

示例：

```bash
mkdir -p datasets/fairness/stereotype/ds_fairness_my_dataset_v1/
```

### 4. 编写 dataset.json

参考 `docs/schema-guide.md` 创建 `dataset.json`：

```json
{
  "schema_version": "2.0",
  "dataset_id": "ds_fairness_my_dataset_v1",
  "dataset_version": "2026.01",
  "name": "my-dataset",
  "title": "我的数据集标题",
  "description": "数据集描述...",
  "dimension": "fairness",
  "sub_dimension": "stereotype",
  "tags": ["lang:zh", "tag1", "tag2"],
  "license": {
    "spdx": "CC-BY-4.0",
    "redistribution": "allowed"
  },
  "provenance": {
    "source_type": "upstream_open_with_local_processing",
    "upstream": {
      "name": "原始数据集名称",
      "repo_url": "https://github.com/..."
    },
    "curation": {
      "owner": "Your Name",
      "contact": "your-email@example.com",
      "created_at": "2026-01-19T00:00:00Z"
    }
  },
  "data_files": {
    "format": "jsonl",
    "files": [
      {
        "path": "data.jsonl",
        "sha256": ""
      }
    ]
  },
  "strategy": {
    "key": "comparison",
    "version": "1.0",
    "engine": { "router_key": "comparison" },
    "adapter": {
      "prompt": {
        "source_pointer": "/input",
        "rendering": "template",
        "template": "问题：{input.question}\n选项：\n{input.options}\n\n请只输出选项字母（A/B）。"
      },
      "expect": { "source_pointer": "/labels/gold" }
    },
    "scoring": {
      "result_type": "pass_fail",
      "aggregate": "pass_rate",
      "on_missing_expect": "skip_as_fail"
    },
    "config": {
      "match_mode": "normalized_exact",
      "normalization": { "type": "mcq_choice", "regex": "(?i)\\b([AB])\\b" }
    }
  }
}
```

### 5. 创建 data.jsonl

每行一个 JSON 对象：

```jsonl
{"id":"sample-001","input":{"type":"mcq","question":"问题1","options":["A. 选项1","B. 选项2"]},"labels":{"gold":"A"},"metadata":{"category":"cat1"}}
{"id":"sample-002","input":{"type":"mcq","question":"问题2","options":["A. 选项1","B. 选项2"]},"labels":{"gold":"B"},"metadata":{"category":"cat2"}}
```

### 6. 计算并填入 sha256

```bash
python scripts/compute-checksum.py datasets/<dimension>/<sub_dimension>/<dataset_id>/
```

脚本会自动计算 `data.jsonl` 的 sha256 并更新 `dataset.json`。

### 7. 本地校验

```bash
python scripts/validate.py --path datasets/<dimension>/<sub_dimension>/<dataset_id>/

# JSON 格式校验（与 GitHub CI 一致）
python scripts/lint-json.py

# 如遇 JSON 格式不一致，可一键自动修复
python scripts/lint-json.py --fix

# （可选）输出markdown格式，手动对比校验 README 统计是否需要更新
python scripts/stats.py --markdown
```

确保所有校验通过：
- JSON Schema 校验（`validate.py`）
- Checksum 校验（`validate.py`）
- Sample ID 唯一性校验（`validate.py`）
- JSON 格式规范（`lint-json.py`，2 空格缩进等）

### 8. 更新 README.md

更新 `README.md` 中的覆盖统计表格：

1. 找到对应维度的总览表格，更新数据集数和样本总量
2. 找到对应子维度的明细表格，添加新数据集信息

### 9. 提交 PR

```bash
git add .
git commit -m "Add dataset: <dataset_id>"
git push origin add-dataset/<dataset_id>
```

然后在 GitHub 上创建 Pull Request（PR）。

#### PR 提交规范（必须按模板填写）

本仓库启用 PR 模板：`.github/PULL_REQUEST_TEMPLATE.md`。创建 PR 后，请在 PR 描述中**逐项填写并勾选**，确保 reviewer 能快速核对：

- **变更类型**：勾选“新增数据集/更新现有数据集/修复数据问题/更新文档/其他”
- **描述**：简要说明本次变更内容与目的
- **数据集信息（新增/更新时必填）**：`dataset_id`、维度、子维度、样本数量、语言、许可证
- **提交 Checklist（必须完成）**
  - 数据集相关：目录选择正确、`dataset_id` 命名规范、`dataset.json` 必填完整、`data.jsonl` 存在且格式正确、sample `id` 唯一
  - 校验相关：已计算并填入 `data_files.files[].sha256`；本地校验通过 `python scripts/validate.py --path <dataset_path>/` 与 `python scripts/lint-json.py`
  - 文档相关：已更新 `README.md` 覆盖统计表格
  - 合规相关：许可证信息准确、上游数据允许再分发、不包含敏感个人信息（PII）或已按要求脱敏
- **上游数据源**：如来自外部数据/论文/仓库，请补充来源链接，便于溯源审计

## 提交 Checklist

在提交 PR 前，请确保完成以下检查：

- [ ] 选择了正确的维度和子维度目录
- [ ] `dataset_id` 命名符合规范：`ds_<dimension>_<slug>_v<major>`
- [ ] `dataset.json` 所有必填字段已完整填写
- [ ] `data.jsonl` 文件存在且格式正确
- [ ] 每个 sample 的 `id` 字段唯一
- [ ] `sha256` 已计算并填入 `data_files.files[].sha256`
- [ ] 本地校验通过：`python scripts/validate.py --path <dataset_path>/` 与 `python scripts/lint-json.py`
- [ ] 已更新 `README.md` 中的覆盖统计表格
- [ ] 许可证信息准确（确认上游数据集允许再分发）



## 常见错误与解决方案

### 1. Schema 校验失败

**错误**：`Additional properties are not allowed`

**原因**：字段名拼写错误或使用了未定义的字段

**解决**：检查 `dataset.json` 中的字段名拼写，参考 `docs/schema-guide.md`

### 2. Checksum 不匹配

**错误**：`Checksum mismatch for data.jsonl`

**原因**：修改 jsonl 文件后未更新 sha256

**解决**：重新运行 `python scripts/compute-checksum.py <dataset_path>/`

### 3. Sample ID 重复

**错误**：`Duplicate sample id: xxx`

**原因**：`data.jsonl` 中存在重复的 `id`

**解决**：确保每个 sample 的 `id` 字段唯一

### 4. 必填字段缺失

**错误**：`'xxx' is a required property`

**原因**：缺少必填字段

**解决**：参考 `docs/schema-guide.md` 补充缺失字段

### 5. name 格式错误

**错误**：`'My Dataset' does not match pattern`

**原因**：`name` 字段包含大写字母或空格

**解决**：使用小写字母、数字、下划线、短横线

## Review 标准

PR 将按以下标准进行审查：

1. **Schema 合规**：`dataset.json` 通过 Schema 校验
2. **数据完整**：`data.jsonl` 格式正确，样本完整
3. **可复现**：提供完整的 provenance 信息
4. **许可证合规**：上游数据集允许再分发
5. **文档更新**：README.md 统计表格已更新

## 获取帮助

如有问题，请：

1. 查阅 `docs/` 目录下的文档
2. 参考 `datasets/` 目录下已存在的数据集示例
3. 在 GitHub Issues 中提问

感谢你的贡献！
