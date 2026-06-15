from tabulate import tabulate

# case 2:


def clock_in(atent):
    create_id = input("Nhập id mới : ").strip().upper()

    for check in atent:
        if create_id == check['id']:
            print("Bị trùng id. ")
            return

    create_name = input('Nhập tên nhân viên : ').strip()
    create_time_start = input("Nhập giờ vào:  ")

    create_list = {
        "id": create_id,
        "name": create_name,
        "times": (create_time_start, None)
    }
    atent.append(create_list)
    print(f"Thành công: Đã ghi nhận {create_id} chấm công vào lúc ")


# case 3:
def clock_out(atent):
    create_id = input("Nhập mã nhân viên cần sửa: ").strip().upper()

    for attend in atent:
        if create_id == attend['id']:
            create_name = input("Nhập tên cần sửa lại: ").strip().title()
            create_time_start = input("Nhập giờ bắt đầu: ")
            create_time_end = input("Nhập giờ kết thúc: ")

            attend['name'] = (create_name)
            attend['times'] = (create_time_start, create_time_end)
            print(f"Cật nhật thành công sinh viên : {create_name}")
            return

    print("Không thấy ID cần tìm")
