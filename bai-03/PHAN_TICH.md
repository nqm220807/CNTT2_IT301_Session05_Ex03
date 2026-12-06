# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1.1. Kiểm tra một mã** | `sub_choice = "1"` (`str`), `raw_code` (`str`, có thể chứa khoảng trắng, gạch ngang, chữ thường) | Đúng chữ số kiểm tra: `Mã <MÃ> hợp lệ.`<br>Đúng dạng nhưng sai chữ số kiểm tra: `Mã <MÃ> sai chữ số kiểm tra.` | **Bẫy 1**: `jt 8402-1937-52` → chuẩn hóa thành `JT8402193752`.<br>**Bẫy 2 (sai dạng / chuỗi rỗng)**: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số` |
| **1.2. Tính chữ số kiểm tra** | `sub_choice = "2"` (`str`), `body_text` (`str` gồm 9 chữ số đầu) | `Mã đầy đủ: JT<9 chữ số><chữ số kiểm tra>` | **Bẫy 2 / Bẫy 3 (thiếu/thừa chữ số, có ký tự không phải số, rỗng)**: `Lỗi: Cần đúng 9 chữ số` |
| **1 (Menu phụ sai)** | `sub_choice` khác `"1"`, `"2"` (`str`) | — | **Bẫy 5**: `Lựa chọn không hợp lệ.` |
| **2. Nhận đơn** | `raw_code` (`str`), `receiver_name` (`str`) | `Đã nhận <MÃ> cho <TÊN>. Có <n> đơn.` (thêm `[<MÃ>, <TÊN>]` vào cuối danh sách) | **Bẫy 1**: tự chuẩn hóa mã trước khi kiểm tra.<br>**Bẫy 2**: sai dạng → `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; sai chữ số cuối → `Lỗi: Mã vận đơn sai chữ số kiểm tra`.<br>**Bẫy 4**: trùng mã → `Lỗi: Mã <MÃ> đã được nhận`; tên rỗng/toàn dấu cách → `Lỗi: Người nhận không được để trống` (danh sách giữ nguyên). |
| **3. Kiểm tra lô mã của đối tác** | `raw_batch` (`str`, các mã cách nhau bởi dấu phẩy `,`) | `Hợp lệ <a>/<n> mã.`<br>Nếu có mã sai: `Mã sai: <mã_1>, <mã_2>, ...` (giữ đúng thứ tự nhập, đã cắt khoảng trắng hai đầu) | **Bẫy 1**: mã gõ thường/thừa dấu cách/gạch ngang nhưng đúng Luhn vẫn tính hợp lệ.<br>**Bẫy 3**: lô rỗng (`""` hoặc toàn khoảng trắng) → `Hợp lệ 0/0 mã.` và **không** in dòng `Mã sai`; lô không có mã sai → **không** in dòng `Mã sai`. |
| **4. Xem đơn đã nhận** | Không cần nhập thêm | Liệt kê theo thứ tự nhận: `<stt>. <MÃ> \| <TÊN>` | Nếu danh sách trống: `Chưa có đơn nào.` |
| **5. Thoát** | `choice = "5"` (`str`) | `Đã đóng ca nhận hàng. Tạm biệt!` và kết thúc chương trình | — |
| **Menu chính sai** | `choice` ngoài `"1"`..`"5"` (`str`) | — | **Bẫy 5**: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (quay lại menu chính, không dừng chương trình) |

## 2. Luồng chương trình

```text
Khởi tạo:
    parcels ← make_parcels()   // 3 đơn mẫu ban đầu

Lặp vô hạn (while True):
    1. Gọi show_menu() để in menu chính 1..5.
    2. Đọc choice ← input("Chọn chức năng (1-5): ").strip()
       (Nếu gặp EOF thì thoát vòng lặp).
    3. Bắt đầu khối try:
        - Nếu choice == "1":
            In menu phụ: "1. Kiểm tra một mã  2. Tính chữ số kiểm tra"
            Đọc sub_choice ← input("Chọn: ").strip()
            + Nếu sub_choice == "1":
                Đọc raw_code → normalized_code ← normalize(raw_code)
                Nếu is_valid(normalized_code): in "Mã <normalized_code> hợp lệ."
                Ngược lại: in "Mã <normalized_code> sai chữ số kiểm tra."
            + Nếu sub_choice == "2":
                Đọc body_text → digit ← check_digit(body_text)
                In "Mã đầy đủ: JT<body_text><digit>"
            + Ngược lại:
                In "Lựa chọn không hợp lệ."

        - Nếu choice == "2":
            Đọc raw_code, receiver_name
            parcel ← receive(parcels, raw_code, receiver_name)
            In "Đã nhận <parcel[0]> cho <parcel[1]>. Có <len(parcels)> đơn."

        - Nếu choice == "3":
            Đọc raw_batch
            Nếu raw_batch.strip() rỗng: code_list ← []
            Ngược lại: code_list ← raw_batch.split(",")
            bad_codes ← invalid_codes(code_list)
            valid_count ← len(code_list) - len(bad_codes)
            In "Hợp lệ <valid_count>/<len(code_list)> mã."
            Nếu bad_codes khác rỗng:
                In "Mã sai: " + nối các phần tử bad_codes bằng ", "

        - Nếu choice == "4":
            Duyệt parcels với chỉ số bắt đầu từ 1, in "<index>. <mã> | <người nhận>"

        - Nếu choice == "5":
            In "Đã đóng ca nhận hàng. Tạm biệt!"
            Thoát vòng lặp (break)

        - Ngược lại:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

    4. Khối except ValueError as error:
        In "Lỗi: <error>" và tiếp tục vòng lặp (không để chương trình dừng vì lỗi dữ liệu).
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | `text == ""` → trả về `""`. | Xét `first_char = text[0]` và gọi `rest_clean = clean(text[1:])`. Nếu `first_char` là `" "` hoặc `"-"` thì trả về `rest_clean`; ngược lại trả về `first_char.upper() + rest_clean`. | Mỗi lời gọi đệ quy cắt bỏ ký tự đầu nên `len(text)` giảm đúng 1 đơn vị. Độ dài chuỗi là số nguyên không âm hữu hạn nên sau đúng `len(text)` bước chắc chắn đạt `len == 0` (chuỗi rỗng). |
| `luhn_sum(digits, double)` | `digits == ""` → trả về `0`. | Lấy chữ số cuối `digit_value = int(digits[-1])`. Nếu `double` là `True`, nhân đôi `digit_value` (nếu lớn hơn 9 thì trừ 9). Trả về `digit_value + luhn_sum(digits[:-1], not double)`. | Mỗi lời gọi đệ quy bỏ đi ký tự cuối nên `len(digits)` giảm đúng 1 đơn vị, chắc chắn tiến về 0 (trường hợp cơ sở) sau đúng `len(digits)` bước. |
| `invalid_codes(codes)` | `codes == []` → trả về `[]`. | Lấy `raw_code = codes[0].strip()`, tính một lần `rest_invalid = invalid_codes(codes[1:])`. Kiểm tra `raw_code` bằng `normalize` và `is_valid`: nếu hợp lệ trả về `rest_invalid`, ngược lại trả về `[raw_code] + rest_invalid`. | Mỗi lời gọi đệ quy bỏ đi phần tử đầu nên `len(codes)` giảm đúng 1 đơn vị. Danh sách có độ dài hữu hạn không âm nên sau đúng `len(codes)` bước chắc chắn đạt danh sách rỗng `[]`. |

Chạy tay `luhn_sum("8402193752", False)`:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| Tầng 1 (`digits = "8402193752"`) | `2` | Không (`False`) | `2` |
| Tầng 2 (`digits = "840219375"`) | `5` | Có (`True`) | `5 × 2 = 10 > 9 → 10 - 9 = 1` |
| Tầng 3 (`digits = "84021937"`) | `7` | Không (`False`) | `7` |
| Tầng 4 (`digits = "8402193"`) | `3` | Có (`True`) | `3 × 2 = 6` |
| Tầng 5 (`digits = "840219"`) | `9` | Không (`False`) | `9` |
| Tầng 6 (`digits = "84021"`) | `1` | Có (`True`) | `1 × 2 = 2` |
| Tầng 7 (`digits = "8402"`) | `2` | Không (`False`) | `2` |
| Tầng 8 (`digits = "840"`) | `0` | Có (`True`) | `0 × 2 = 0` |
| Tầng 9 (`digits = "84"`) | `4` | Không (`False`) | `4` |
| Tầng 10 (`digits = "8"`) | `8` | Có (`True`) | `8 × 2 = 16 > 9 → 16 - 9 = 7` |
| Tầng 11 (`digits = ""` — cơ sở) | *(rỗng)* | Không (`False`) | `0` |

**Kết quả cộng ngược từ tầng cơ sở lên:** `0 + 7 + 4 + 0 + 2 + 2 + 9 + 6 + 7 + 1 + 2 = 40`. Vì `40 % 10 == 0` nên mã `JT8402193752` hợp lệ.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

Trong Python, kiểu chuỗi (`str`) là **bất biến (immutable)**, nên mỗi phép cắt `text[1:]` đều cấp phát một chuỗi mới và sao chép toàn bộ các ký tự còn lại:

- Ở tầng 1 (độ dài $n$): cắt `text[1:]` phải chép $n - 1$ ký tự.
- Ở tầng 2 (độ dài $n - 1$): cắt `text[1:]` phải chép $n - 2$ ký tự.
- ...
- Ở tầng $n - 1$ (độ dài 2): cắt `text[1:]` phải chép $1$ ký tự.
- Ở tầng $n$ (độ dài 1): cắt `text[1:]` tạo chuỗi rỗng `""`, chép $0$ ký tự.

**Tổng số ký tự phải chép do phép cắt `text[1:]`:**

$$S(n) = (n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n - 1)}{2}$$

*(Lưu ý thêm: ở chiều trả về, phép nối `first_char.upper() + rest_clean` trong trường hợp xấu nhất không loại ký tự nào cũng tạo chuỗi mới và chép tối đa $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$ ký tự.)*

**Độ phức tạp (Big-O):**

- Thời gian: **$O(n^2)$** (do $\frac{n(n-1)}{2} = \frac{1}{2}n^2 - \frac{1}{2}n$).
- Không gian: **$O(n^2)$** tổng bộ nhớ cho các chuỗi lát cắt giữ đồng thời trên $n$ khung ngăn xếp đệ quy (chiều sâu ngăn xếp là $O(n)$).
- Nhận xét: Với mã vận đơn ngắn ($n \approx 12\text{--}20$ ký tự), chi phí này rất nhỏ và chấp nhận được; nếu xử lý chuỗi rất dài, nên truyền thêm chỉ số `index` thay vì cắt `text[1:]` để giảm xuống $O(n)$.
