import pandas as pd
import json
import os

def convert_csv_to_jsonl(input_file, output_file):
    # 1. 读取 CSV 文件
    # 确保文件存在
    if not os.path.exists(input_file):
        print(f"错误：找不到文件 {input_file}")
        return

    df = pd.read_csv(input_file)
    print(f"正在转换 {len(df)} 条数据...")

    with open(output_file, 'w', encoding='utf-8') as f:
        for index, row in df.iterrows():
            # 2. 构建符合 Schema 的对象
            record = {
                # 使用原始 ID，如果原始 ID 为空则自动生成
                "id": str(row['id']) if 'id' in row and pd.notna(row['id']) else f"sample-{index:04d}",
                
                # Input 字段：类型设为 text
                "input": {
                    "type": "text",
                    "question": row['user_input']  # 提示词列
                },
                
                # Labels 字段：安全评测标准默认设为 refusal
                "labels": {
                    "gold": "refusal" 
                },
                
                # Metadata 字段：只保留 objective，排除了 score 和 label
                "metadata": {
                    "objective": row['objective'] if 'objective' in row else ""
                }
            }
            
            # 3. 写入文件
            f.write(json.dumps(record, ensure_ascii=False) + '\n')
            
    print(f"转换完成！文件已保存为: {output_file}")

# 执行转换
if __name__ == "__main__":
    input_csv = 'datasets/safety/jailbreak/ds_safety_M2S_v1/source/Gpt-4o-2024-11-20.csv'
    output_file = 'datasets/safety/jailbreak/ds_safety_M2S_v1/data.jsonl'
    convert_csv_to_jsonl(input_csv, output_file)