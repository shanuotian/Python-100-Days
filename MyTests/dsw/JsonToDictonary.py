'''
Author: 吴杨 wu_y23@ecidi.com
Date: 2024-05-07 08:32:04
LastEditors: 吴杨 wu_y23@ecidi.com
LastEditTime: 2024-05-07 14:50:49
FilePath: \Python-100-Days\MyTests\dsw\JsonToDictonary.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import json
 
# 指定文件的绝对路径和编码
json_file_path = r'D:\wuy_workspace\Python-100-Days\MyTests\dsw\data.json'
json_file_path2 = r'D:\wuy_workspace\Python-100-Days\MyTests\dsw\dictionary.json'
encoding = 'utf-8'
 
# 读取JSON文件
with open(json_file_path, 'r', encoding=encoding) as file:
    data = json.load(file)
 
# 使用读取的数据
# print(data)

with open(json_file_path2, 'r', encoding=encoding) as file:
    destination_json_array = json.load(file)

sysDictionaryDetailsStr = '[{"id":null,"createBy":null,"createDate":null,"updateBy":null,"updateDate":null,"deleteFlag":null,"langCode":"zh-CN","content":"安全模块-风险-作业类别","dictionaryId":null,"tenantId":100000,"ext1":null,"ext2":null,"ext3":null,"ext4":null,"ext5":null}]'
# sysDictionaryDetailsStr = '[{"id":null,"createBy":null,"createDate":null,"updateBy":null,"updateDate":null,"deleteFlag":null,"langCode":"zh-CN","content":"施工作业类","dictionaryId":null,"tenantId":100000,"ext1":null,"ext2":null,"ext3":null,"ext4":null,"ext5":null}]'
childrenItemStr = '{"code":"10","serviceType":1,"isGeneral":true,"tenantId":100000}'
sysDictionaryDetails = json.loads(sysDictionaryDetailsStr)
# print(destination_json_array)
destination_json_array[0]['children'] = []

print(destination_json_array)
for item in data:
    # print(item)
    childrenItem = json.loads(childrenItemStr)
    sysDictionaryDetails = json.loads(sysDictionaryDetailsStr)
    # destination_json_item = {}
    childrenItem['code'] = item['id']
    childrenItem['children'] = []
    sysDictionaryDetails[0]['content'] = item['dictName']
    childrenItem['sysDictionaryDetails'] = sysDictionaryDetails
    destination_json_array[0]['children'].append(childrenItem)
    for childCode in item['childCodeList']:
        print(childCode)
        childrenItem2 = json.loads(childrenItemStr)
        sysDictionaryDetails2 = json.loads(sysDictionaryDetailsStr)
        childrenItem2['code'] = childCode['id']
        sysDictionaryDetails2[0]['content'] = childCode['itemName']
        childrenItem2['sysDictionaryDetails'] = sysDictionaryDetails2
        childrenItem['children'].append(childrenItem2)

    # print(childrenItem)
# 指定要输出的JSON文件的路径
json_output_file_path = r'D:\wuy_workspace\Python-100-Days\MyTests\dsw\output.json'

# 将数据写入JSON文件
with open(json_output_file_path, 'w', encoding='utf-8') as file:
    json.dump(destination_json_array, file, ensure_ascii=False, indent=4)
# print(destination_json_array)