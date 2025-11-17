'''
Author: 吴杨 wu_y23@ecidi.com
Date: 2024-11-25 14:27:22
LastEditors: 吴杨 wu_y23@ecidi.com
LastEditTime: 2024-11-25 14:37:43
FilePath: \Python-100-Days\MyTests\dsw\excelToJson\test.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import pandas as pd

# 读取Excel文件
file_path = 'yourfile.xlsx'
file_path = r'D:\\wuy_workspace\\Python-100-Days\\MyTests\\dsw\\excelToJson\\数据分析.xlsx'
df = pd.read_excel(file_path)

# 将DataFrame转换为JSON
json_data = df.to_json(orient='records', lines=False, force_ascii=False)

# 写入到文件
output_file_path = 'output1125.json'
with open(output_file_path, 'w', encoding='utf-8') as json_file:
    json_file.write(json_data)

print(f"转换完成，JSON文件已保存到 {output_file_path}")