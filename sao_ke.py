"""Nghiệp vụ sao kê tài khoản trên ứng dụng MB Bank.

Lịch sử giao dịch lưu theo thứ tự cũ trước, mới sau.
Mỗi giao dịch có dạng [mã, nội dung, số tiền].
Sao kê hiển thị giao dịch mới nhất trước.
"""

import sys
import timeit

SAMPLE = [
    ["MB001", "Lương tháng 10", 15000000],
    ["MB002", "Tiền điện", -650000],
    ["MB003", "Chuyển khoản cho mẹ", -2000000],
    ["MB004", "Hoàn tiền Shopee", 120000],
    ["MB005", "Tiền nhà", -4500000],
]


def make_txs():
    """Trả về bản sao lịch sử giao dịch mẫu."""
    return [t[:] for t in SAMPLE]


def make_big_txs(n):
    """Tạo n giao dịch giả lập để kiểm tra hiệu năng."""
    return [[f"MB{k + 1:06d}", "Giao dịch", (k % 7 - 3) * 10000] for k in range(n)]


def money(amount):
    """Định dạng số tiền, ví dụ -650000 thành -650.000đ."""
    return ("+" if amount > 0 else "-") + f"{abs(amount):,}".replace(",", ".") + "đ"


def statement_slow(txs):
    """Bản cũ: dùng insert(0) để đưa từng giao dịch lên đầu."""
    result = []

    for tx in txs:
        result.insert(0, tx)

    return result


def add_tx(txs, content, amount_text):
    content = content.strip()

    if not content:
        raise ValueError("Nội dung không được để trống")

    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")

    if amount == 0:
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")

    tx_code = f"MB{len(txs) + 1:03d}"

    new_tx = [tx_code, content, amount]
    txs.append(new_tx)

    return new_tx


def latest_first(txs, k):
    result = []

    count = min(k, len(txs))

    start = len(txs) - 1

    for i in range(count):
        result.append(txs[start - i])

    return result


def capacity_steps(n):
    """Ghi nhận các mốc thay đổi dung lượng bộ nhớ của list."""

    data = []

    previous_size = sys.getsizeof(data)
    result = [(0, previous_size)]
    for i in range(n):
        data.append(0)

        # Đo dung lượng hiện tại sau mỗi lần append.
        current_size = sys.getsizeof(data)

        # Chỉ ghi nhận khi dung lượng bộ nhớ thay đổi.
        if current_size != previous_size:
            result.append((len(data), current_size))

            previous_size = current_size

    return result


def benchmark(sizes, number=3):
    """Đo thời gian chạy của thuật toán cũ và thuật toán mới.

    Trả về danh sách:
    (n, thời gian bản cũ tính bằng ms, thời gian bản mới tính bằng ms).
    """

    results = []

    for n in sizes:
        # Tạo dữ liệu thử nghiệm.
        txs = make_big_txs(n)

        # Đo thời gian chạy statement_slow.
        slow_time = timeit.timeit(lambda: statement_slow(txs), number=number)

        # Đo thời gian chạy latest_first.
        fast_time = timeit.timeit(lambda: latest_first(txs, n), number=number)

        # Quy đổi giây sang mili giây và tính trung bình mỗi lần chạy.
        slow_ms = slow_time * 1000 / number
        fast_ms = fast_time * 1000 / number

        results.append((n, slow_ms, fast_ms))

    return results
