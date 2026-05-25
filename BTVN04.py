'''
1. Phân tích và thiết kế giải pháp
    1.1. input/output
        input: nhập số lượng phiếu (int), nhập chuỗi đăng kí (str)
        output: in ra phiếu đăng ký, nếu lỗi hiện thông báo lỗi
    1.2. Đề xuất giải pháp
        sử dụng các hàm: split(), strip(), title(), upper(), lower(), replace(), len(), in
        các bước xử lý
            bước 1: nhập số lượng phiếu đăng ký
                kiểm tra số lượng
            bước 2: dùng vòng lặp nhập phiếu đăng ký
            bước 3: tách dữ liệu
                    kiểm tra dữ liệu đăng ký
            bước 4: chuẩn hóa dữ liệu
            bước 5: kiểm tra dữ liệu emial, mã học viên
            bước 6: tạo mã xác nhận
    1.3. Pseudocode
         nhập số lượng đăng ký

         nếu <= 0:
            in thông báo
            break
        
        dùng for lặp theo số lượng phiếu đăng ký:
            nhập chuỗi đăng ký

            tách dũ liệu split()

            nếu không đủ 4 phần:
                báo lỗi
                continue
            
            chuẩn hóa

            nếu email không có @
                báo lỗi 
                continue
                
            nếu mã học viên < 5 ký tự
                báo lỗi
                continue
                
            tạo mã xác nhận

            in phiếu
'''
quantity = int(input("Nhập số lượng phiếu đăng ký: "))

if quantity <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:

    for i in range(quantity):

        print(f"--- Phiếu đăng ký {i + 1} ---")

        raw_data = input("Nhập thông tin (Họ tên | Khóa học | Mã HV | Email): ")

        info = raw_data.split("|")

        if len(info) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        name = info[0].strip().title()
        course = info[1].strip().title()
        id = info[2].strip().upper()
        email = info[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_regis = (id + "_" + course.upper().replace(" ", "-"))

        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên     : {name}")
        print(f"Khóa học     : {course}")
        print(f"Mã học viên  : {id}")
        print(f"Email        : {email}")
        print(f"Mã xác nhận  : {confirm_regis}")