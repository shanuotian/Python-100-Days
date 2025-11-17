from openpyxl import Workbook  
from openpyxl.styles import Alignment  
from openpyxl.utils import get_column_letter  

import json
# 指定文件的绝对路径和编码
json_file_path = r'D:\wuy_workspace\Python-100-Days\MyTests\dsw\output2.json'
encoding = 'utf-8'
 
# 读取JSON文件
with open(json_file_path, 'r', encoding=encoding) as file:
    json_data = json.load(file)

# 假设json_data是从文件或字符串加载的JSON数据  
json_data = [
    {
        "id": "1679020434860806146",
        "parent_id": "0",
        "code": "safety_risk_evaluation_guidelines_method",
        "content": "安全模块-风险-评价导则-评价方法",
        "children": [
            {
                "id": "1679021465409687553",
                "parent_id": "1679020434860806146",
                "code": "001",
                "content": "LEC评定法",
                "children": [{
					"id": "1679021465409687554",
					"parent_id": "1679021465409687553",
					"code": "0001",
					"content": "LEC评定法0001",
					"children": []
				}]
            }
		]
	}
]
  
# 创建一个新的Workbook对象  
wb = Workbook()  
ws = wb.active  
ws.title = "Tree Structure"  
def column_index_to_letter(n):  
    string = ""  
    while n > 0:  
        n, remainder = divmod(n - 1, 26)  
        string = chr(65 + remainder) + string  
    return string  
# 递归函数来填充Excel表格并设置合并范围  
def fill_worksheet(nodes, parent_row=1, depth=0, prev_col=None):  
    for node in nodes:  
        # 设置单元格内容和对齐方式  
        print("depth: " , depth)
        cell = ws.cell(row=parent_row, column=1 + depth * 2, value=node['code'])  
        cell.alignment = Alignment(horizontal='center')  
        cell = ws.cell(row=parent_row, column=2 + depth * 2, value=node['content'])  
        cell.alignment = Alignment(horizontal='center', wrap_text=True)  
  
        # 检查是否是第一层节点，合并上方单元格  
        if depth == 0:  
            # 合并上方单元格（如果这不是第一个第一层节点）  
            if parent_row > 1:  
                start_row = parent_row - 1  
                end_row = parent_row  
                ws.merge_cells(start_row=start_row, start_column=1, end_row=end_row, end_column=2)  
  
        # 合并左侧单元格（只合并同级别的第一个节点）  
        if prev_col:  
            ws.merge_cells(start_row=parent_row, start_column=prev_col, end_row=parent_row, end_column=depth * 2)  
  
        # 递归处理子节点（如果有的话）  
        if 'children' in node and node['children']:  
            new_parent_row = fill_worksheet(node['children'], parent_row + 1, depth + 1, depth * 2)  
        else:  
            new_parent_row = parent_row + 1  
        
        ws.merge_cells(start_row=parent_row - 1, start_column=1, end_row=new_parent_row, end_column=2)
  
    return new_parent_row  
  
# 从根节点开始填充表格  
last_row = fill_worksheet(json_data)  
print("last_row",last_row)
  
# 自动调整列宽以适应内容（可选）  
for column_cells in ws.iter_cols(min_row=1, max_col=ws.max_column, max_row=last_row):  
    max_length = 0  
    for cell in column_cells:  
        if cell.value and len(str(cell.value)) > max_length:  
            max_length = len(str(cell.value))  
    adjusted_width = (max_length + 2) * 1.2  
    # 将列索引转换为列字母  
    column_letter = column_index_to_letter(cell.column)  
    if adjusted_width > ws.column_dimensions[column_letter].width:  
        ws.column_dimensions[column_letter].width = adjusted_width  
  
# 保存Workbook到文件  
wb.save('tree_structure.xlsx')