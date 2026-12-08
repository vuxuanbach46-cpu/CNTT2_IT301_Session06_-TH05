# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output` |

## 2. Luồng chương trình

1. Khởi tạo lịch sử giao dịch từ dữ liệu mẫu `SAMPLE`.
2. Hiển thị menu gồm 5 chức năng.
3. Nhận lựa chọn của người dùng:
   - Chọn `1`: Nhập số lượng giao dịch cần xem. Gọi `latest_first()` để lấy giao dịch mới nhất trước rồi hiển thị.
   - Chọn `2`: Nhập nội dung và số tiền. Gọi `add_tx()` để kiểm tra dữ liệu, tạo mã giao dịch tự động và thêm vào cuối danh sách.
   - Chọn `3`: Nhập số phần tử cần thử nghiệm. Gọi `capacity_steps()` để theo dõi các mốc thay đổi dung lượng của list.
   - Chọn `4`: Gọi `benchmark()` để so sánh thời gian chạy giữa thuật toán cũ và thuật toán mới với 20.000, 40.000 và 80.000 giao dịch.
   - Chọn `5`: In lời cảm ơn và kết thúc chương trình.
4. Nếu nhập lựa chọn không hợp lệ, thông báo lỗi và quay lại menu.
5. Các chức năng tiếp tục hoạt động cho đến khi người dùng chọn thoát.

## 3. insert(0) và đọc từ cuối

### Nguyên lý hoạt động

**Phiên bản cũ – `statement_slow()`**

- Duyệt lần lượt từng giao dịch từ đầu đến cuối.
- Sử dụng `insert(0, tx)` để đưa giao dịch vào đầu danh sách kết quả.
- Mỗi lần chèn vào đầu, Python phải dịch chuyển các phần tử hiện có sang phải.
- Vì vậy, tổng số thao tác dịch chuyển tăng nhanh khi số lượng giao dịch tăng.
- Độ phức tạp thời gian: **O(n²)**.

**Phiên bản mới – `latest_first(txs, k)`**

- Bắt đầu đọc từ chỉ số cuối cùng của danh sách.
- Mỗi lần đọc một giao dịch, sử dụng `append()` để thêm vào danh sách kết quả.
- Không cần dịch chuyển các phần tử đã có.
- Không làm thay đổi danh sách giao dịch ban đầu.
- Độ phức tạp thời gian: **O(k)**, với `k` là số giao dịch cần lấy; nếu lấy toàn bộ thì là **O(n)**.

### Kết quả benchmark

Phiên bản Python: Python 3.x (ghi phiên bản đang sử dụng bằng `python --version`).

Máy đo: Máy tính chạy chương trình thực tế.

| n      | insert(0) (ms) | Đọc từ cuối (ms) |
| ------ | -------------: | ---------------: |
| 20.000 |         112.29 |             1.19 |
| 40.000 |         252.23 |             3.16 |
| 80.000 |        1181.80 |             7.80 |

**Nhận xét:**

- Khi `n` tăng, thời gian của `insert(0)` tăng rất nhanh do phải dịch chuyển nhiều phần tử.
- Thuật toán đọc từ cuối kết hợp `append()` có tốc độ tốt hơn vì mỗi giao dịch chỉ cần được đọc và thêm vào kết quả một lần.
- Thuật toán mới phù hợp hơn khi xử lý lịch sử giao dịch có số lượng lớn.

## 4. Mốc dung lượng list (n = 40)

Hàm `capacity_steps(40)` tạo một list rỗng, sau đó thêm lần lượt 40 phần tử bằng `append()`.

Mỗi lần thêm phần tử, chương trình sử dụng `sys.getsizeof()` để đo dung lượng bộ nhớ. Chỉ ghi nhận khi dung lượng thay đổi.

**Nhận xét:**

- Dung lượng ban đầu của list rỗng được ghi nhận tại mốc 0 phần tử.
- Khi thêm phần tử, dung lượng không nhất thiết tăng sau mỗi lần `append()`.
- Python thường cấp phát trước một vùng nhớ lớn hơn nhu cầu hiện tại để dự phòng các lần thêm tiếp theo.
- Khi vùng nhớ dự phòng không còn đủ, Python mới cấp phát vùng nhớ lớn hơn.

### Vì sao append tính trung bình vẫn nhanh?

Python list sử dụng cơ chế cấp phát trước dung lượng bộ nhớ.

- Khi còn chỗ trống, `append()` chỉ cần thêm phần tử vào vị trí tiếp theo, không phải cấp phát lại bộ nhớ.
- Khi hết chỗ, Python mới cấp phát một vùng nhớ lớn hơn và sao chép các phần tử sang vùng nhớ mới.
- Việc cấp phát lại có thể tốn thời gian, nhưng không xảy ra ở mọi lần thêm phần tử.
- Vì vậy, xét trên nhiều lần thêm liên tiếp, chi phí trung bình của `append()` là **O(1) – thời gian hằng số khấu hao (amortized O(1))**.
- Trong trường hợp xấu nhất khi phải cấp phát lại và sao chép dữ liệu, một lần `append()` có thể tốn **O(n)**.

**Kết luận:**

Sử dụng `append()` để thêm giao dịch vào cuối danh sách là lựa chọn hiệu quả. Khi cần hiển thị giao dịch mới nhất trước, nên duyệt danh sách từ cuối về đầu thay vì sử dụng `insert(0)`. Cách làm này giúp giảm độ phức tạp từ **O(n²)** xuống **O(n)** khi lấy toàn bộ lịch sử giao dịch.
