"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        normalized_code = normalize(raw_code)
        if is_valid(normalized_code):
            print(f"Mã {normalized_code} hợp lệ.")
        else:
            print(f"Mã {normalized_code} sai chữ số kiểm tra.")
    elif sub_choice == "2":
        body_text = input("9 chữ số đầu: ").strip()
        digit = check_digit(body_text)
        print(f"Mã đầy đủ: JT{body_text}{digit}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        try:
            if choice == "1":
                check_menu()
            elif choice == "2":
                raw_code = input("Mã vận đơn: ")
                receiver_name = input("Người nhận: ")
                parcel = receive(parcels, raw_code, receiver_name)
                print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
            elif choice == "3":
                raw_batch = input("Nhập các mã cách nhau bởi dấu phẩy: ")
                # Xử lý lô rỗng để không tạo phần tử rỗng [""]
                code_list = raw_batch.split(",") if raw_batch.strip() else []
                bad_codes = invalid_codes(code_list)
                valid_count = len(code_list) - len(bad_codes)
                print(f"Hợp lệ {valid_count}/{len(code_list)} mã.")
                if bad_codes:
                    print(f"Mã sai: {', '.join(bad_codes)}")
            elif choice == "4":
                if not parcels:
                    print("Chưa có đơn nào.")
                else:
                    for index, parcel in enumerate(parcels, start=1):
                        print(f"{index}. {parcel[0]} | {parcel[1]}")
            elif choice == "5":
                print("Đã đóng ca nhận hàng. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
