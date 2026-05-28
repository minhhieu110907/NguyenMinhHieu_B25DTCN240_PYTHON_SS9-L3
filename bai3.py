order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = int(input(f"""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
Nhập vào lựa chọn của bạn:
"""))
    if choice == 1:
        print("Danh sách đơn hàng hiện tại:")
        for i,order in enumerate(order_list, start = 1):
            print(f"{i}: {order}")

    if choice == 2:
        order_code = input("Nhập mã đơn hàng: ").strip().upper()

        if order_code == "":
            print("Mã đơn không được để trống!")
            continue

        order_list.append(order_code)


    if choice == 3:
        order_need_to_delete = input("Nhập mã đơn hàng cần xoá: ").strip().upper()

        if order_need_to_delete == "":
            print("Mã đơn không được để trống!")
            continue
        
        if order_need_to_delete in order_list:
            order_list.remove(order_need_to_delete)
            print("Xóa đơn hàng thành công!")
        else: 
            print(" Không tìm thấy mã đơn hàng cần xóa")
    if choice == 4:
        print("Thoát chương trình.")
        break

    if choice not in [1,2,3,4]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")