
def make_hall(rows, cols):
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    hall = make_hall(5, 10)

    hall[0][2] = "X"
    hall[0][3] = "X"
    hall[2][4] = "X"
    hall[2][5] = "X"
    hall[2][6] = "X"
    hall[4][0] = "X"

    return hall


def parse_seat(seat, rows, cols):
    seat = seat.strip().upper()

    if len(seat) < 2 or not seat[0].isalpha() or not seat[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")

    row = ord(seat[0]) - ord("A")
    col = int(seat[1:]) - 1

    if row < 0 or row >= rows or col < 0 or col >= cols:
        raise IndexError("Ghế ngoài phòng chiếu")

    return row, col


def book(hall, seat):
    row, col = parse_seat(seat, len(hall), len(hall[0]))

    if hall[row][col] == "X":
        raise ValueError(f"Ghế {seat.upper()} đã có người đặt")

    hall[row][col] = "X"


def cancel(hall, seat):
    row, col = parse_seat(seat, len(hall), len(hall[0]))

    if hall[row][col] == ".":
        raise ValueError(f"Ghế {seat.upper()} chưa được đặt")

    hall[row][col] = "."


def free_count(hall):
    return sum(row.count(".") for row in hall)


def find_block(hall, k):
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    for row_index, row in enumerate(hall):
        count = 0

        for col_index, seat in enumerate(row):
            if seat == ".":
                count += 1
                if count == k:
                    start = col_index - k + 1
                    first = f"{chr(65 + row_index)}{start + 1}"
                    last = f"{chr(65 + row_index)}{col_index + 1}"
                    return first, last
            else:
                count = 0

    return None
