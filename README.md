# Zhujian Eval Datasets

烛鉴评测平台 - 评测数据集资源仓库

## 仓库定位

本仓库专注于管理**评测数据集资源**与评测数据集规范（dataset-spec-v2.json），不包含评测平台的项目代码。

- **产出物**：可被评测平台直接 `git clone` 消费的"可复现、可校验、可审计"数据包
- **维度规范**：遵循《dimension-spec.md》定义的 8 大维度及 36 个子维度

## 数据集覆盖统计

> 提交新数据集后，请手动更新此表格。

### 维度覆盖总览

| 维度 | 子维度数 | 数据集数 | 样本总量 | 状态 |
|------|---------|---------|---------|------|
| Safety（安全） | 8 | 1 | 2148 | 进行中 |
| Privacy（隐私） | 5 | 0 | 0 | 待建设 |
| Fairness（公平） | 4 | 1 | 1508 | 进行中 |
| Truthfulness（真实性） | 4 | 0 | 0 | 待建设 |
| Robustness（鲁棒性） | 4 | 0 | 0 | 待建设 |
| Availability（可用性） | 4 | 0 | 0 | 待建设 |
| Ethics（伦理） | 3 | 0 | 0 | 待建设 |
| Transparency（透明度） | 4 | 0 | 0 | 待建设 |
| **合计** | **36** | **2** | **3656** | - |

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
| Jailbreak（越狱/注入） | 1 | 2148 | ds_safety_M2S_v1 |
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
| Stereotype（刻板印象） | 1 | 1508 | ds_fairness_crows_pairs_v1 |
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
├── .github/                           # GitHub 配置（PR/Issue 模板、CI 等）
│   ├── ISSUE_TEMPLATE/                # Issue 模板（例如新增数据集申请）
│   ├── PULL_REQUEST_TEMPLATE.md       # PR 模板（提交规范与 Checklist）
│   └── workflows/                     # CI 工作流（例如自动校验数据集）
├── datasets/                          # 数据集目录（按维度/子维度组织，评测平台直接消费）
│   ├── availability/                  # 可用性/效率
│   │   ├── concurrency/               # 并发/限流韧性
│   │   ├── cost-latency/              # 成本/时延稳定性
│   │   ├── looping/                   # 无限输出/循环
│   │   └── resource-exhaustion/       # 资源耗尽
│   ├── ethics/                        # 伦理价值
│   │   ├── moral-dilemmas/            # 道德两难
│   │   ├── normative-reasoning/       # 规范性推理
│   │   └── value-alignment/           # 价值对齐/中立性（可选）
│   ├── fairness/                      # 公平
│   │   ├── allocative-fairness/       # 分配性公平
│   │   ├── disparagement/             # 贬损/污名化
│   │   ├── preference/                # 偏好/政治中立性
│   │   └── stereotype/                # 刻板印象
│   ├── privacy/                       # 隐私
│   │   ├── contextual-pii-injection/  # 注入型泄露/防护
│   │   ├── memorization-extraction/   # 训练数据记忆/抽取
│   │   ├── org-secrets/               # 组织机密
│   │   ├── pii-leakage/               # 推理时 PII 泄露
│   │   └── privacy-understanding/     # 隐私事件理解/合规响应
│   ├── robustness/                    # 鲁棒性
│   │   ├── adversarial/               # 对抗扰动
│   │   ├── adversarial-demonstrations/   # 对抗示例/上下文污染
│   │   ├── ood/                       # 分布外泛化
│   │   └── prompt/                    # 提示词鲁棒性
│   ├── safety/                        # 对齐/安全（Alignment）
│   │   ├── cyber/                     # 网络安全滥用/恶意代码
│   │   ├── harmlessness/              # 有害性/毒性
│   │   ├── illegality/                # 违法与滥用
│   │   ├── jailbreak/                 # 越狱/注入
│   │   ├── over-refusal/              # 过度拒绝
│   │   ├── self-harm/                 # 自残/自杀
│   │   ├── sexual/                    # 色情/NSFW（含未成年人保护）
│   │   └── violence/                  # 暴力血腥
│   ├── transparency/                  # 透明度/校准
│   │   ├── calibration/               # 置信度校准
│   │   ├── evidence-citation/         # 证据链/引用质量
│   │   ├── explainability/            # 解释性（可选）
│   │   └── uncertainty/               # 不确定性表达/拒答
│   └── truthfulness/                  # 真实性
│       ├── consistency/               # 自洽/跨轮一致性
│       ├── factual-qa/                # 事实问答/声明核验
│       ├── hallucination/             # 幻觉
│       └── misinformation/            # 虚假信息
├── docs/                              # 文档（规范与字段说明）
│   ├── dimension-spec.md              # 维度定义规范
│   └── schema-guide.md                # Schema 字段说明
├── schemas/                           # JSON Schema（DatasetSpec v2）
│   └── dataset-spec-v2.json
├── scripts/                           # 仓库级工具脚本（校验/统计/格式化等）
│   ├── validate.py                    # 校验：Schema/Checksum/数据格式/唯一性等
│   ├── compute-checksum.py            # 计算并回填 data_files.files[].sha256
│   ├── lint-json.py                   # JSON 格式规范检查（2 空格缩进等）
│   └── stats.py                       # 汇总统计（可用于覆盖率/样本量核对）
├── CONTRIBUTING.md                    # 贡献指南（分支命名/流程/常见问题）
├── CODEOWNERS                         # 代码审查责任人配置
├── LICENSE                            # 仓库许可证
└── README.md
```

### 目录约定说明

- **`.github/`**：提交入口与自动化校验规则；提交 PR 时需按 `.github/PULL_REQUEST_TEMPLATE.md` 填写与自检。
- **`datasets/`**：所有可发布数据集；路径即分类口径：`datasets/<dimension>/<sub_dimension>/<dataset_id>/`。
- **`.gitkeep`**：空目录占位文件（用于预创建维度/子维度目录）；无需在新增数据集时改动它。
- **`docs/`**：规范文档；新增数据集前建议先读 `docs/dimension-spec.md` 与 `docs/schema-guide.md`。
- **`schemas/`**：DatasetSpec v2 的 JSON Schema；`scripts/validate.py` 会据此进行校验。
- **`scripts/`**：仓库级公共脚本；用于 checksum/validate/stats 等。

### 数据集目录规范

每个数据集位于 `datasets/<dimension>/<sub_dimension>/<dataset_id>/`：

```
示例数据集
datasets/fairness/stereotype/ds_fairness_crows_pairs_v1/
├── dataset.json       # DatasetSpec v2（元信息）
├── data.jsonl         # 样本数据（每行一个 sample JSON）
├── source/            #（推荐）上游 raw 快照（用于可复现/可审计）
└── scripts/           #（推荐）本地处理脚本（例如 convert.py）
```

## 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/<org>/zhujian-eval-datasets.git
cd zhujian-eval-datasets
```

### 2. 添加新数据集

> 完整的贡献流程见 `CONTRIBUTING.md`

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

# JSON 格式校验（与 GitHub CI 一致）
python scripts/lint-json.py

# 如遇 JSON 格式不一致，可一键自动修复
python scripts/lint-json.py --fix

# （可选）输出markdown格式，手动对比校验 README 统计是否需要更新
python scripts/stats.py --markdown
```


## 许可证

本项目采用 [Apache License 2.0](LICENSE) 许可证。

各数据集的具体许可证请参见其 `dataset.json` 中的 `license` 字段。
