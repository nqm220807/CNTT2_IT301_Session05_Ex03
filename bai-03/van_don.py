"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    # Trường hợp cơ sở: chuỗi rỗng
    if not text:
        return ""
    first_char = text[0]
    rest_clean = clean(text[1:])
    # Bỏ qua dấu cách và dấu gạch ngang
    if first_char == " " or first_char == "-":
        return rest_clean
    return first_char.upper() + rest_clean


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: không còn chữ số nào
    if not digits:
        return 0
    digit_value = int(digits[-1])
    if double:
        digit_value = digit_value * 2
        if digit_value > 9:
            digit_value -= 9
    return digit_value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    cleaned_body = body.strip()
    if len(cleaned_body) != 9 or not (cleaned_body.isascii() and cleaned_body.isdigit()):
        raise ValueError("Cần đúng 9 chữ số")
    # Chữ số kiểm tra đứng cuối (không gấp đôi), nên chữ số cuối của body ở vị trí thứ 2 (được gấp đôi)
    partial_sum = luhn_sum(cleaned_body, True)
    return (10 - (partial_sum % 10)) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    cleaned_code = clean(text)
    digits_part = cleaned_code[2:]
    if len(cleaned_code) != 12 or cleaned_code[:2] != "JT" or not (digits_part.isascii() and digits_part.isdigit()):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned_code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: danh sách rỗng
    if not codes:
        return []
    raw_code = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])
    try:
        normalized_code = normalize(raw_code)
        code_ok = is_valid(normalized_code)
    except ValueError:
        code_ok = False
    if code_ok:
        return rest_invalid
    return [raw_code] + rest_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    normalized_code = normalize(code_text)
    if not is_valid(normalized_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    # Kiểm tra trùng mã trong danh sách đơn đã nhận
    for parcel in parcels:
        if parcel[0] == normalized_code:
            raise ValueError(f"Mã {normalized_code} đã được nhận")
    receiver_name = name.strip()
    if not receiver_name:
        raise ValueError("Người nhận không được để trống")
    new_parcel = [normalized_code, receiver_name]
    parcels.append(new_parcel)
    return new_parcel
