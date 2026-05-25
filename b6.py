raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính tuổi")
    print("3. Tạo mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
        continue

    choice = int(choice)
    parts = raw_input.split(";")
    name = parts[0].title().strip()
    birth_year = parts[1].strip()
    
    if choice == 1:
        print("Chuỗi dữ liệu gốc hiện tại:")
        print(raw_input)
    elif choice == 2:
        print("[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]")
        age_now = 2026 - int(birth_year)
        print(f"- Họ và tên: {name}")
        print(f"- Tuổi hiện tại: {age_now}")
    elif choice == 3:
        parts_s = name.split(" ")
        ho = parts_s[0].strip()
        ten_dem = parts_s[1].strip()
        ten_chinh = parts_s[2].strip()
        id = ten_chinh.upper() + birth_year[2:4]
        email = (ho[:1].lower() + ten_dem[:1].lower() + ten_chinh.lower()+ "@company.com")

        print("\n=====================================")
        print("          THẺ THÀNH VIÊN MỚI         ")
        print("=====================================")
        print(f"Họ và tên    : {name}")
        print(f"Mã ID        : {id}")
        print(f"Email        : {email}")
        print("=====================================")

    elif choice == 4:
        print("Chương trình đã dừng!")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn lại")