from datetime import datetime


def evaluate_flex_time(atent):
    format_time = "%H:%M"

    limit_time = datetime.strptime("10:00", format_time)
    for attend in atent:
        # ấy thời gian = get
        time_data = attend.get("times")
        if time_data and len(time_data) == 2 and time_data[0] and time_data[1]:
            check_in = datetime.strptime(time_data[0], format_time)
            check_out = datetime.strptime(time_data[1], format_time)

            # value
            if check_in > limit_time:
                print(f"{attend['id']} - Vi phạm : Đến muộn quá 90 phút.")
            else:
                time_work = check_out - check_in
                # second trả về số giây
                if time_work.seconds < 32400:
                    print(
                        f"{attend['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
                else:
                    print(f"{attend['id']} - Hợp lệ: Hoàn thành ca làm việc.")
