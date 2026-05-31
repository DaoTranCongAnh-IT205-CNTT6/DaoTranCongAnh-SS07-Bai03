# Phân tích và thiết kế giải pháp:
# Input: các chức năng từ (1-4), chức năng thứ 2: nhập vào id, học tên, phòng ban, số điện thoại
# output: CN 1: In ra toàn bộ chuỗi raw_data
# CN 2: In báo cáo dạng bảng
# CN 3: In ra mã nhân viên, nếu không tồn tại thì in ra "không có nhân viên này trong công ty"
# CN 4: print "Thoát khỏi chương trình" và break ra khoải chương trình
# Trường hợp Số điện thoại sai định dạng nếu số có chữ, in ra "Invalid Format"
# Trường hợp Nhập sai lựa chọn menu, in ra "Lựa chọn không hợp lệ, vui lòng nhập lại!"
# Pseudocode:
'''BẮT ĐẦU CHƯƠNG TRÌNH

Khai báo raw_data chứa chuỗi dữ liệu nhân sự

LẶP VÔ HẠN

    Hiển thị menu:
        1. Hiển thị dữ liệu gốc
        2. Chuẩn hóa dữ liệu và in báo cáo
        3. Tìm kiếm nhân viên theo mã ID
        4. Thoát chương trình

    Nhập lựa chọn từ người dùng

    KIỂM TRA lựa chọn có phải số hay không
        NẾU không phải số
            In "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            Tiếp tục vòng lặp
        KẾT THÚC NẾU

    Chuyển lựa chọn sang kiểu số nguyên

    NẾU lựa chọn = 1
        In raw_data

    NGƯỢC LẠI NẾU lựa chọn = 2

        Tách danh sách nhân viên bằng dấu "|"

        In tiêu đề bảng báo cáo

        DUYỆT từng nhân viên trong danh sách

            Xóa khoảng trắng đầu cuối

            Tách thông tin nhân viên bằng dấu ";"

            Chuẩn hóa ID:
                strip()
                upper()

            Chuẩn hóa họ tên:
                strip()
                title()

            Chuẩn hóa phòng ban:
                strip()
                upper()

            Xử lý số điện thoại:
                strip()
                

                NẾU số có chứa "-"
                    thì xóa dấu "-"
                    và in số ******
                NẾU ko phải là số:
                    thì in Invalid Format
                NẾU ko
                    in số ******

            In thông tin nhân viên theo dạng bảng

        KẾT THÚC DUYỆT

    NGƯỢC LẠI NẾU lựa chọn = 3

        Nhập mã nhân viên cần tìm

        Chuẩn hóa mã tìm kiếm:
            strip()
            upper()

        found = False

        Tách danh sách nhân viên bằng dấu "|"

        DUYỆT từng nhân viên

            Tách các trường bằng dấu ";"

            Chuẩn hóa ID nhân viên:
                strip()
                upper()

            NẾU ID nhân viên = mã tìm kiếm

                Chuẩn hóa:
                    Họ tên
                    Phòng ban
                    Số điện thoại

                In thông tin nhân viên

                found = True

                THOÁT vòng lặp

            KẾT THÚC NẾU

        KẾT THÚC DUYỆT

        NẾU found = False
            In "Không tìm thấy nhân viên"
        KẾT THÚC NẾU

    NGƯỢC LẠI NẾU lựa chọn = 4

        In "Thoát chương trình"

        THOÁT chương trình

    NGƯỢC LẠI

        In "Lựa chọn không hợp lệ, vui lòng nhập lại!"

    KẾT THÚC NẾU

KẾT THÚC LẶP

KẾT THÚC CHƯƠNG TRÌNH'''

# triển khai code: 

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ ===== \n " \
    "1. Hiển thị chuỗi dữ liệu gốc \n " \
    "2. Chuẩn hóa dữ liệu và in báo cáo \n " \
    "3. Tìm kiếm nhân viên theo mã ID\n " \
    "4. Thoát chương trình")

    choice = input("Nhập lựa chọn từ (1-4): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        input("Nhập enter để tiếp tục: ")
        continue

    choice = int(choice)

    if choice not in  [1,2,3,4]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        input("Nhập enter để tiếp tục: ")
        continue

    if choice == 1:
        print("\n=== DỮ LIỆU GỐC ===")
        print(raw_data)
        input("\nNhấn Enter để tiếp tục: ")

    elif choice == 2: 
        staff = raw_data.split("|")

        for staffs in staff: 
            inforEachStaff = staffs.split(";")

            staff_id = inforEachStaff[0].upper().strip()
            staff_name = inforEachStaff[1].title().strip()
            staff_Departments = inforEachStaff[3].upper().strip()
            staff_phone = inforEachStaff[2].strip()

            if "-" in staff_phone:
                staff_phone = staff_phone.replace("-","")
                last_4_numbers_if_has_space =  staff_phone[-5] + staff_phone[-4] + staff_phone[-3] + staff_phone[-2] + staff_phone[-1]
                staff_phone = "******" + last_4_numbers_if_has_space
            elif not staff_phone.isdigit():
                staff_phone = ("Invalid Format")
            else:
                last_4_numbers = staff_phone[-4] + staff_phone[-3] + staff_phone[-2] + staff_phone[-1]
                staff_phone = "******" + last_4_numbers

            print(f"ID nhân viên: {staff_id}")
            print(f"Tên nhân viên: {staff_name}")
            print(f"Phòng ban nhân viên: {staff_Departments}")
            print(f"Số điện thoại nhân viên: {staff_phone}")

        input("\nNhấn Enter để tiếp tục: ")

    elif choice == 3:
        found = False

        Id_find = input("Nhập vào ID bạn cần tìm: ")

        Id_find = Id_find.strip().upper()

        staff = raw_data.split("|")

        for staffs in staff:
            inforEachStaff = staffs.split(";")

            staff_id = inforEachStaff[0].upper().strip()
            staff_name = inforEachStaff[1].title().strip()
            staff_Departments = inforEachStaff[3].upper().strip()
            staff_phone = inforEachStaff[2].strip()

            if "-" in staff_phone:
                staff_phone = staff_phone.replace("-","")
                last_4_numbers_if_has_space =  staff_phone[-5] + staff_phone[-4] + staff_phone[-3] + staff_phone[-2] + staff_phone[-1]
                staff_phone = "******" + last_4_numbers_if_has_space
            elif not staff_phone.isdigit():
                staff_phone = ("Invalid Format")
            else:
                last_4_numbers = staff_phone[-4] + staff_phone[-3] + staff_phone[-2] + staff_phone[-1]
                staff_phone = "******" + last_4_numbers

            if(Id_find == staff_id):
                print(f"ID nhân viên: {staff_id}")
                print(f"Tên nhân viên: {staff_name}")
                print(f"Phòng ban nhân viên: {staff_Departments}")
                print(f"Số điện thoại nhân viên: {staff_phone}")

                found = True
                break
        
        if not found:
            print("Không tìm thấy nhân viên")

        input("\nNhấn Enter để tiếp tục: ")
    
    elif choice == 4:
        print("Thoát chương trình")
        break
