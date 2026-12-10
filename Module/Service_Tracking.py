
try:
    from .Order_Management import STATUS_FLOW
except ImportError:
    from Order_Management import STATUS_FLOW

# Function to get the next status in the flow
def get_next_status(current_status):
    if current_status not in STATUS_FLOW:
        return None

    current_index = STATUS_FLOW.index(current_status)
    #index是内置函数，返回当前元素在列表中的索引值，若不存在则报错

    if current_index == len(STATUS_FLOW) - 1:
        return None

    return STATUS_FLOW[current_index + 1]


def filter_by_status(orders, target_status):
    result = []

    for order in orders:
        if order.get_status() == target_status:
            result.append(order)

    return result

# Function to advance the status of an order
def advance_order_status(order):
    next_status = get_next_status(order.get_status())

    if next_status is None:
        return False

    return order.set_status(next_status)


if __name__ == "__main__":
    print("Washing 的下一步是:", get_next_status("Washing"))
    print("Ready 的下一步是:", get_next_status("Ready"))
