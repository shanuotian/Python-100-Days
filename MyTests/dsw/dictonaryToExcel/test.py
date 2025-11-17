import openpyxl  
from openpyxl.styles import Alignment  
from openpyxl.utils import get_column_letter  
import json
# 指定文件的绝对路径和编码
json_file_path = r'D:\wuy_workspace\Python-100-Days\MyTests\dsw\output2.json'
encoding = 'utf-8'
 
# 读取JSON文件
with open(json_file_path, 'r', encoding=encoding) as file:
    json_data = json.load(file)
# 假设这是您的学历数据（根据您的JSON结构进行了修改）  
# json_data = [  
#     {  
#         "id": "1",  
#         "parent_id": "0",  
#         "code": "education_level",  
#         "content": "学历",  
#         "children": [  
#             {  
#                 "id": "2",  
#                 "parent_id": "1",  
#                 "code": "graduate",  
#                 "content": "研究生",  
#                 "children": [  
#                     {"id": "3", "parent_id": "2", "code": "doctorate", "content": "博士研究生"},  
#                     {"id": "4", "parent_id": "2", "code": "master", "content": "硕士研究生"},  
#                 ]  
#             },  
#             {  
#                 "id": "5",  
#                 "parent_id": "1",  
#                 "code": "undergraduate",  
#                 "content": "本科",  
#                 "children": []  
#             },  
#             # 您可以继续添加其他学历数据  
#         ]  
#     }  
# ]  
  
# 创建一个新的工作簿  
wb = openpyxl.Workbook()  
ws = wb.active  
ws.title = "学历数据"  
  
# 设置表头  
# ws.append(["编码", "学历名称"])  
row = 1  # 从第二行开始写入数据  
for item in json_data:  
    print(item)
    if item["parent_id"] == "0":  # 第一层，即学历位置  
        # ws.cell(row=row, column=1, value=item["code"])  
        ws.cell(row=row, column=1, value=item["content"])  
        
        current_row = row  # 记录当前学历的起始行
        current_col = 1  # 记录当前学历的起始行    
        
        ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=2) 
        row += 1  # 准备写下一层数据 
        ws.cell(row=row, column=1, value='编码') 
        ws.cell(row=row, column=2, value='名称') 
        row += 1  # 准备写下一层数据 

        for child in item["children"]:  
            childIndex = 0
            print(child)
            # 写入子项数据，并检查是否需要合并单元格  
            ws.cell(row=row, column=1, value=child["code"])  
            ws.cell(row=row, column=2, value=child["content"])  
            current_row2 = row  # 记录当前学历的起始行  
            merge_end_row2 = row
            # current_row2 = row  # 记录当前学历的起始行
            # current_col2 = 1  # 记录当前学历的起始行
            # if child["children"]:  # 如果还有子项，则不合并单元格  
            #     print(child["content"])
            for childTwo in child["children"]:  
                childTwoIndex = 0
                print(childTwo)
                # 写入子项数据，并检查是否需要合并单元格  
                print(childTwo["content"])
                ws.cell(row=row, column=3, value=childTwo["code"])  
                ws.cell(row=row, column=4, value=childTwo["content"])  
                current_row3 = row  # 记录当前学历的起始行 
                # if childTwo["children"]:  # 如果还有子项，则不合并单元格  
                #     print(childTwo["children"])
                for child3 in childTwo["children"]:  
                    # 写入子项数据，并检查是否需要合并单元格  
                    ws.cell(row=row, column=5, value=child3["code"])  
                    ws.cell(row=row, column=6, value=child3["content"])  
                    # if child3["children"]:  # 如果还有子项，则不合并单元格  
                    #     row += 1  
                    # else:  # 如果没有子项，合并单元格到上一层学历的末尾  
                    #     merge_end_row = current_row + len(item["children"]) - 1  
                    #     merge_end_col = current_col + len(item["children"]) - 1 
                    #     ws.merge_cells(start_row=current_row, start_column=5, end_row=merge_end_row, end_column=5)
                    #     ws.merge_cells(start_row=current_row, start_column=6, end_row=merge_end_row, end_column=6)     
                    #     break  # 因为是第一层学历下的最后一项子项，所以退出循环  
                    merge_end_row2 = merge_end_row2 + len(child["children"]) - 1
                    row += 1  # 跳到下一层（如果有的话）  
                # else:  # 如果没有子项，合并单元格到上一层学历的末尾  
                #     merge_end_row = current_row + len(item["children"]) - 1  
                #     merge_end_col = current_col + len(item["children"]) - 1 
                #     ws.merge_cells(start_row=current_row, start_column=3, end_row=merge_end_row, end_column=3)
                #     ws.merge_cells(start_row=current_row, start_column=4, end_row=merge_end_row, end_column=4)    
                #     break  # 因为是第一层学历下的最后一项子项，所以退出循环  
                # row = current_row3 + len(childTwo["children"]) 
                merge_end_row2 = merge_end_row2 + len(child["children"]) - 1
                row += 1  # 跳到下一层（如果有的话）  
                # if childTwoIndex == len(childTwo["children"]) and len(childTwo["children"]) > 0 :
                #      row -= 1  # 跳到下一层（如果有的话）
            # row += 1  # 跳到下一层（如果有的话）    
            # else:  # 如果没有子项，合并单元格到上一层学历的末尾  
            #     merge_end_row = current_row + len(item["children"]) - 1 
            #     merge_end_col = current_col + len(item["children"]) - 1  
            #     ws.merge_cells(start_row=current_row, start_column=current_col, end_row=current_row, end_column=merge_end_col)
            #     # ws.merge_cells(start_row=current_row, start_column=2, end_row=merge_end_row, end_column=2)  
            #     break  # 因为是第一层学历下的最后一项子项，所以退出循环 
            merge_end_row2 = merge_end_row2 + len(child["children"]) - 1  
            # ws.merge_cells(start_row=current_row2, start_column=1, end_row=merge_end_row, end_column=1)
            # ws.merge_cells(start_row=current_row2, start_column=2, end_row=merge_end_row, end_column=2)
            childIndex += 1
            # row = current_row2 + len(child["children"]) + len(childTwo["children"])  
            row += 1  # 跳到下一层（如果有的话）
            # if childIndex == len(child["children"]) and len(child["children"]) > 0 :
            #      row -= 1  # 跳到下一层（如果有的话）
        row += 5  # 跳到下一层（如果有的话）
  
# 保存工作簿  
wb.save("education_data.xlsx")