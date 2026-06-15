from tabulate import tabulate


def display_records(atendances):
    table = []
    for atend in atendances:
        check_in = atend['times'][0]

        # Kiểm tra xem có giờ check-out chưa
        if len(atend['times']) < 2 or not atend['times'][1]:
            check_out = 'Đang làm việc'
        else:
            check_out = atend['times'][1]

        atend_list = [atend['id'], atend['name'], check_in, check_out]
        table.append(atend_list)
    print("--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table))
