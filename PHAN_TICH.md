
# PHÂN TÍCH BÀI 2 - HỆ THỐNG SƠ ĐỒ GHẾ CGV

## 1. Input / Output

- make_hall(rows, cols):
  Input: Số hàng và số ghế.
  Output: Danh sách hai chiều, mỗi hàng là một list riêng.

- parse_seat(seat, rows, cols):
  Input: Tên ghế như C5.
  Output: Chỉ số hàng và cột.
  Lỗi: Tên ghế sai hoặc ghế ngoài phòng.

- book(hall, seat):
  Input: Sơ đồ và tên ghế.
  Output: Đổi ghế trống thành X.
  Lỗi: Ghế đã được đặt.

- cancel(hall, seat):
  Input: Sơ đồ và tên ghế.
  Output: Đổi X thành dấu chấm.
  Lỗi: Ghế chưa được đặt.

- free_count(hall):
  Input: Sơ đồ ghế.
  Output: Tổng số ghế trống.

- find_block(hall, k):
  Input: Số người từ 1 đến 10.
  Output: Khối ghế liền nhau đầu tiên.
  Lỗi: Số người không hợp lệ hoặc không đủ ghế.

## 2. Các trường hợp kiểm thử

- Đặt ghế A5 thành công.
- Đặt trùng ghế A3.
- Hủy ghế A3 thành công.
- Hủy ghế A5 khi đang trống.
- Nhập tên ghế sai: 5B, CC5, chuỗi rỗng.
- Nhập ghế ngoài phòng: F1, A11, A0.
- Tìm khối 3 ghế liền nhau.
- Tìm khối 10 ghế liền nhau.
- Không đủ ghế liền nhau.
- Nhập số người ngoài phạm vi 1-10.
- Nhập lựa chọn menu không hợp lệ.

## 3. Luồng chương trình

1. Tạo phòng chiếu 5 hàng, 10 ghế.
2. Hiển thị menu.
3. Nhận lựa chọn người dùng.
4. Thực hiện chức năng tương ứng.
5. Nếu có lỗi, hiển thị thông báo và tiếp tục chương trình.
6. Chọn 5 để thoát.

## 4. Sơ đồ tham chiếu

Cách tạo sai:

a = [["."] * 3] * 2

Hai hàng cùng tham chiếu một list.

Cách tạo đúng:

a = [["." for _ in range(3)] for _ in range(2)]

Mỗi hàng là một list riêng biệt.

Kiểm chứng:

a = [["."] * 3] * 2
print(a[0] is a[1])  # True

b = [["." for _ in range(3)] for _ in range(2)]
print(b[0] is b[1])  # False

## 5. Công thức chuyển đổi ghế

Ví dụ C5:

- Chỉ số hàng = ord("C") - ord("A") = 2
- Chỉ số cột = 5 - 1 = 4

Truy cập: hall[2][4].

## 6. Độ phức tạp Big-O

Gọi R là số hàng, C là số ghế mỗi hàng.

- make_hall: O(R × C).
- parse_seat: O(1).
- book: O(1).
- cancel: O(1).
- free_count: O(R × C).
- find_block: O(R × C).

Kết luận: Các thao tác đặt, hủy ghế và truy cập ghế có thời gian thực hiện nhanh. Việc đếm ghế trống và tìm khối ghế cần duyệt toàn bộ hoặc một phần sơ đồ.
