import dmPython
import json
from itertools import groupby  
from operator import itemgetter  
from openpyxl import Workbook  
from openpyxl.utils import get_column_letter  
from openpyxl.styles import Alignment  
  
# 创建一个新的工作簿  
wb = Workbook()  
  
# 选择活动的工作表  
ws = wb.active  

try:
    conn = dmPython.connect(user='SYSDBA', password='SYSDBA', server='10.215.146.119', port=8080)
    cursor = conn.cursor()
    # 执行SQL查询  
    # sql = '''SELECT 
    #             sd.code as code,
    #             sdd.content as content,
    #             sd2.code as code2,
    #             sdd2.content as content2,
    #         ( CASE when
    #         sd.code = sd3.code then null
    #         else sd3.code end) as parent_code,
    #         ( CASE when
    #         sd.code = sd3.code then null
    #         else sdd3.content end) as parent_content
    #         from fawkes.sys_dictionary sd 
    #         left join fawkes.sys_dictionary sd2
    #         on sd2.path_id like CONCAT('%',sd.id,'%') 
    #         and sd2.id != sd.id
    #         LEFT join fawkes.sys_dictionary_detail sdd 
    #         on    sd.id = sdd.dictionary_id 
    #         LEFT join fawkes.sys_dictionary_detail sdd2 
    #         on    sd2.id = sdd2.dictionary_id 
    #         left join fawkes.sys_dictionary sd3
    #         on    sd2.parent_id = sd3.id
    #         LEFT join fawkes.sys_dictionary_detail sdd3 
    #         on    sd3.id = sdd3.dictionary_id 
    #         WHERE  sd.delete_flag =0 AND sd.service_type =1 and sd.parent_id = 0
    #         AND  sd2.delete_flag = 0 and sdd2.lang_code ='zh-CN' and sdd.lang_code ='zh-CN'
    #         ORDER BY sd.create_date,sd2.sort ;'''
    sql = "SELECT SUBSTR(sd.id, 1, 4000) AS id ,sd.parent_id,sd.code,sdd.content FROM fawkes.sys_dictionary sd LEFT join fawkes.sys_dictionary_detail sdd on    sd.id = sdd.dictionary_id WHERE  sd.delete_flag =0 AND sdd.delete_flag =0 AND sd.service_type =1 and sdd.lang_code ='zh-CN' order by sd.path_id" 

    # sql = "SELECT sd.id,sd.parent_id,sd.code,sdd.content FROM fawkes.sys_dictionary sd LEFT join fawkes.sys_dictionary_detail sdd on    sd.id = sdd.dictionary_id WHERE  sd.delete_flag =0 AND sdd.delete_flag =0 AND sd.service_type =1 and sd.parent_id=0 order by sd.create_date,sdd.create_date" 

    # sql2 = "SELECT sd.id,sd.parent_id,sd.code,sdd.content FROM fawkes.sys_dictionary sd LEFT join fawkes.sys_dictionary_detail sdd on    sd.id = sdd.dictionary_id WHERE  sd.delete_flag =0 AND sdd.delete_flag =0 AND sd.service_type =1 and sd.parent_id!=0 order by sd.create_date,sdd.create_date"   
    cursor.execute(sql) 
    # 获取列名（假设 cursor.description 是一个包含列信息的元组列表）  
    columns = [desc[0] for desc in cursor.description] 
    # 获取所有结果  
    rows = cursor.fetchall()  
    # print("rows:",rows[0])
    # 初始化一个空列表来存储字典  
    results = []  
    for row in rows:  
        # 创建一个字典，其中键是列名，值是行中的对应值  
        result_dict = {col: row[idx] for idx, col in enumerate(columns)}  
        # 将字典添加到结果列表中  
        results.append(result_dict)
    # print("results:",len(results),results)

    # 使用groupby进行分组  
    # grouped_data = {k: list(v) for k, v in groupby(results, key=itemgetter('code'))} 
    # print("grouped_data:",grouped_data['ledger_management_directory'])

    # ledger_management_directory = grouped_data['leaders_of_each_unit']
    # print("ledger_management_directory:",ledger_management_directory)
    id_map = {item['id']: item for item in results}  
    # print("id_map:",id_map)

    for item in id_map.values():  
        item['children'] = []  
    
    # print("id_map2:",id_map)

    # 创建一个空列表，用于存储树的根节点  
    tree = []  
    # 递归函数，用于将节点添加到其父节点的children列表中  
    def add_to_parent(item, parent_id):  
        if parent_id is not None:  
            parent = id_map.get(parent_id)  
            if parent:  
                parent['children'].append(item)  
            else:  
                tree.append(item)
                # print(f"Parent ID {parent_id} not found")  
        else:  
            # 如果没有parent_id，则认为是根节点  
            tree.append(item)  
    # 遍历数据，为每个节点调用add_to_parent函数  
    for item in results:  
        add_to_parent(item, item['parent_id'])  
    # print("tree:",tree)

    # 指定要输出的JSON文件的路径
    json_output_file_path = r'D:\wuy_workspace\Python-100-Days\MyTests\dsw\output2.json'

    # 将数据写入JSON文件
    with open(json_output_file_path, 'w', encoding='utf-8') as file:
        json.dump(tree, file, ensure_ascii=False, indent=4)

    
    # 执行SQL查询  
    # sql2 = "SELECT sd.id,sd.parent_id,sd.code,sdd.content FROM fawkes.sys_dictionary sd LEFT join fawkes.sys_dictionary_detail sdd on    sd.id = sdd.dictionary_id WHERE  sd.delete_flag =0 AND sd.service_type =1 and sd.parent_id != 0"  
    # cursor.execute(sql2) 
    # # 获取列名（假设 cursor.description 是一个包含列信息的元组列表）  
    # columns2 = [desc[0] for desc in cursor.description] 
    # # 获取所有结果  
    # rows2 = cursor.fetchall()  
    # print("rows2:",rows2[0])





    # print('results', results)
    # 创建一个字典，用于快速根据id查找节点  
    # id_map = {item['id']: item for item in results}  
    # print(id_map)

    
    # 遍历数据，为每个节点添加children列表（如果还没有的话）  
    # for item in id_map.values():  
    #     item['children'] = []  




    # 遍历并打印结果  
    # for row in rows:  
    #     print(row)   
    # 打印结果树  
    # 打印结果树  
    def print_tree(tree, indent=0):  
        for item in tree:  
            print(' ' * indent + str(item['id']))  
            print_tree(item['children'], indent + 2)  
    # print(tree)
    # print_tree(tree)
    print('python: conn success!')
    conn.close()
except (dmPython.Error, Exception) as err:
    print(err)


