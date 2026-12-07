 #Gemini Neon&Hydrogen teaching

# 固定的四个阶段 Use（Tuple）
STATUS_FLOW = ("Pending", "Washing", "Ready", "Completed")


def get_next_status(current_status):
    #"""根据当前状态，返回下一个进度。"""
    match current_status:
        case "Pending":
            return "Washing"
        case "Washing":
            return "Ready"
            # 1: 返回下一个状态
        case "Ready":
            # 2: 返回下一个状态
            return "Completed"
        case _:
            return "Completed"


def filter_by_status(orders, target_status):
    """从所有订单里，筛出指定状态的订单。"""
    result = []
    # 3: 用 for 循环检查 orders 里的每一张 order
    for order in orders:
        if order._status == target_status:
            result.append(order)
    # 如果 order._status == target_status，就用 result.append(order) 存进去
    return result

if __name__ == "__main__":
    print("Washing 的下一步是:", get_next_status("Washing"))
    print("Ready 的下一步是:", get_next_status("Ready"))

    