# 模拟从数据库查询得到的数据  
data = [  
    {'id': 1, 'parent_id': None},  
    {'id': 2, 'parent_id': 1},  
    {'id': 3, 'parent_id': 1},  
    {'id': 4, 'parent_id': 2},  
    {'id': 5, 'parent_id': 2},  
    {'id': 6, 'parent_id': 4},  
]  
  
# 创建一个字典，用于快速根据id查找节点  
id_map = {item['id']: item for item in data}  
  
# 创建一个空列表，用于存储树的根节点  
tree = []  
  
# 遍历数据，为每个节点添加children列表（如果还没有的话）  
for item in id_map.values():  
    item['children'] = []  
  
# 递归函数，用于将节点添加到其父节点的children列表中  
def add_to_parent(item, parent_id):  
    if parent_id is not None:  
        parent = id_map.get(parent_id)  
        if parent:  
            parent['children'].append(item)  
        else:  
            print(f"Parent ID {parent_id} not found")  
    else:  
        # 如果没有parent_id，则认为是根节点  
        tree.append(item)  
  
# 遍历数据，为每个节点调用add_to_parent函数  
for item in data:  
    add_to_parent(item, item['parent_id'])  
  
# 打印结果树  
def print_tree(tree, indent=0):  
    for item in tree:  
        print(' ' * indent + str(item['id']))  
        print_tree(item['children'], indent + 2)  
  
print_tree(tree)