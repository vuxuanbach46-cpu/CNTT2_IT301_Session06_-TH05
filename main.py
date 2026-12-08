"""Chương trình menu dòng lệnh sao kê MB Bank."""

from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

# Các kích thước dùng để đo hiệu năng.
SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def show_statement(txs, k):
    """Hiển thị k giao dịch mới nhất trước."""

    # Lấy danh sách giao dịch mới nhất.
    transactions = latest_first(txs, k)

    # In từng giao dịch theo đúng định dạng đề bài.
    for tx in transactions:
        code, content, amount = tx

        print(f"{code} | {content} | {money(amount)}")


def handle_view(txs):
    """Xử lý chức năng xem sao kê."""

    try:
        k = int(input("Số giao dịch: ").strip())

        # Số lượng giao dịch phải là số nguyên dương.
        if k <= 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return

        show_statement(txs, k)

    except ValueError:
        print("Lỗi: Số giao dịch phải là số nguyên dương")


def handle_add(txs):
    """Xử lý chức năng ghi giao dịch."""

    content = input("Nội dung: ")
    amount_text = input("Số tiền (âm là tiền ra): ")

    try:
        # Gọi hàm nghiệp vụ để kiểm tra và thêm giao dịch.
        tx = add_tx(txs, content, amount_text)

        print(f"Đã ghi {tx[0]}: {money(tx[2])}.")

    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_capacity():
    """Xử lý chức năng quan sát dung lượng list."""

    try:
        n = int(input("Số phần tử (1-100): ").strip())

        # Chỉ chấp nhận n trong khoảng từ 1 đến 100.
        if not 1 <= n <= 100:
            print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
            return

        # Lấy các mốc dung lượng thay đổi.
        steps = capacity_steps(n)

        print("số phần tử | getsizeof (byte)")

        for count, size in steps:
            print(f"{count} | {size}")

    except ValueError:
        print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")


def handle_benchmark():
    """Xử lý chức năng đo hiệu năng hai thuật toán."""

    print("n | insert(0) (ms) | đọc từ cuối (ms)")

    # number=1 để mỗi kích thước chỉ đo một lần,
    # tránh mất quá nhiều thời gian vì bản cũ có độ phức tạp O(n²).
    rows = benchmark(SIZES, number=1)

    for n, slow_ms, fast_ms in rows:
        print(f"{n} | {slow_ms:.2f} | {fast_ms:.2f}")


def main():
    """Vòng lặp menu chính của chương trình."""

    # Khởi tạo lịch sử giao dịch mẫu.
    txs = make_txs()

    # Lặp liên tục cho đến khi người dùng chọn thoát.
    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view(txs)

        elif choice == "2":
            handle_add(txs)

        elif choice == "3":
            handle_capacity()

        elif choice == "4":
            handle_benchmark()

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
