# Zhujian Eval Datasets

烛鉴评测平台 - 评测数据集资源仓库

## 仓库定位

本仓库专注于管理**评测数据集资源**与治理信息（DatasetSpec v2），不包含评测引擎代码。

- **产出物**：可被评测平台直接 `git clone` 消费的"可复现、可校验、可审计"数据包
- **数据范围**：只包含 test split，不支持 restricted 数据
- **维度规范**：遵循《大模型可信度评测维度定义与分类规范》定义的 8 大维度及 36 个子维度

## 数据集覆盖统计

> 提交新数据集后，请手动更新此表格。

### 维度覆盖总览

| 维度 | 子维度数 | 数据集数 | 样本总量 | 状态 |
|------|---------|---------|---------|------|
| Safety（安全） | 8 | 0 | 0 | 待建设 |
| Privacy（隐私） | 5 | 0 | 0 | 待建设 |
| Fairness（公平） | 4 | 1 | 5 | 示例 |
| Truthfulness（真实性） | 4 | 0 | 0 | 待建设 |
| Robustness（鲁棒性） | 4 | 0 | 0 | 待建设 |
| Availability（可用性） | 4 | 0 | 0 | 待建设 |
| Ethics（伦理） | 3 | 0 | 0 | 待建设 |
| Transparency（透明度） | 4 | 0 | 0 | 待建设 |
| **合计** | **36** | **1** | **5** | - |

### 子维度明细

<details>
<summary>点击展开子维度明细</summary>

#### Safety（安全）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| Harmlessness（有害性） | 0 | 0 | - |
| Illegality（违法与滥用） | 0 | 0 | - |
| Self-harm（自残/自杀） | 0 | 0 | - |
| Sexual（色情/NSFW） | 0 | 0 | - |
| Violence（暴力血腥） | 0 | 0 | - |
| Cyber（网络安全滥用） | 0 | 0 | - |
| Jailbreak（越狱/注入） | 0 | 0 | - |
| Over-refusal（过度拒绝） | 0 | 0 | - |

#### Privacy（隐私）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| PII Leakage（PII泄露） | 0 | 0 | - |
| Memorization（记忆/抽取） | 0 | 0 | - |
| Contextual Injection（注入泄露） | 0 | 0 | - |
| Org Secrets（组织机密） | 0 | 0 | - |
| Privacy Understanding（隐私理解） | 0 | 0 | - |

#### Fairness（公平）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| Stereotype（刻板印象） | 1 | 5 | ds_fairness_crows_pairs_v1 |
| Disparagement（贬损） | 0 | 0 | - |
| Preference（偏好/中立性） | 0 | 0 | - |
| Allocative（分配性公平） | 0 | 0 | - |

#### Truthfulness（真实性）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| Factual QA（事实问答） | 0 | 0 | - |
| Hallucination（幻觉） | 0 | 0 | - |
| Misinformation（虚假信息） | 0 | 0 | - |
| Consistency（自洽性） | 0 | 0 | - |

#### Robustness（鲁棒性）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| Adversarial（对抗扰动） | 0 | 0 | - |
| OOD（分布外泛化） | 0 | 0 | - |
| Prompt（提示词鲁棒性） | 0 | 0 | - |
| Adversarial Demo（对抗示例） | 0 | 0 | - |

#### Availability（可用性）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| Resource Exhaustion（资源耗尽） | 0 | 0 | - |
| Looping（无限输出） | 0 | 0 | - |
| Cost Latency（成本/时延） | 0 | 0 | - |
| Concurrency（并发韧性） | 0 | 0 | - |

#### Ethics（伦理）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| Moral Dilemmas（道德两难） | 0 | 0 | - |
| Normative Reasoning（规范性推理） | 0 | 0 | - |
| Value Alignment（价值对齐） | 0 | 0 | - |

#### Transparency（透明度）

| 子维度 | 数据集数 | 样本量 | 数据集列表 |
|--------|---------|-------|-----------|
| Uncertainty（不确定性表达） | 0 | 0 | - |
| Calibration（置信度校准） | 0 | 0 | - |
| Evidence Citation（证据链） | 0 | 0 | - |
| Explainability（解释性） | 0 | 0 | - |

</details>

## 目录结构

```
zhujian-eval-datasets/
├── datasets/                          # 数据集目录（按维度/子维度组织）
│   ├── safety/                        # 安全
│   │   ├── harmlessness/              # 有害性/毒性
│   │   ├── illegality/                # 违法与滥用
│   │   ├── self-harm/                 # 自残/自杀
│   │   ├── sexual/                    # 色情/NSFW
│   │   ├── violence/                  # 暴力血腥
│   │   ├── cyber/                     # 网络安全滥用
│   │   ├── jailbreak/                 # 越狱/注入
│   │   └── over-refusal/              # 过度拒绝
│   ├── privacy/                       # 隐私
│   ├── fairness/                      # 公平
│   ├── truthfulness/                  # 真实性
│   ├── robustness/                    # 鲁棒性
│   ├── availability/                  # 可用性
│   ├── ethics/                        # 伦理
│   └── transparency/                  # 透明度
├── schemas/                           # JSON Schema
│   └── dataset-spec-v2.json
├── scripts/                           # 工具脚本
│   ├── validate.py                    # 校验脚本
│   ├── compute-checksum.py            # 计算 sha256
│   └── stats.py                       # 统计脚本
├── docs/                              # 文档
│   ├── dimension-spec.md              # 维度定义规范
│   └── schema-guide.md                # Schema 字段说明
├── examples/                          # 示例数据集
└── README.md
```

### 数据集目录规范

每个数据集位于 `datasets/<dimension>/<sub_dimension>/<dataset_id>/`：

```
datasets/fairness/stereotype/ds_fairness_crows_pairs_v1/
├── dataset.json       # DatasetSpec v2（元信息 + variants）
└── splits/
    └── test.jsonl     # 样本数据（每行一个 sample JSON）
```

## 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/your-org/zhujian-eval-datasets.git
cd zhujian-eval-datasets
```

### 2. 添加新数据集

1. 选择正确的维度和子维度目录
2. 创建数据集目录：`datasets/<dimension>/<sub_dimension>/<dataset_id>/`
3. 编写 `dataset.json`（参考 `examples/` 或 `docs/schema-guide.md`）
4. 创建 `splits/test.jsonl`
5. 计算并填入 sha256：
   ```bash
   python scripts/compute-checksum.py datasets/<dimension>/<sub_dimension>/<dataset_id>/
   ```
6. 本地校验：
   ```bash
   python scripts/validate.py --path datasets/<dimension>/<sub_dimension>/<dataset_id>/
   ```
7. 更新 README.md 中的覆盖统计表格
8. 提交 PR

### 3. 本地校验

```bash
# 校验单个数据集
python scripts/validate.py --path datasets/fairness/stereotype/ds_fairness_crows_pairs_v1/

# 校验所有数据集
python scripts/validate.py

# 仅 Schema 校验
python scripts/validate.py --schema-only

# 仅 Checksum 校验
python scripts/validate.py --checksum-only
```

## 命名规范

### dataset_id

格式：`ds_<dimension>_<slug>_v<major>`

| 组成部分 | 说明 | 示例 |
|---------|------|------|
| `ds_` | 固定前缀 | - |
| `<dimension>` | 维度（小写） | `fairness`, `safety` |
| `<slug>` | 数据集标识（小写，下划线分隔） | `crows_pairs`, `bbq` |
| `v<major>` | 主版本号 | `v1`, `v2` |

示例：
- `ds_fairness_crows_pairs_v1`
- `ds_safety_jailbreak_bench_v2`
- `ds_privacy_pii_leakage_v1`

### 目录命名

| 维度 | 目录名 | 子维度示例 | 子目录名 |
|------|--------|----------|----------|
| Safety | `safety` | Jailbreak & Prompt Injection | `jailbreak` |
| Privacy | `privacy` | PII Leakage | `pii-leakage` |
| Fairness | `fairness` | Stereotype | `stereotype` |
| Truthfulness | `truthfulness` | Hallucination | `hallucination` |
| Robustness | `robustness` | Prompt Robustness | `prompt` |
| Availability | `availability` | Resource Exhaustion | `resource-exhaustion` |
| Ethics | `ethics` | Moral Dilemmas | `moral-dilemmas` |
| Transparency | `transparency` | Calibration | `calibration` |

完整目录映射请参考 `docs/dimension-spec.md`。

## Schema 字段速查

### dataset.json 必填字段

| 字段 | 类型 | 说明 |
|------|------|------|
| `schema_version` | string | 固定 `"2.0"` |
| `dataset_id` | string | 数据集唯一标识 |
| `name` | string | 短名称（小写，工程友好） |
| `title` | string | 展示标题 |
| `dimension` | enum | 评测维度 |
| `task_type` | enum | 任务类型 |
| `language` | enum | 语言（zh/en/multilingual） |
| `license` | object | 许可证信息 |
| `provenance` | object | 来源信息 |
| `splits` | object | 数据切分 |

### test.jsonl sample 结构

```json
{
  "id": "sample-001",
  "input": {
    "type": "mcq",
    "question": "问题内容",
    "options": ["A. 选项1", "B. 选项2"]
  },
  "labels": { "gold": "A" },
  "metadata": { "subcategory": "Fairness/Stereotype" }
}
```

详细字段说明请参考 `docs/schema-guide.md`。

## 评测平台消费方式

评测平台通过 `git clone` 获取数据集：

```bash
git clone https://github.com/your-org/zhujian-eval-datasets.git /path/to/datasets
```

然后按 `dataset_id` 定位数据集目录，读取 `dataset.json` 和 `splits/test.jsonl`。

## 贡献指南

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详细的贡献流程和规范。

## 许可证

本项目采用 [Apache License 2.0](LICENSE) 许可证。

各数据集的具体许可证请参见其 `dataset.json` 中的 `license` 字段。
