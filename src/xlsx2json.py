import pandas as pd

file_name = '国家站'
# 读取 XLSX 文件
df = pd.read_excel(f'./data/xlsx/{file_name}_20250728.xlsx', engine='openpyxl')
# df = pd.read_excel('./data/xlsx/区域站_20250728.xlsx', engine='openpyxl')

# 转换为 JSON（默认是 'records' 格式，即每行一个 JSON 对象）
json_data = df.to_json(orient='records', force_ascii=False, indent=4)

# 保存为 JSON 文件
with open(f'./output/json/{file_name}_20250728.json', 'w', encoding='utf-8') as f:
    f.write(json_data)

print("转换完成！")