# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Bẫy và cách xử lý |
|---|---|---|---|
| Xem lịch theo tiêu chí | Chuỗi `1`, `2` hoặc `3` | Danh sách suất đã xếp theo tiêu chí tương ứng | Chuỗi rỗng, `0`, `4` hoặc chữ khác: `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`; lịch gốc không đổi |
| Đặt vé | Mã suất và số vé | `Đã đặt vé suất <mã>, còn <n> ghế` | Mã không phân biệt hoa thường; không tìm thấy thì `Không có suất <mã>`; 0 ghế thì `Suất <mã> đã hết vé`; số vé không phải số nguyên từ 1 đến ghế trống thì `Số vé phải từ 1 đến <ghế trống>` |
| Xem suất còn vé | Không có | Các suất có ghế trống, theo giờ tăng rồi phòng tăng | Suất đã về 0 ghế bị loại khỏi kết quả |
| Thoát | Chọn `4` | In `Tạm biệt!` và kết thúc vòng lặp | Lựa chọn menu khác `1` đến `4` in thông báo không hợp lệ, sau đó menu tiếp tục |

Các hàm nghiệp vụ chỉ nhận dữ liệu và trả kết quả hoặc phát sinh `ValueError`; việc nhập và in được thực hiện trong `main.py`.

## 2. Luồng chương trình

1. Tạo lịch mẫu bằng `make_shows()`.
2. Hiện menu chính và đọc lựa chọn.
3. Nếu chọn xem lịch, hiện menu tiêu chí, kiểm tra tiêu chí rồi gọi `sort_shows`; in list mới.
4. Nếu chọn đặt vé, đọc mã và số vé, gọi `book`; nếu hợp lệ thì cập nhật số ghế và in kết quả. Nếu sai thì in `Lỗi: ...` rồi quay lại menu.
5. Nếu chọn suất còn vé, lọc các suất có ghế lớn hơn 0, sau đó xếp theo tiêu chí 1 và in.
6. Nếu chọn thoát, in lời chào và dừng; lựa chọn menu sai thì báo lỗi và tiếp tục.

### Mã giả

```text
shows = make_shows()
while True:
    in_menu()
    choice = input()
    if choice == "1":
        in_menu_tieu_chi()
        criterion = input()
        try: print(sort_shows(shows, criterion))
        except ValueError: print("Lỗi: ...")
    elif choice == "2":
        code, seats = input()
        try: print(book(shows, code, seats))
        except ValueError: print("Lỗi: ...")
    elif choice == "3":
        print(still_open(shows))
    elif choice == "4":
        break
    else:
        print("Lựa chọn không hợp lệ...")
```

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Python so sánh tuple từ trái sang phải. Nó so sánh phần tử ở vị trí đầu tiên; nếu bằng nhau mới xét phần tử tiếp theo. Vì vậy thứ tự trong tuple thể hiện thứ tự ưu tiên của tiêu chí.

- Tiêu chí 1: `key=(giờ, phòng)` tương ứng `key=lambda show: (show[2], show[3])`. Giờ tăng dần, cùng giờ thì phòng tăng dần.
- Tiêu chí 2: `key=(-ghế_trống, giờ, phòng)` tương ứng `key=lambda show: (-show[4], show[2], show[3])`. Số ghế giảm dần nhờ đổi dấu; giờ và phòng vẫn tăng dần.
- Tiêu chí 3: `key=(tên_phim, giờ)` tương ứng `key=lambda show: (show[1], show[2])`. Tên phim A-Z, cùng phim thì giờ tăng dần.

Chạy tay tiêu chí 2 trên dữ liệu mẫu:

| Mã | Ghế trống | Giờ | Phòng | Khóa `(-ghế, giờ, phòng)` |
|---|---:|---|---:|---|
| S01 | 42 | 19:30 | 3 | `(-42, "19:30", 3)` |
| S02 | 120 | 09:15 | 1 | `(-120, "09:15", 1)` |
| S03 | 42 | 09:15 | 2 | `(-42, "09:15", 2)` |
| S04 | 0 | 21:50 | 1 | `(0, "21:50", 1)` |
| S05 | 80 | 14:00 | 2 | `(-80, "14:00", 2)` |
| S06 | 42 | 19:30 | 1 | `(-42, "19:30", 1)` |

Thứ tự tăng của các khóa là S02, S05, S03, S06, S01, S04. Với nhóm cùng 42 ghế, giờ `09:15` của S03 đứng trước `19:30`; hai suất `19:30` tiếp tục so phòng nên S06 (P1) đứng trước S01 (P3). Kết quả cuối: **S02, S05, S03, S06, S01, S04**.

## 4. Vì sao `reverse=True` sai

Nếu dùng khóa `(ghế_trống, giờ, phòng)` và `reverse=True`, Python đảo chiều so sánh của cả tuple. Trong nhóm 42 ghế, kết quả sẽ là giờ muộn trước: **S01 (19:30, P3), S06 (19:30, P1), S03 (09:15, P2)**. Điều này sai vì yêu cầu giờ tăng và phòng tăng. Đổi dấu riêng số ghế trong khóa `(-ghế_trống, giờ, phòng)` giúp chỉ đảo chiều tiêu chí ghế trống.

## 5. Big-O, `sorted` và `list.sort()`

`sort_shows` tạo khóa cho từng suất và sắp xếp `n` suất bằng Timsort. Thời gian trung bình và xấu nhất là **O(n log n)**; trường hợp dữ liệu đã có thứ tự phù hợp có thể gần **O(n)**. List kết quả mới cần thêm **O(n)** bộ nhớ.

`sorted(iterable, key=...)` không sửa iterable ban đầu và trả về một list mới. Ngược lại, `list.sort(key=...)` sắp xếp trực tiếp list hiện có (in-place) và trả về `None`. Bài này cần giữ nguyên lịch gốc nên dùng `sorted` đúng một lần trong mỗi lần gọi `sort_shows`, không dùng `sort()` hoặc `reverse=True`.
