"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Chuẩn hóa và kiểm tra tiêu chí 1, 2 hoặc 3."""
    criterion = str(text).strip()
    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return criterion


def sort_shows(shows, criterion):
    """Trả list mới theo tiêu chí; không thay đổi thứ tự trong lịch gốc."""
    criterion = check_criterion(criterion)
    if criterion == "1":
        # Giờ tăng dần, nếu trùng giờ thì phòng tăng dần.
        return sorted(shows, key=lambda show: (show[2], show[3]))
    if criterion == "2":
        # Đổi dấu số ghế để giảm dần, các tiêu chí phụ vẫn tăng dần.
        return sorted(shows, key=lambda show: (-show[4], show[2], show[3]))
    # Tên phim A-Z, nếu trùng phim thì giờ tăng dần.
    return sorted(shows, key=lambda show: (show[1], show[2]))


def find_show(shows, code):
    """Tìm suất theo mã không phân biệt hoa thường."""
    normalized_code = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == normalized_code:
            return show
    raise ValueError("Không có suất " + normalized_code)


def book(shows, code, seats_text):
    """Đặt vé hợp lệ, cập nhật số ghế và trả về (mã suất, ghế còn lại)."""
    show = find_show(shows, code)
    normalized_code = show[0]
    if show[4] <= 0:
        raise ValueError("Suất " + normalized_code + " đã hết vé")
    try:
        number_of_seats = int(str(seats_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số vé phải từ 1 đến " + str(show[4]))
    if number_of_seats < 1 or number_of_seats > show[4]:
        raise ValueError("Số vé phải từ 1 đến " + str(show[4]))
    show[4] -= number_of_seats
    return normalized_code, show[4]


def still_open(shows):
    """Trả list mới gồm suất còn ghế, xếp theo giờ tăng và phòng tăng."""
    available_shows = [show for show in shows if show[4] > 0]
    return sort_shows(available_shows, "1")
