"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for i, s in enumerate(rows, 1):
        print(f"{i}. {format_staff(s)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    print("Chọn cách xem:")
    choice = input().strip()
    
    if choice == "1":
        print_rows(staff)
    elif choice == "2":
        ranked = ranking(staff)
        print_rows(ranked)
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    print("Chọn thao tác:")
    choice = input().strip()
    
    if choice == "1":
        print("Mã nhân viên:")
        code = input()
        print("Doanh số thêm (triệu):")
        amount = input()
        
        try:
            updated = add_sales(staff, code, amount)
            print(f"Đã cập nhật: {format_staff(updated)}")
        except ValueError as e:
            print(f"Lỗi: {e}")
    elif choice == "2":
        print("Mã nhân viên:")
        code = input()
        
        try:
            removed = remove_staff(staff, code)
            print(f"Đã xóa {removed[0]} - {removed[1]}. Còn {len(staff)} nhân viên.")
        except ValueError as e:
            print(f"Lỗi: {e}")
    else:
        print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    print("Chọn thống kê:")
    choice = input().strip()
    
    if choice == "1":
        print("Ngưỡng KPI (triệu):")
        threshold = input()
        
        try:
            count = count_kpi(staff, threshold)
            print(f"Đạt KPI {threshold.strip()} triệu: {count}/{len(staff)} nhân viên.")
        except ValueError as e:
            print(f"Lỗi: {e}")
    elif choice == "2":
        avg = average_sales(staff)
        # Format: 1 chữ số thập phân, dấu phẩy
        formatted = f"{avg:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
        print(f"Doanh số trung bình: {formatted} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()
    
    while True:
        show_menu()
        print("Chọn chức năng (1-5):")
        choice = input().strip()
        
        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            if not staff:
                print(EMPTY)
            else:
                best, worst = best_and_worst(staff)
                print(f"Cao nhất: {format_staff(best)}")
                print(f"Thấp nhất: {format_staff(worst)}")
        elif choice == "4":
            stats_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
