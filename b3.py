

# input cho người dụng nhập lựa chọn trong menu , nhập ID cần tìm 
# out put  in ra bảng nhân viên sau khi sửa , in ra raw_data ban đầu , in ra nhân viên đa tìm thấy và các thông báo lỗi khi sai đkien .
# dùng các string method để xử lý , các kiểu string gồm các nhóm case search để chuẩn hóa lại dữ liệu và cách format f string để in bảng ,dụng vòng lặp for để lặp qua các chuỗi sau khi cắt bàng split , dùng indexing để lấy ra vị trí của các dữ liệu cần dùng 
#  luồng thực thi : người dùng nhập vào lựa chọn -> thực hiện in ra các thông tin nếu nhập 1 -> chọn 2 chuẩn hóa toàn bộ dữ liệu -> in ra bảng dữ liệu -> tìm kiém theo id -> tìm thấy in ra người dùng , không thấy thông báo không tìm thấy , 4 thoát chương tình và break;

raw_data = 'eMP-001 ; nguyen van a ; 0987654321 ; sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT '



while True:
    print('=' * 5 , 'HỆ THỐNG QUẢN LÝ NHÂN SỰ' , '=' * 5 )
    print('1.Hiển thị chuỗi dữ liệu gốc')
    print('2.Chuẩn hóa dữ liệu và in báo cáo')
    print('3.Tìm kiếm nhân viên theo mã ID')
    print('4.Thoát chương trình')
    while True:
        choice = input('Nhập lựa chọn:')
        if choice.isdigit() == False:
            print('Bạn phải nhập chữ số nguyên')
        else:
            choice = int(choice)
            break
    match choice:
        case 1:
            print(raw_data)
        case 2:
            print(f'{"ID":<12}{"HỌ TÊN":<25}{"SỐ ĐIỆN THOẠI":<20}{"PHÒNG BAN"}')
            raw_data = raw_data.strip()
            parts = raw_data.split('|')
            for nht in parts:
                information = nht.split(';')
                ma_id = information[0].strip().upper()
                full_name = information[1].strip().title()
                department = information[3].strip().upper()
                phone_number = information[2].strip()
                if '-' in phone_number:
                    phone_number = phone_number.replace('-' , '')
                
                if phone_number.isdigit() == False:
                    phone_number = 'Invalid Format'
                else:
                    phone_number = f'*' * 6 + phone_number[-4:]
                
                print(f'{ma_id:<12}{full_name:<25}{phone_number:<20}{department}')
        case 3:

            search_id = input('Nhập mã nhân viên cần tìm:')

            search_id = search_id.strip().upper()

            found = False

            parts = raw_data.split('|')

            for nht in parts:

                information = nht.split(';')

                ma_id = information[0].strip().upper()

                full_name = information[1].strip().title()

                department = information[3].strip().upper()

                phone_number = information[2].strip()

                if '-' in phone_number:
                    phone_number = phone_number.replace('-', '')

                if phone_number.isdigit() == False:
                    phone_number = 'Invalid Format'
                else:
                    phone_number = '******' + phone_number[-4:]

                if ma_id == search_id:

                    print('\nĐã tìm thấy nhân viên:')
                    print('ID:', ma_id)
                    print('Họ tên:', full_name)
                    print('Số điện thoại:', phone_number)
                    print('Phòng ban:', department)

                    found = True
                    break

            if found == False:
                print('Không tìm thấy nhân viên')
        case 4:
            print('Thoát chương trình')
            break
        case _:
            print('Lựa chọn không hợp lệ')