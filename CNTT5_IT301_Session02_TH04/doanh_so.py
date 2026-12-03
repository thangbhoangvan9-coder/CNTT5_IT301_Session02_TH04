"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    target = code.strip().upper()
    for s in staff:
        if s[0].upper() == target:
            return s
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    # Tìm nhân viên
    target = code.strip().upper()
    found = None
    for s in staff:
        if s[0].upper() == target:
            found = s
            break
    
    if found is None:
        raise ValueError(f"Không có nhân viên {target}")
    
    # Parse doanh số
    try:
        amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    except ValueError:
        raise ValueError("Doanh số phải là số nguyên dương")
    
    # Cộng doanh số
    found[2] += amount
    return found


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa; không có báo ValueError("Không có nhân viên <MÃ>")."""
    target = code.strip().upper()
    for i, s in enumerate(staff):
        if s[0].upper() == target:
            return staff.pop(i)
    raise ValueError(f"Không có nhân viên {target}")


def ranking(staff):
    """List mới xếp doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không làm đổi thứ tự của staff."""
    # Tạo list chứa (index_original, staff) để giữ thứ tự gốc khi bằng nhau
    # Sắp xếp theo (-doanh_số, index_original) để giảm dần theo doanh số, tăng dần theo index gốc
    indexed = [(i, s) for i, s in enumerate(staff)]
    indexed.sort(key=lambda x: (-x[1][2], x[0]))
    return [s for i, s in indexed]


def best_and_worst(staff):
    """(nhân viên doanh số cao nhất, thấp nhất) tìm trong MỘT lượt duyệt, không sắp xếp; bằng nhau lấy người đứng trước.
    Bảng rỗng trả (None, None)."""
    if not staff:
        return (None, None)
    
    best = staff[0]
    worst = staff[0]
    
    for s in staff[1:]:
        # Cao nhất: doanh số lớn hơn (bằng nhau giữ người trước -> chỉ cập nhật khi >)
        if s[2] > best[2]:
            best = s
        # Thấp nhất: doanh số nhỏ hơn (bằng nhau giữ người trước -> chỉ cập nhật khi <)
        if s[2] < worst[2]:
            worst = s
    
    return (best, worst)


def count_kpi(staff, threshold_text):
    """Số nhân viên có doanh số >= ngưỡng; ngưỡng sai báo ValueError("Ngưỡng KPI phải là số nguyên dương")."""
    try:
        threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    except ValueError:
        raise ValueError("Ngưỡng KPI phải là số nguyên dương")
    
    count = 0
    for s in staff:
        if s[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    """Doanh số trung bình (số thực) hoặc None khi bảng rỗng."""
    if not staff:
        return None
    total = sum(s[2] for s in staff)
    return total / len(staff)
