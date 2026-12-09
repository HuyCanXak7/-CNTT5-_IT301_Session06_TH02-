
from ghe_cgv import (
    make_sample_hall,
    book,
    cancel,
    free_count,
    find_block,
    parse_seat
)


def render(hall):
    print("\n".join(
        f"{chr(65 + i)}  " + " ".join(row)
        for i, row in enumerate(hall)
    ))
    print("   ======MÀN HÌNH======")


def main():
    hall = make_sample_hall()
    rows = len(hall)
    cols = len(hall[0])

    while True:
        print("\n===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
        print("1. Xem sơ đồ ghế")
        print("2. Đặt ghế")
        print("3. Hủy ghế")
        print("4. Tìm ghế ngồi cùng nhau")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            render(hall)
            print(f"Còn trống {free_count(hall)}/{rows * cols} ghế")

        elif choice == "2":
            seat = input("Ghế (ví dụ C5): ")
            try:
                book(hall, seat)
                print(f"Đã đặt ghế {seat.strip().upper()}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except IndexError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            seat = input("Ghế (ví dụ C5): ")
            try:
                cancel(hall, seat)
                print(f"Đã hủy ghế {seat.strip().upper()}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except IndexError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                k = int(input("Số người: "))
                result = find_block(hall, k)

                if result:
                    print(f"Gợi ý: {result[0]} đến {result[1]}")
                else:
                    print("Không còn đủ ghế liền nhau.")
            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")

        elif choice == "5":
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
