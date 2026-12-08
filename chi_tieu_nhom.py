"""Thống kê chi tiêu theo nhóm lồng nhau trên màn hình "Quản lý chi tiêu" của ví MoMo."""


def total_spending(items):
    # Tổng tiền của mọi giao dịch trong items, kể cả giao dịch nằm trong các nhóm con.
    # Mỗi phần tử là một số tiền (số nguyên) hoặc một nhóm con (list).
    total = 0
    for item in items:
        if type(item) == list:
            total += total_spending(item)
        else:
            total += item
    return total


def count_transactions(items):
    # Số giao dịch (số tiền) trong items, kể cả trong các nhóm con.
    count = 0
    for item in items:
        if type(item) == list:
            count += count_transactions(item)
        else:
            count += 1
    return count


def deepest_level(items):
    # Số cấp sâu nhất: list không có nhóm con là 1 cấp.
    deepest = 1
    for item in items:
        if type(item) == list:
            child_depth = deepest_level(item) + 1
            if child_depth > deepest:
                deepest = child_depth
    return deepest


def total_spending_loop(items):
    # Tính tổng không dùng đệ quy.
    total = 0
    stack = [items]

    while stack:
        current = stack.pop()
        for item in current:
            if type(item) == list:
                stack.append(item)
            else:
                total += item
    return total


if __name__ == "__main__":
    spending = [120000, [45000, 30000], 15000]
    print("Tổng chi tiêu:", total_spending(spending))
    print("Tổng chi tiêu (không dùng đệ quy):", total_spending_loop(spending))
    print("Số giao dịch:", count_transactions([120000, 45000, 15000]))
    print("Số cấp sâu nhất:", deepest_level([120000, [45000, [30000]]]))
    print("Tháng chưa có giao dịch:", total_spending([]))

    # Kiểm tra dữ liệu lồng 5.000 cấp
    deep = [1]
    for _ in range(4999):
        deep = [deep]
    print("Tổng chi tiêu 5.000 cấp:", total_spending_loop(deep))
