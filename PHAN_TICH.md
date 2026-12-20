# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tạo đơn | Số điện thoại (str), dòng thuốc (str) | `Đã tạo đơn DT0004.` | Bẫy 1: `Lỗi: Thuốc lặp trong đơn: PARA` (PARA, para coi là một). Bẫy 2: `Lỗi: Dòng thuốc sai dạng: <phần sai>` (thiếu x, số lượng 0 hoặc 11, mã quá ngắn, ký tự lạ, dòng rỗng giữa hai dấu phẩy). Số điện thoại sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Bẫy 3: đơn lỗi không lấy mã, đơn kế tiếp vẫn là số liền sau |
| 2. Tra cứu, mục 1 | Số điện thoại (str), chọn 1 | `Các đơn: DT0001, DT0003` | Bẫy 4: `Lỗi: Khách <số> chưa có đơn` |
| 2. Tra cứu, mục 2 | Số điện thoại (str), chọn 2 | `Mua nhiều nhất: VITC (4)` | Bẫy 4: `Lỗi: Khách <số> chưa có đơn`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 3. Hủy đơn | Mã đơn (str, không phân biệt hoa thường) | `Đã hủy đơn của khách 0912345678.` | Bẫy 4: `Lỗi: Không có đơn <MÃ>` (mã không tồn tại hoặc đã hủy) |
| 4. Thoát | Không | `Đang lưu 3 đơn. Tạm biệt!` | Chọn menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

```
book = make_book()
lặp mãi:
    in menu, đọc lựa chọn
    1: đọc số điện thoại, dòng thuốc
       phone = chuẩn hóa và kiểm tra số điện thoại   (sai thì báo lỗi)
       items = parse_items(dòng thuốc)              (sai thì báo lỗi)
       mã đơn = "DT%04d" % next; next += 1          (chỉ chạy khi hai bước trên đạt)
       orders[mã] = (phone, items); by_phone[phone].append(mã)
    2: đọc số điện thoại, đọc lựa chọn phụ
       1: in by_phone[phone]        (không có khách thì báo lỗi)
       2: cộng số lượng từng thuốc qua các đơn của khách, lấy thuốc nhiều nhất (bằng nhau lấy thuốc đến trước)
       khác: Lựa chọn không hợp lệ.
    3: đọc mã đơn, chuẩn hóa chữ hoa
       không có trong orders thì báo lỗi
       xóa khỏi orders, xóa mã khỏi by_phone[phone]; list rỗng thì xóa khóa phone
    4: in số đơn còn lại, thoát
    khác: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.
Mọi lỗi nghiệp vụ (ValueError) được bắt, in "Lỗi: ..." rồi quay lại menu.
```

## 3. Hai dict sau từng thao tác

Viết tắt: `P` = số điện thoại. A = 0912345678, B = 0987654321.

| Thao tác | orders | by_phone |
|---|---|---|
| `make_book()` | DT0001: (A, PARA 2, VITC 1); DT0002: (B, AMOX 1); DT0003: (A, VITC 3); next = 4 | A: [DT0001, DT0003]; B: [DT0002] |
| Tra A, mục 1 | không đổi | không đổi |
| Tra A, mục 2 | không đổi | không đổi |
| Tạo đơn B `PARA x1, VITC x2, para x3` (lỗi lặp) | không đổi, next = 4 | không đổi |
| Tạo đơn B `AMOX 2` (lỗi sai dạng) | không đổi, next = 4 | không đổi |
| Tạo đơn B `AMOX x2` | thêm DT0004: (B, AMOX 2); next = 5 | B: [DT0002, DT0004] |
| Tra 0900000000 (chưa có đơn) | không đổi | không đổi |
| Hủy DT0001 | bỏ DT0001 | A: [DT0003] |
| Hủy DT0009 (không có) | không đổi | không đổi |
| Hủy nốt DT0003 (nếu có) | bỏ DT0003 | xóa khóa A; tra A báo chưa có đơn |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

**Vì sao tạo mã sau khi kiểm tra xong:** nếu lấy mã trước rồi mới kiểm tra, đơn lỗi vẫn làm `next` tăng và mã đơn bị nhảy (DT0004 rồi DT0006). Kiểm tra số điện thoại và dòng thuốc xong mới lấy `next` thì đơn lỗi không để lại dấu vết nào, mã luôn liên tục.

**Big-O:** gọi N là tổng số đơn của chuỗi, k là số đơn của một khách.

| Cách làm | Tra đơn của một khách | 3.000 lần tra với N = 30.000 |
|---|---|---|
| List toàn bộ đơn, duyệt hết | O(N) | khoảng 9 × 10^7 phép so sánh |
| Dict `by_phone` (số điện thoại là khóa) | O(1) tìm khóa, O(k) chép list kết quả | khoảng 3.000 × 10 = 3 × 10^4 phép |

Tra theo dict chỉ chạm tới đơn của đúng khách đó, không phụ thuộc N. Kiểm tra thuốc lặp bằng set cũng chỉ O(1) mỗi lần tra.
