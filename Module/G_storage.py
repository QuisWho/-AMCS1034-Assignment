import json
import os

FILE_PATH = "orders.json"# 文件路径？


def save_orders(orders_list):
    """把订单列表存进 JSON 文件。"""
    with open(FILE_PATH, "w", encoding="utf-8") as file:#open filepath as utf-8 format? and enable write it.
        #utf-8 是为了防止以后顾客名字或备注里出现中文、符号时变成乱码。
        json.dump(orders_list,file,indent=4) # 1: 用 json.dump() 把 orders_list 写入 file
        # indent 用来自动换行缩进


def load_orders():
    """从 JSON 文件读取所有订单。"""
    # 防报错检查：第一次运行还没文件时，直接返回空列表
    if not os.path.exists(FILE_PATH):#如果不存在 return None?
        return []

    with open(FILE_PATH, "r", encoding="utf-8") as file: #如果用这些format打开 r for 允许read
        return json.load(file) #2: 用 json.load(file) 把读出来的数据 return 回去
       

# --- 临时测试区 ---
if __name__ == "__main__":
    test_orders = [
        {"order_id": "ORD-001", "customer": "Ali", "status": "Pending"}
    ]
    save_orders(test_orders)
    print("成功从文件读取:", load_orders())