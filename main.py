"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng theo định dạng yêu cầu."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))


def main():
    """Vòng lặp menu; lỗi dữ liệu được thông báo và không làm dừng chương trình."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Nhiều ghế trống nhất")
            print("3. Theo tên phim")
            criterion = input("Chọn tiêu chí (1-3): ")
            try:
                show_rows(sort_shows(shows, criterion))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "2":
            code = input("Mã suất: ")
            seats_text = input("Số vé: ")
            try:
                booked_code, remaining = book(shows, code, seats_text)
                print("Đã đặt vé suất %s, còn %d ghế" % (booked_code, remaining))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            show_rows(still_open(shows))
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
