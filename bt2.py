express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# insert vào đầu, tất cả phần tử cũ bị đẩy sang phải
# sau bước này list sẽ là:
# ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]

express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")

# lúc đầu tưởng GE102-WRONG ở index 1
# nhưng sau khi insert thì nó bị dời sang index 2
# nếu dùng [1] là sửa nhầm GE101
express_orders[2] = "GE102-UPDATED"

# pop(3) là xóa theo vị trí, nhưng lúc này index có thể thay đổi
# dễ xóa nhầm, nên dùng remove cho chắc
# remove xóa theo giá trị
express_orders.remove("GE103-CANCEL")

# pop() không truyền index sẽ lấy phần tử cuối (GE104)
# nên trước đó code cũ lấy sai đơn
# ở đây cần lấy phần tử đầu tiên (đơn hỏa tốc)
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)