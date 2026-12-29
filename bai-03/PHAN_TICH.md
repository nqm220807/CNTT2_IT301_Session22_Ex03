# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh mục** | Không cần nhập thêm | Danh sách sản phẩm đánh số từ 1 dạng `<i>. <mã> \| <tên> \| <giá>` và dòng `Có <n> sản phẩm` | Danh mục rỗng in `Có 0 sản phẩm` |
| **2. Lọc theo giá** (`in_range`, `below`, `at_least`) | Menu phụ `1..4` (`str`); giá dạng chuỗi số nguyên `0..200.000.000`, cho phép dấu chấm | Các sản phẩm thỏa điều kiện (giữ thứ tự danh mục, trả list mới) và `Có <k> sản phẩm`; chọn `4` quay lại menu chính | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; `low > high`: `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`; khoảng rỗng in `Có 0 sản phẩm`; menu phụ sai: `Lỗi: Lựa chọn lọc phải từ 1 đến 4`; hai đầu bằng đúng giá sản phẩm vẫn được giữ trong `[low, high]` |
| **3. Gợi ý theo ngân sách** (`suggest`) | Ngân sách dạng chuỗi số nguyên `0..200.000.000` | Hai dòng `Vừa túi tiền nhất: <sản phẩm>` (`<= budget`) và `Rẻ nhất vượt ngân sách: <sản phẩm>` (`> budget`) | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; ngân sách nhỏ hơn mọi giá → dòng 1 là `không có`; lớn hơn hoặc bằng mọi giá → dòng 2 là `không có`; danh mục rỗng → cả hai là `không có` |
| **4. Thêm sản phẩm** (`add_product`) | Giá (`str`), mã `NK` + 4 chữ số (`str`, không phân biệt hoa thường), tên 1–40 ký tự (`str`) | Chèn đúng vị trí theo `(giá, mã)`, cập nhật tập `codes`, in `Đã thêm <MÃ> ở vị trí <i>` (từ 1) | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; mã sai dạng: `Lỗi: Mã sản phẩm phải có dạng NK và 4 chữ số`; mã trùng: `Lỗi: Mã sản phẩm đã có: <MÃ>`; tên rỗng hoặc > 40 ký tự: `Lỗi: Tên sản phẩm phải có từ 1 đến 40 ký tự` (dữ liệu sai không làm đổi danh mục) |
| **5. Thoát / Menu chính** | Lựa chọn `1..5` (`str`) | Chọn `5`: in `Danh mục có <n> sản phẩm. Tạm biệt!` và kết thúc chương trình | Chọn ngoài `1..5`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính |

## 2. Luồng chương trình và menu phụ

1. Khởi tạo `catalog = make_catalog()` và tập mã `codes = {code for _, code, _ in catalog}` để kiểm tra trùng mã trong $O(1)$.
2. Lặp vô hạn cho tới khi người dùng chọn `5` (hoặc gặp `EOFError`):
   - In menu chính (`show_menu()`) và đọc lựa chọn `choice`.
   - **`"1"`:** gọi `show_rows(catalog)`.
   - **`"2"`:** gọi `filter_menu(catalog)`:
     - In 4 lựa chọn phụ (`1` trong khoảng, `2` dưới mức giá, `3` từ mức giá trở lên, `4` quay lại) và đọc `sub_choice`.
     - Trong khối `try ... except ValueError`:
       - `"1"`: đọc `Giá từ`, `Giá đến`, chuẩn hóa bằng `check_price`, gọi `in_range(catalog, low, high)` rồi `show_rows`.
       - `"2"`: đọc `Mức giá`, gọi `below(catalog, price)` rồi `show_rows`.
       - `"3"`: đọc `Mức giá`, gọi `at_least(catalog, price)` rồi `show_rows`.
       - `"4"`: quay lại menu chính ngay.
       - Khác: in `Lỗi: Lựa chọn lọc phải từ 1 đến 4`.
     - Nếu có `ValueError`, in `Lỗi: <thông báo>` rồi trở về menu chính (không thoát chương trình).
   - **`"3"`:** đọc `Ngân sách`, gọi `check_price` và `suggest(catalog, budget)`, in hai dòng gợi ý (bắt `ValueError` nếu sai giá).
   - **`"4"`:** đọc lần lượt `Giá sản phẩm`, `Mã sản phẩm`, `Tên sản phẩm`, gọi `add_product(catalog, codes, ...)` và in `Đã thêm <mã> ở vị trí <pos + 1>` (bắt `ValueError` nếu có bất kỳ trường nào sai).
   - **`"5"`:** in `Danh mục có <len(catalog)> sản phẩm. Tạm biệt!` và dừng vòng lặp.
   - **Khác:** in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

```mermaid
flowchart TD
    S["Khởi tạo catalog, codes"] --> M["In menu chính & đọc lựa chọn (1-5)"]
    M -- "1" --> C1["show_rows(catalog)"] --> M
    M -- "2" --> F["Menu phụ lọc (1-4)"]
    F -- "1 / 2 / 3" --> F1["check_price -> in_range / below / at_least -> show_rows"] --> M
    F -- "4" --> M
    F -- "Khác / ValueError" --> FE["In 'Lỗi: ...'"] --> M
    M -- "3" --> C3["check_price -> suggest -> in 2 dòng gợi ý"] --> M
    M -- "4" --> C4["Đọc giá, mã, tên -> add_product -> in vị trí"] --> M
    M -- "5" --> END["In 'Danh mục có n sản phẩm. Tạm biệt!' & dừng"]
    M -- "Khác" --> ME["In 'Lựa chọn không hợp lệ...'"] --> M
```

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

Mỗi phần tử trong `catalog` là bộ 3 phần tử `(giá, mã, tên)` đã sắp tăng dần. Khi so sánh hai tuple trong Python theo thứ tự từ điển, bộ 1 phần tử **`(p,)` luôn nhỏ hơn mọi bộ 3 phần tử `(p, mã, tên)`** có cùng giá `p`, vì phần tử đầu bằng nhau nhưng bộ `(p,)` ngắn hơn (`len 1 < len 3`). Nhờ đó, `bisect_left(catalog, (p,))` luôn trả về **chỉ số đầu tiên có `giá >= p`**, tức đứng ngay trước toàn bộ nhóm sản phẩm cùng giá `p`.

Mốc tìm cho từng truy vấn:
- `below(catalog, price)` (giá `< price`): `end = bisect_left(catalog, (price,))` → `catalog[:end]`.
- `at_least(catalog, price)` (giá `>= price`): `start = bisect_left(catalog, (price,))` → `catalog[start:]`.
- `in_range(catalog, low, high)` (`low <= giá <= high`): `start = bisect_left(catalog, (low,))`, `end = bisect_left(catalog, (high + 1,))` → `catalog[start:end]`.
- `suggest(catalog, budget)`: `split = bisect_left(catalog, (budget + 1,))` → `best = catalog[split - 1]` (nếu `split > 0`, ngược lại `None`), `nxt = catalog[split]` (nếu `split < len(catalog)`, ngược lại `None`).
- `add_product(...)`: `pos = bisect_left(catalog, (price, clean_code, clean_name))` → tìm đúng vị trí theo `(giá, mã)` kể cả trong nhóm trùng giá.

Bảng vị trí trên dữ liệu mẫu 8 sản phẩm (`0: 2.490.000`, `1: 3.990.000 NK1002`, `2: 3.990.000 NK1005`, `3: 6.490.000`, `4: 8.990.000 NK1004`, `5: 8.990.000 NK1008`, `6: 12.990.000`, `7: 24.990.000`):

| Mốc giá `p` | `bisect_left(catalog, (p,))` | `bisect_left(catalog, (p + 1,))` | Ý nghĩa trên dữ liệu mẫu |
|---|---|---|---|
| `3.990.000` | `1` (trước `NK1002`) | `3` (sau `NK1005`, trước `NK1001`) | Nhóm đúng `3.990.000đ` nằm ở lát cắt `[1:3]` |
| `4.000.000` | `3` (trước `NK1001`) | `3` (trước `NK1001`) | Không có sản phẩm giá `4.000.000đ`, hai mốc trùng nhau |
| `8.990.000` | `4` (trước `NK1004`) | `6` (sau `NK1008`, trước `NK1003`) | Khoảng `[3.990.000, 8.990.000]` là lát cắt `[1:6]` gồm đủ 5 sản phẩm |
| `9.000.000` | `6` (trước `NK1003`) | `6` (trước `NK1003`) | Với ngân sách `9.000.000đ`, `split = 6` nên gợi ý `catalog[5]` (`NK1008`) và `catalog[6]` (`NK1003`) |

## 4. Mốc "giá đến + 1"

- **Vì sao dùng `(high + 1,)`:** giá sản phẩm là số nguyên, nên điều kiện `giá <= high` tương đương chính xác với `giá < high + 1`. Vì `(high, mã, tên) < (high + 1,) < (high + 1, mã', tên')`, nên `bisect_left(catalog, (high + 1,))` trả về đúng vị trí đầu tiên có `giá >= high + 1`, tức nằm ngay sau **mọi** sản phẩm có giá bằng `high` (dù có nhiều sản phẩm trùng giá `high`).
- **Vì sao `bisect_right(catalog, (high,))` sai:** `bisect_right(a, x)` trả về vị trí sau các phần tử **bằng `x`**, nhưng trong `catalog` không có phần tử nào bằng `(high,)` — mọi phần tử cùng giá đều có dạng `(high, mã, tên)` và đều **lớn hơn hẳn** `(high,)`. Do đó `bisect_right(catalog, (8990000,))` vẫn trả về `4` (giống hệt `bisect_left`), đứng **trước** `NK1004` và `NK1008`, làm bỏ sót toàn bộ sản phẩm có giá đúng bằng `8.990.000đ`.

## 5. Big-O

Gọi $n$ là số sản phẩm trong danh mục và $k$ là số sản phẩm thỏa điều kiện lọc được trả về ($0 \le k \le n$):

| Thao tác | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| `suggest(catalog, budget)` | $O(\log n)$ | $O(1)$ | Chỉ chạy 1 lần `bisect_left` và đọc tối đa 2 phần tử kề nhau theo chỉ số. |
| `in_range` / `below` / `at_least` | $O(\log n + k)$ | $O(k)$ | Tìm ranh giới bằng 1–2 lần `bisect_left` mất $O(\log n)$; tạo lát cắt list mới gồm $k$ phần tử mất $O(k)$ (khi $k$ nhỏ rất nhanh, vượt xa duyệt toàn bộ $O(n)$). |
| `add_product(...)` | $O(n)$ | $O(1)$ | Kiểm tra mã trùng trong `set` mất $O(1)$ trung bình, tìm vị trí chèn bằng `bisect_left` mất $O(\log n)$, nhưng `catalog.insert(pos, product)` phải dịch tối đa $n$ tham chiếu sang phải nên tổng là $O(n)$. |
