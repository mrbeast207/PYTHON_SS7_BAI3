raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
  
    if choice != "1" and choice != "2" and choice != "3" and choice != "4":
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue  

    if choice == "1":
        print("\n--- CHUỖI DỮ LIỆU GỐC ---")
        print(raw_data)
        
    elif choice == "2":
        print("\n--- BÁO CÁO NHÂN SỰ ĐÃ CHUẨN HÓA ---")
        print(f"{'MÃ NV':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10}")
        print("-" * 65)
        
    
        list_nhan_vien = raw_data.split("|")
        
        for nv in list_nhan_vien:
            thong_tin = nv.split(";")
          
            if len(thong_tin) == 4:
                emp_id = thong_tin[0].strip().upper()
                name = thong_tin[1].strip().title()
                dept = thong_tin[3].strip().upper()
                
        
                phone_raw = thong_tin[2].strip().replace("-", "")
                if phone_raw.isdigit():
                    phone = "******" + phone_raw[6:]
                else:
                    phone = "Invalid Format"
                
                print(f"{emp_id:<10} | {name:<20} | {phone:<15} | {dept:<10}")
                
    elif choice == "3":
        search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        
        is_found = False
        
        list_nhan_vien = raw_data.split("|")
        for nv in list_nhan_vien:
            thong_tin = nv.split(";")
            if len(thong_tin) == 4:
                emp_id = thong_tin[0].strip().upper()
                
        
                if emp_id == search_id:
                    name = thong_tin[1].strip().title()
                    dept = thong_tin[3].strip().upper()
                    
                    phone_raw = thong_tin[2].strip().replace("-", "")
                    if phone_raw.isdigit():
                        phone = "******" + phone_raw[6:]
                    else:
                        phone = "Invalid Format"
                        
                  
                    print("\n--- THÔNG TIN NHÂN VIÊN TÌM THẤY ---")
                    print(f"Mã NV: {emp_id}")
                    print(f"Họ tên: {name}")
                    print(f"Số ĐT: {phone}")
                    print(f"Phòng ban: {dept}")
                    is_found = True  
                    break            
        if is_found == False:
            print("Không tìm thấy nhân viên")
            
    elif choice == "4":
        print("Thoát chương trình")
        break 