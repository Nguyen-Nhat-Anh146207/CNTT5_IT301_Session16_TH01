# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Chọn `"1"` (`str`) | In danh sách đã xếp tăng dần theo `(giá, tên)` dạng `<stt>. <tên> - <giá> đ/kg`; bảng gốc `items` giữ nguyên thứ tự nhập hàng | Cùng giá (vd 3 món `20000`): xếp theo tên nên thứ tự luôn cố định; không sửa bảng gốc |
| 2. Thêm mặt hàng | `name` (`str`), `price_text` (`str`) | `Đã thêm <tên>` (đã bỏ khoảng trắng hai đầu) | Tên rỗng: `Lỗi: Tên mặt hàng không được để trống`; Trùng tên (không phân biệt hoa thường): `Lỗi: Mặt hàng đã có: <tên>`; Giá sai (`<1000`, `>500000`, thập phân, âm, chữ, rỗng): `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Đổi giá | `name` (`str`), `price_text` (`str`) | `Đã đổi giá <tên gốc>: <giá cũ> -> <giá mới>` (nhận diện tên không phân biệt hoa thường) | Tên rỗng: `Lỗi: Tên mặt hàng không được để trống`; Không tìm thấy: `Lỗi: Không có mặt hàng <tên>`; Giá sai: `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 4. Xem k món rẻ nhất | `k_text` (`str`) | In `k` dòng đầu của bảng đã xếp tăng dần dạng `<stt>. <tên> - <giá> đ/kg` | `k <= 0`, `k > n`, chữ, rỗng: `Lỗi: Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | Chọn `"5"` (`str`) | `Đang có <n> mặt hàng. Tạm biệt!` và thoát vòng lặp | Nhập ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo items = make_items() (5 mặt hàng theo thứ tự nhập hàng)

Lặp vô hạn:
  1. Gọi show_menu() in menu 1-5
  2. Đọc choice = input("Chọn chức năng (1-5): ").strip()
  3. Nếu choice == "1":
       Gọi show_rows(sort_by_price(items))
     Ngược lại nếu choice == "2":
       Đọc name, price_text
       Gọi add_item(items, name, price_text) -> in "Đã thêm <tên>"
       (Nếu ValueError -> in "Lỗi: <thông báo>")
     Ngược lại nếu choice == "3":
       Đọc name, price_text
       Gọi update_price(items, name, price_text) -> in "Đã đổi giá <tên>: <cũ> -> <mới>"
       (Nếu ValueError -> in "Lỗi: <thông báo>")
     Ngược lại nếu choice == "4":
       Đọc k_text
       Gọi show_rows(cheapest(items, k_text))
       (Nếu ValueError -> in "Lỗi: <thông báo>")
     Ngược lại nếu choice == "5":
       In "Đang có <len(items)> mặt hàng. Tạm biệt!" và break
     Ngược lại:
       In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước
- **B1:** Tạo bản chép sâu từng cặp: `result = [pair[:] for pair in items]`, đặt `n = len(result)`.
- **B2:** Cho `i` chạy từ `0` đến `n - 2`:
  - **B2.1:** Đặt `min_idx = i`.
  - **B2.2:** Cho `j` chạy từ `i + 1` đến `n - 1`: nếu `(result[j][1], result[j][0]) < (result[min_idx][1], result[min_idx][0])` thì gán `min_idx = j`.
  - **B2.3:** Nếu `min_idx != i`, hoán đổi `result[i]` và `result[min_idx]`.
- **B3:** Trả về `result`.

### Lưu đồ

```mermaid
flowchart TD
    A["Bắt đầu: result = [pair[:] for pair in items], n = len(result)"] --> B["i = 0"]
    B --> C{"i < n - 1?"}
    C -- "Sai" --> H["Trả về result"]
    C -- "Đúng" --> D["min_idx = i, j = i + 1"]
    D --> E{"j < n?"}
    E -- "Đúng" --> F{"(result[j][1], result[j][0]) < (result[min_idx][1], result[min_idx][0])?"}
    F -- "Đúng" --> F1["min_idx = j"]
    F -- "Sai" --> G["j = j + 1"]
    F1 --> G
    G --> E
    E -- "Sai" --> I["Đổi chỗ result[i] và result[min_idx] (nếu min_idx != i)"]
    I --> J["i = i + 1"]
    J --> C
```

### Chạy tay trên 5 mặt hàng mẫu
Ban đầu: `[["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]`

- **Lượt `i = 0`:** tìm nhỏ nhất trong `0..4` là `"Hành lá" (8000)` ở ô `2`, đổi chỗ với ô `0`:
  `[["Hành lá", 8000], ["Cà chua", 25000], ["Cải ngọt", 18000], ["Khoai tây", 32000], ["Cà rốt", 22000]]`
- **Lượt `i = 1`:** tìm nhỏ nhất trong `1..4` là `"Cải ngọt" (18000)` ở ô `2`, đổi chỗ với ô `1`:
  `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà chua", 25000], ["Khoai tây", 32000], ["Cà rốt", 22000]]`
- **Lượt `i = 2`:** tìm nhỏ nhất trong `2..4` là `"Cà rốt" (22000)` ở ô `4`, đổi chỗ với ô `2`:
  `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà rốt", 22000], ["Khoai tây", 32000], ["Cà chua", 25000]]`
- **Lượt `i = 3`:** tìm nhỏ nhất trong `3..4` là `"Cà chua" (25000)` ở ô `4`, đổi chỗ với ô `3`:
  `[["Hành lá", 8000], ["Cải ngọt", 18000], ["Cà rốt", 22000], ["Cà chua", 25000], ["Khoai tây", 32000]]`

## 4. Số phép so sánh

- Với $n$ mặt hàng, vòng ngoài chạy $n - 1$ lượt; ở lượt $i$, vòng trong luôn so sánh $n - 1 - i$ lần.
- Tổng số phép so sánh luôn bằng:
  $$(n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2}$$
  (độ phức tạp thời gian $O(n^2)$).
- **Vì sao Selection sort tốn như nhau dù bảng đã gần xếp xong:** vì ở mỗi lượt $i$, thuật toán không có cờ dừng sớm và bắt buộc phải duyệt hết toàn bộ đoạn còn lại từ $i + 1$ đến $n - 1$ mới chắc chắn tìm được phần tử nhỏ nhất. Do đó trường hợp tốt nhất, trung bình hay xấu nhất đều thực hiện đúng $\frac{n(n - 1)}{2}$ phép so sánh.

## 5. Chép từng cặp

- Nếu chỉ chép list ngoài bằng `items[:]` hoặc `list(items)` (shallow copy), các phần tử bên trong vẫn là **tham chiếu tới cùng các list con `[tên, giá]`** trong `items` gốc.
- Khi đó, nếu ta lấy một bảng đã xếp `sorted_board = sort_by_price(items)` rồi sau đó gọi `update_price(items, "Cà chua", "7000")`, thao tác `items[idx][1] = 7000` sẽ làm giá trong `sorted_board` tự động biến đổi theo (khiến `sorted_board` đang giữ trước đó bị sai thứ tự tăng dần), hoặc ngược lại nếu ai sửa phần tử trong bản xếp thì bảng gốc cũng bị sửa theo.
- Chép từng cặp `[pair[:] for pair in items]` (tạo list con mới cho từng mặt hàng) giúp bảng xếp và bảng gốc độc lập hoàn toàn.
