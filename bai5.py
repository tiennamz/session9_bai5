order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

menu = '''
===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình
'''

while True:
    print(menu)
    choice = input("Nhập lựa chọn của bạn (1-5): ")
    
    if choice.isdigit():
        choice = int(choice)
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:
        case 1: 
            if order_list ==[]:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")
                for index, value in enumerate(order_list, start=1):
                    print(f"{index}. {value}")
        
        case 2:
            order_id = input("Nhập mã đơn hàng cần gán tài xế: ").strip().upper()
            is_found = False
            
            for i, order in enumerate(order_list):
                if order.startswith(order_id + " -"):
                    is_found = True
                    status = order.split(" - ")[1]
                    
                    if status == "PENDING":
                        order_list[i] = f"{order_id} - ASSIGNED"
                        print(f"Đã gán tài xế thành công cho đơn hàng {order_id}.")
                    else:
                        print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                    break
            
            if is_found == False:
                print("Không tìm thấy mã đơn hàng.")

        case 3:
            order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()
            is_found = False
            
            for i, order in enumerate(order_list):
                if order.startswith(order_id + " -"):
                    is_found = True
                    status = order.split(" - ")[1]
                    
                    if status == "ASSIGNED":
                        order_list[i] = f"{order_id} - DELIVERING"
                        print(f"Đơn hàng {order_id} đã được cập nhật thành DELIVERING.")
                    elif status == "DELIVERING":
                        order_list[i] = f"{order_id} - COMPLETED"
                        print(f"Đơn hàng {order_id} đã được cập nhật thành COMPLETED.")
                    elif status == "PENDING":
                        print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                    elif status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
                    elif status == "CANCELLED":
                        print("Đơn hàng đã bị hủy, không thể cập nhật.")
                    break
            
            if is_found == False:
                print("Không tìm thấy mã đơn hàng.")

        case 4:
            order_id = input("Nhập mã đơn hàng cần hủy: ").strip().upper()
            is_found = False
            
            for i, order in enumerate(order_list):
                if order.startswith(order_id + " -"):
                    is_found = True
                    status = order.split(" - ")[1]
                    
                    if status in ["PENDING", "ASSIGNED"]:
                        order_list[i] = f"{order_id} - CANCELLED"
                        print(f"Đã hủy đơn hàng {order_id} thành công.")
                    elif status == "DELIVERING":
                        print("Đơn hàng đang được giao, không thể hủy.")
                    elif status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể hủy.")
                    elif status == "CANCELLED":
                        print("Đơn hàng đã được hủy trước đó.")
                    break
            
            if is_found == False:
                print("Không tìm thấy mã đơn hàng.")
        
        case 5:
            print("Thoát chương trình")
            break
        
        case _: 
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")