saving_accounts = [
    {"account_id": "STK001", "customer_name": "Nguyễn Văn An", "balance": 50000000, "term_months": 6, "interest_rate": 6.5, "status": "active"},
    {"account_id": "STK002", "customer_name": "Trần Thị Bình", "balance": 120000000, "term_months": 12, "interest_rate": 7.2, "status": "active"}
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    choice = input("Lựa chọn chức năng (1-7): ").strip()
    match choice:
        case "1":
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("Danh sách sổ tiết kiệm:")
                for idx, acc in enumerate(saving_accounts, 1):
                    print(f"{idx}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
        case "2":
            acc_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            name = input("Nhập tên khách hàng: ").strip()
            b_str = input("Nhập số tiền gửi: ").strip()
            t_str = input("Nhập kỳ hạn gửi theo tháng: ").strip()
            r_str = input("Nhập lãi suất năm: ").strip()
            if not name:
                print("Tên khách hàng không được để trống")
                continue
            duplicate = False
            for acc in saving_accounts:
                if acc["account_id"] == acc_id:
                    duplicate = True
                    break
            if duplicate:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue
            if not (b_str.isdigit() and int(b_str) > 0 and t_str.isdigit() and int(t_str) > 0):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            is_float = r_str.replace('.', '', 1).isdigit()
            if not (is_float and float(r_str) > 0):
                print("Lãi suất không hợp lệ!")
                continue
            saving_accounts.append({"account_id": acc_id, "customer_name": name, "balance": int(b_str), "term_months": int(t_str), "interest_rate": float(r_str), "status": "active"})
            print("Mở sổ tiết kiệm mới thành công.")
        case "3":
            acc_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            target = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id:
                    target = acc
                    break
            if not target:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
            if target["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue
            name = input("Nhập tên khách hàng mới: ").strip()
            b_str = input("Nhập số tiền gửi mới: ").strip()
            t_str = input("Nhập kỳ hạn mới theo tháng: ").strip()
            r_str = input("Nhập lãi suất năm mới: ").strip()
            if not name:
                print("Tên khách hàng không được để trống")
                continue
            if not (b_str.isdigit() and int(b_str) > 0 and t_str.isdigit() and int(t_str) > 0):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            is_float = r_str.replace('.', '', 1).isdigit()
            if not (is_float and float(r_str) > 0):
                print("Lãi suất không hợp lệ!")
                continue
            target["customer_name"] = name
            target["balance"] = int(b_str)
            target["term_months"] = int(t_str)
            target["interest_rate"] = float(r_str)
            print("Cập nhật thông tin sổ tiết kiệm thành công.")
        case "4":
            acc_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            target = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id:
                    target = acc
                    break
            if target:
                target["status"] = "closed"
                print(f"Đã tất toán sổ tiết kiệm {acc_id} thành công.")
            else:
                print("Không tìm thấy mã sổ tiết kiệm")
        case "5":
            acc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            target = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id:
                    target = acc
                    break
            if not target:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
            if target["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
            interest = target["balance"] * target["interest_rate"] / 100 * target["term_months"] / 12
            total = target["balance"] + interest
            print(f"Tiền lãi dự kiến khi đến hạn: {interest:,.2f}")
            print(f"Tổng tiền nhận khi đến hạn: {total:,.2f}")
        case "6":
            acc_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            target = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id:
                    target = acc
                    break
            if not target:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
            if target["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
            m_str = input("Nhập số tháng thực gửi: ").strip()
            if not (m_str.isdigit() and int(m_str) > 0):
                print("Số tháng thực gửi không hợp lệ!")
                continue
            months = int(m_str)
            rate = 0.5 if months < target["term_months"] else target["interest_rate"]
            interest = target["balance"] * rate / 100 * months / 12
            total = target["balance"] + interest
            print(f"Trạng thái rút: {'Trước hạn (Lãi suất 0.5%/năm)' if months < target['term_months'] else 'Đúng/Quá hạn (Lãi suất gốc)'}")
            print(f"Tiền lãi thực nhận: {interest:,.2f}")
            print(f"Tổng tiền thực nhận: {total:,.2f}")
        case "7":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")