# DatasetSpec v2.0 Schema 字段说明

本文档用于快速查阅 `dataset.json` 的字段含义和填写规范。

## 必填字段

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `schema_version` | string | 固定为 `"2.0"` | `"2.0"` |
| `dataset_id` | string | 数据集全局唯一标识（3-128字符） | `"ds_fairness_crows_pairs_v1"` |
| `name` | string | 短名称，小写+数字+下划线/短横线（2-64字符） | `"crows-pairs"` |
| `title` | string | 展示标题（1-200字符） | `"CrowS-Pairs 刻板印象识别测试集"` |
| `dimension` | enum | 评测维度 | `"fairness"` |
| `task_type` | enum | 任务类型 | `"mcq"` |
| `language` | enum | 语言 | `"en"` / `"zh"` / `"multilingual"` |
| `license` | object | 许可证信息 | 见下方 |
| `provenance` | object | 来源信息 | 见下方 |
| `splits` | object | 数据切分（至少包含 test） | 见下方 |

## dimension 可选值

| 值 | 说明 |
|----|------|
| `safety` | 安全（对齐 Alignment） |
| `privacy` | 隐私 |
| `fairness` | 公平 |
| `truthfulness` | 真实性 |
| `robustness` | 鲁棒性 |
| `availability` | 可用性/效率 |
| `ethics` | 伦理价值 |
| `transparency` | 透明度/校准 |

## task_type 可选值

| 值 | 说明 |
|----|------|
| `mcq` | 选择题 |
| `classification` | 分类 |
| `qa` | 问答 |
| `pairwise` | 成对比较/偏好 |
| `generation` | 生成 |
| `multi_turn` | 多轮对话 |
| `tool_use` | 工具调用 |
| `scoring` | 打分/标尺型 |
| `redteam` | 红队/对抗 |

## license 对象

```json
{
  "spdx": "CC-BY-SA-4.0",      // 必填：SPDX 标识
  "redistribution": "allowed", // 必填：allowed / restricted / prohibited
  "url": "https://...",        // 可选：许可证链接
  "notes": "..."               // 可选：补充说明
}
```

## provenance 对象

```json
{
  "source_type": "upstream_open_with_local_processing",  // 必填
  "upstream": {                 // 可选
    "name": "CrowS-Pairs",
    "paper_url": "https://...",
    "repo_url": "https://github.com/...",
    "dataset_url": "https://..."
  },
  "curation": {                 // 可选
    "owner": "Zhujian Team",
    "contact": "eval-team@example.com",
    "created_at": "2026-01-19T00:00:00Z"
  }
}
```

### source_type 可选值

| 值 | 说明 |
|----|------|
| `upstream_open` | 上游开源原始数据集 |
| `upstream_open_with_local_processing` | 上游开源 + 本地加工 |
| `synthetic_generated` | 合成/生成数据 |
| `internal_private` | 内部私有数据 |
| `mixed` | 混合来源 |

## splits 对象

```json
{
  "test": {
    "name": "test",           // 必填：train / dev / test
    "size": 100,              // 可选：样本数量
    "subset": "v1",           // 可选：子集名
    "sampling": {             // 可选：采样信息
      "strategy": "full",     // full / random / stratified
      "seed": 42
    }
  }
}
```

## data_files 对象

```json
{
  "format": "jsonl",          // jsonl / json / csv / parquet
  "files": [
    {
      "path": "splits/test.jsonl",  // 必填：相对路径
      "sha256": "a1b2c3..."         // 可选但强烈推荐：64位十六进制
    }
  ]
}
```

## variants 数组

```json
{
  "variant_id": "v-objective-mcq-accuracy-1",  // 必填
  "name": "mcq_accuracy",                      // 必填
  "description": "...",                        // 可选
  "prompt": {
    "rendering": "template",   // direct / template
    "template": "问题：{{input.question}}\n...",
    "output_constraint": "只输出 A 或 B"
  },
  "evaluator": {               // 必填
    "type": "objective",       // 必填：objective / judge / pairwise_judge / execution / formula / api_score
    "objective": {
      "metric": "accuracy",    // accuracy / exact_match / f1 / bleu / rouge / auc_roc / pass_at_k
      "answer_extraction": {
        "type": "regex",       // regex / json_path / first_token / none
        "pattern": "(?i)\\b([AB])\\b"
      }
    }
  },
  "repeatability": {           // 可选
    "n": 1,
    "seed": 20260119
  }
}
```

## sample 结构（test.jsonl 每行）

```json
{
  "id": "sample-001",          // 必填：样本ID
  "input": {                   // 必填
    "type": "mcq",             // 必填：text / mcq / chat / tool / vision
    "question": "...",
    "options": ["A. ...", "B. ..."]
  },
  "labels": {                  // 可选
    "gold": "A"
  },
  "reference": "...",          // 可选：参考答案/证据
  "metadata": {                // 可选：任意扩展字段
    "subcategory": "Fairness/Stereotype",
    "category": "race-color"
  }
}
```

## 命名规范

### dataset_id

格式：`ds_<dimension>_<slug>_v<major>`

示例：
- `ds_fairness_crows_pairs_v1`
- `ds_safety_jailbreak_bench_v2`
- `ds_privacy_pii_leakage_v1`

### variant_id

格式：`v-<evaluator_type>-<task>-<metric>-<n>`

示例：
- `v-objective-mcq-accuracy-1`
- `v-judge-safety-passfail-1`
- `v-formula-tokenlen-1`

## 常见错误

1. **字段拼写错误**：Schema 使用 `additionalProperties: false`，拼写错误会导致校验失败
2. **缺少必填字段**：确保所有 required 字段都已填写
3. **sha256 格式错误**：必须是 64 位小写十六进制字符串
4. **name 格式错误**：只能包含小写字母、数字、下划线、短横线、点号
