# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng (menu phụ) | staff (list) | 1. Theo thứ tự: in bảng gốc có STT / 2. Xếp hạng: in bảng sắp xếp giảm dần doanh số, bằng nhau giữ thứ tự bảng gốc | `Lựa chọn không hợp lệ.` (menu phụ) / `Chưa có nhân viên nào.` (bảng rỗng) |
| 2. Cập nhật nhân viên (menu phụ) | code, amount (str từ input) | 1. Cộng doanh số: `Đã cập nhật: mã | tên | doanh số mới triệu` / 2. Xóa: `Đã xóa mã - tên. Còn n nhân viên.` | `Lỗi: Không có nhân viên <MÃ>` / `Lỗi: Doanh số phải là số nguyên dương` / `Lựa chọn không hợp lệ.` (menu phụ) |
| 3. Cao nhất và thấp nhất | staff (list) | `Cao nhất: mã | tên | doanh số triệu` / `Thấp nhất: mã | tên | doanh số triệu` (bằng nhau lấy người đứng trước) | `Chưa có nhân viên nào.` (bảng rỗng) |
| 4. Thống kê (menu phụ) | threshold_text (str từ input) | 1. KPI: `Đạt KPI <ngưỡng> triệu: x/y nhân viên.` / 2. TB: `Doanh số trung bình: <số có dấu phẩy> triệu.` | `Lỗi: Ngưỡng KPI phải là số nguyên dương` / `Chưa có nhân viên nào.` (bảng rỗng) / `Lựa chọn không hợp lệ.` (menu phụ) |
| Menu chính | choice (str từ input) | Gọi chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
MAIN:
1. staff = make_staff()
2. Lặp vô hạn:
   a. show_menu()
   b. print "Chọn chức năng (1-5):"
   c. choice = input().strip()
   d. Nếu choice=="1": view_menu(staff)
      Nếu choice=="2": update_menu(staff)
      Nếu choice=="3": 
            nếu staff rỗng: in "Chưa có nhân viên nào."
            ngược lại: best, worst = best_and_worst(staff); in 2 dòng
      Nếu choice=="4": stats_menu(staff)
      Nếu choice=="5": in "Đã chốt bảng doanh số. Tạm biệt!"; break
      Ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

VIEW_MENU(staff):
1. Nếu staff rỗng: in "Chưa có nhân viên nào."; return
2. In menu phụ: "1. Theo thứ tự trong bảng  2. Xếp hạng doanh số" / "Chọn cách xem:"
3. choice = input().strip()
4. Nếu "1": print_rows(staff)
   Nếu "2": ranked = ranking(staff); print_rows(ranked)
   Khác: in "Lựa chọn không hợp lệ."

UPDATE_MENU(staff):
1. In menu phụ: "1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc" / "Chọn thao tác:"
2. choice = input().strip()
3. Nếu "1": 
      hỏi "Mã nhân viên:" → code
      hỏi "Doanh số thêm (triệu):" → amount
      try: updated = add_sales(staff, code, amount); in f"Đã cập nhật: {format_staff(updated)}"
      except ValueError as e: in f"Lỗi: {e}"
   Nếu "2":
      hỏi "Mã nhân viên:" → code
      try: removed = remove_staff(staff, code); in f"Đã xóa {removed[0]} - {removed[1]}. Còn {len(staff)} nhân viên."
      except ValueError as e: in f"Lỗi: {e}"
   Khác: in "Lựa chọn không hợp lệ."

STATS_MENU(staff):
1. Nếu staff rỗng: in "Chưa có nhân viên nào."; return
2. In menu phụ: "1. Số nhân viên đạt KPI  2. Doanh số trung bình" / "Chọn thống kê:"
3. choice = input().strip()
4. Nếu "1": 
      hỏi "Ngưỡng KPI (triệu):" → threshold
      try: count = count_kpi(staff, threshold); in f"Đạt KPI {threshold.strip()} triệu: {count}/{len(staff)} nhân viên."
      except ValueError as e: in f"Lỗi: {e}"
   Nếu "2": 
      avg = average_sales(staff); format 1 chữ số thập phân, dấu phẩy; in f"Doanh số trung bình: {formatted} triệu."
   Khác: in "Lựa chọn không hợp lệ."
```

## 3. Xếp hạng: sort() hay sorted()

**Yêu cầu:** Xếp hạng doanh số giảm dần, bằng nhau giữ thứ tự trong bảng (stable sort), **không làm đổi thứ tự của staff gốc**.

**So sánh:**

| Tiêu chí | `list.sort()` | `sorted()` |
|---|---|---|
| Thay đổi list gốc | **Có** (in-place) | **Không** (trả về list mới) |
| Bộ nhớ phụ | O(1) (chỉ dùng thêm stack/heap cho thuật toán sort) | O(n) (tạo list mới chứa n phần tử) |
| Stable sort | Có (Python Timsort stable) | Có (Python Timsort stable) |

**Lựa chọn:** Dùng `sorted()` hoặc copy rồi `sort()`. 

Trong bài làm, tôi dùng cách: tạo list `indexed = [(i, s) for i, s in enumerate(staff)]`, rồi `indexed.sort(key=lambda x: (-x[1][2], x[0]))`, cuối cùng lấy `[s for i, s in indexed]`.

- **Lý do:** Cần giữ thứ tự gốc khi doanh số bằng nhau → dùng key `(-doanh_số, index_gốc)`. 
- `sort()` trên `indexed` là in-place nhưng `indexed` là list mới (O(n) bộ nhớ phụ), không ảnh hưởng đến `staff` gốc.
- Cách này đơn giản, rõ ràng, tận dụng stable sort của Python: khi key thứ nhất (-doanh_số) bằng nhau, key thứ hai (index_gốc) quyết định, người nào index nhỏ hơn (đứng trước trong bảng) sẽ đứng trước.

**Kết luận:** Cả `sort()` và `sorted()` đều được miễn là không đổi `staff` gốc. Tôi chọn tạo list phụ `indexed` rồi `sort()` vì code gọn, dễ hiểu, vẫn O(n log n) thời gian, O(n) bộ nhớ phụ.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| **Một lượt duyệt** | **O(n)** - duyệt 1 lần qua n nhân viên | **O(1)** - chỉ 2 biến `best`, `worst` |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) - sort toàn bộ | O(n) - list đã sắp xếp (hoặc O(1) nếu sort in-place nhưng thay đổi bảng gốc) |

**Chi tiết cách một lượt duyệt:**
- Khởi tạo `best = staff[0]`, `worst = staff[0]`
- Duyệt từ `staff[1:]`:
  - Nếu `s[2] > best[2]`: `best = s` (chỉ cập nhật khi **lớn hơn chặt**, bằng nhau giữ người trước)
  - Nếu `s[2] < worst[2]`: `worst = s` (chỉ cập nhật khi **nhỏ hơn chặt**, bằng nhau giữ người trước)
- Trả về `(best, worst)`

**Ưu điểm:** Tốc độ nhanh nhất có thể (O(n)), bộ nhớ tối thiểu (O(1)), phù hợp với "hàng trăm nghìn nhân viên" như đề bài. Không dùng `max()`, `min()`, `sort()` như yêu cầu kiểm tra.
