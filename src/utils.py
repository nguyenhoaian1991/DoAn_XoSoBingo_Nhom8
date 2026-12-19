"""
File: src/utils.py
Nhiệm vụ: Chứa các hàm tiện ích nhập dữ liệu có kiểm tra lỗi, định dạng tiền tệ,
          hiển thị khung giao diện Console và quản lý lịch sử các ván chơi.
Người phụ trách: Huỳnh Đỗ Tiến Đạt (Nhóm 8 - Lớp 26CT112 - Đề tài 10).
Kiến thức Python sử dụng: def, return, while True, for, if/elif/else,
                          input(), print(), int(), list, dict, try / except ValueError.
"""


def dinh_dang_tien(so_tien):
    """
    Làm gì: Chuyển một số nguyên tiền thành chuỗi có dấu phẩy ngăn cách hàng nghìn.
    Đầu vào: so_tien (số nguyên, ví dụ 100000).
    Trả về: Chuỗi định dạng tiền Việt Nam, ví dụ "100,000 VNĐ".
    """
    # Định dạng số nguyên với dấu phẩy ngăn cách hàng nghìn và ghép thêm đơn vị VNĐ
    chuoi_tien = f"{so_tien:,} VNĐ"
    # Trả kết quả chuỗi tiền đã định dạng cho nơi gọi hàm
    return chuoi_tien


def in_duong_ke():
    """
    Làm gì: In một đường kẻ ngang gồm 56 dấu '=' để ngăn cách các phần trên màn hình.
    Đầu vào: Không có.
    Trả về: Không trả về giá trị.
    """
    # In ra 56 ký tự '=' liền nhau để giao diện Console rõ ràng, dễ nhìn
    print("=" * 56)


def in_tieu_de(tieu_de):
    """
    Làm gì: In tiêu đề nổi bật nằm giữa hai đường kẻ ngang.
    Đầu vào: tieu_de (chuỗi tiêu đề cần hiển thị).
    Trả về: Không trả về giá trị.
    """
    # In đường kẻ phía trên tiêu đề
    in_duong_ke()
    # In tiêu đề căn giữa trong khung rộng 56 ký tự
    print(tieu_de.center(56))
    # In đường kẻ phía dưới tiêu đề
    in_duong_ke()


def nhap_so_nguyen_duong(thong_bao):
    """
    Làm gì: Yêu cầu người dùng nhập một số nguyên dương (> 0), nhập sai thì nhập lại.
    Đầu vào: thong_bao (chuỗi lời nhắc hiển thị khi nhập).
    Trả về: Số nguyên dương hợp lệ (> 0).
    """
    # Dùng vòng lặp vô hạn để hỏi lại liên tục cho đến khi người dùng nhập đúng
    while True:
        # Đọc chuỗi người dùng gõ từ bàn phím và bỏ khoảng trắng thừa hai đầu
        chuoi_nhap = input(thong_bao).strip()
        # Dùng try/except để bắt lỗi nếu người dùng gõ chữ hoặc bỏ trống
        try:
            # Chuyển chuỗi vừa nhập sang kiểu số nguyên
            gia_tri = int(chuoi_nhap)
        except ValueError:
            # Thông báo lỗi khi không thể chuyển sang số nguyên
            print("  [Lỗi] Vui lòng chỉ nhập số nguyên (không nhập chữ hoặc bỏ trống)!")
            # Quay lại đầu vòng lặp để người dùng nhập lại
            continue
        # Kiểm tra số vừa nhập có lớn hơn 0 hay không
        if gia_tri <= 0:
            # Báo lỗi nếu người dùng nhập số âm hoặc số 0
            print("  [Lỗi] Giá trị phải lớn hơn 0! Vui lòng nhập lại.")
            # Quay lại đầu vòng lặp để nhập lại
            continue
        # Trả về số nguyên dương hợp lệ và thoát khỏi hàm
        return gia_tri


def nhap_so_trong_khoang(thong_bao, nho_nhat, lon_nhat):
    """
    Làm gì: Yêu cầu người dùng nhập số nguyên nằm trong đoạn [nho_nhat, lon_nhat].
    Đầu vào: thong_bao (lời nhắc), nho_nhat (số nhỏ nhất), lon_nhat (số lớn nhất).
    Trả về: Số nguyên hợp lệ nằm trong khoảng cho phép.
    """
    # Lặp cho đến khi nhận được số nguyên đúng phạm vi
    while True:
        # Đọc dữ liệu người dùng nhập và xóa khoảng trắng thừa
        chuoi_nhap = input(thong_bao).strip()
        # Dùng try/except để xử lý trường hợp nhập chữ hoặc bỏ trống
        try:
            # Ép kiểu dữ liệu từ chuỗi sang số nguyên
            gia_tri = int(chuoi_nhap)
        except ValueError:
            # Báo lỗi khi dữ liệu không phải số nguyên
            print("  [Lỗi] Vui lòng nhập một số nguyên hợp lệ!")
            # Tiếp tục vòng lặp để yêu cầu nhập lại
            continue
        # Kiểm tra số vừa nhập có nằm ngoài đoạn [nho_nhat, lon_nhat] hay không
        if gia_tri < nho_nhat or gia_tri > lon_nhat:
            # Báo rõ phạm vi hợp lệ để người dùng biết cách nhập đúng
            print(f"  [Lỗi] Vui lòng nhập số từ {nho_nhat} đến {lon_nhat}!")
            # Quay lại đầu vòng lặp
            continue
        # Trả về giá trị hợp lệ khi mọi kiểm tra đã đạt
        return gia_tri


def nhap_tien_cuoc(so_du):
    """
    Làm gì: Yêu cầu người dùng nhập số tiền cược hợp lệ (0 < tiền cược <= số dư).
    Đầu vào: so_du (số dư hiện có trong tài khoản).
    Trả về: Số tiền cược hợp lệ (số nguyên).
    """
    # Lặp lại cho đến khi người dùng nhập số tiền cược nằm trong số dư hiện có
    while True:
        # Gọi hàm nhập số nguyên dương để đảm bảo tiền cược luôn > 0 và là số nguyên
        tien_cuoc = nhap_so_nguyen_duong("Nhập số tiền cược (VNĐ): ")
        # Kiểm tra xem tiền cược có vượt quá số dư hiện tại hay không
        if tien_cuoc > so_du:
            # Thông báo số dư không đủ và in ra số dư hiện có để người chơi biết
            print(f"  [Lỗi] Tiền cược vượt quá số dư hiện có ({dinh_dang_tien(so_du)})!")
            # Quay lại đầu vòng lặp để nhập số tiền nhỏ hơn
            continue
        # Trả về số tiền cược hợp lệ
        return tien_cuoc


def nhap_cua_lon_nho_hoa():
    """
    Làm gì: Cho người chơi chọn một trong ba cửa: Xỉu (0-8), Hòa (9-18), Tài (19-27).
    Đầu vào: Không có.
    Trả về: Chuỗi chuẩn hóa là "xiu", "hoa" hoặc "tai".
    """
    # In bảng hướng dẫn 3 cửa để người chơi dễ lựa chọn
    print("  Chọn cửa cược:")
    # Hiển thị lựa chọn cửa Xỉu với tổng 3 số từ 0 đến 8
    print("    1. Xỉu (Tổng 3 số từ 0 đến 8)")
    # Hiển thị lựa chọn cửa Hòa với tổng 3 số từ 9 đến 18
    print("    2. Hòa (Tổng 3 số từ 9 đến 18)")
    # Hiển thị lựa chọn cửa Tài với tổng 3 số từ 19 đến 27
    print("    3. Tài (Tổng 3 số từ 19 đến 27)")
    # Lặp lại cho đến khi người chơi chọn đúng 1 trong 3 cửa
    while True:
        # Đọc lựa chọn, bỏ khoảng trắng thừa và chuyển về chữ thường
        lua_chon = input("Nhập lựa chọn của bạn (1/2/3 hoặc xiu/hoa/tai): ").strip().lower()
        # Nếu người chơi nhập 1 hoặc xiu thì trả về mã chuẩn "xiu"
        if lua_chon == "1" or lua_chon == "xiu":
            return "xiu"
        # Nếu người chơi nhập 2 hoặc hoa thì trả về mã chuẩn "hoa"
        elif lua_chon == "2" or lua_chon == "hoa":
            return "hoa"
        # Nếu người chơi nhập 3 hoặc tai thì trả về mã chuẩn "tai"
        elif lua_chon == "3" or lua_chon == "tai":
            return "tai"
        # Trường hợp nhập sai các giá trị trên thì báo lỗi và cho nhập lại
        else:
            print("  [Lỗi] Lựa chọn không hợp lệ! Vui lòng nhập 1, 2, 3 hoặc xiu, hoa, tai.")


def tao_ban_ghi_lich_su(che_do, lua_chon, ket_qua, tien_cuoc, thang, tien_thay_doi, so_du_sau):
    """
    Làm gì: Tạo một từ điển (dict) lưu đầy đủ thông tin của một ván chơi.
    Đầu vào: Tên chế độ, lựa chọn của người chơi, 3 số quay ra, tiền cược,
             kết quả thắng/thua, số tiền lời/lỗ và số dư sau ván.
    Trả về: Một dict chứa thông tin ván chơi để thêm vào danh sách lịch sử.
    """
    # Tạo dictionary lưu từng trường thông tin rõ nghĩa của ván vừa chơi
    ban_ghi = {
        "che_do": che_do,
        "lua_chon": lua_chon,
        "ket_qua": ket_qua,
        "tien_cuoc": tien_cuoc,
        "thang": thang,
        "tien_thay_doi": tien_thay_doi,
        "so_du_sau": so_du_sau,
    }
    # Trả về bản ghi vừa tạo
    return ban_ghi


def hien_thi_lich_su(lich_su):
    """
    Làm gì: In ra danh sách toàn bộ các ván đã chơi và thống kê số ván thắng/thua.
    Đầu vào: lich_su (list chứa các dict ván chơi).
    Trả về: Không trả về giá trị.
    """
    # In tiêu đề cho mục lịch sử chơi
    in_tieu_de("LỊCH SỬ CÁC VÁN CHƠI")
    # Kiểm tra nếu danh sách lịch sử rỗng thì thông báo chưa có ván nào
    if len(lich_su) == 0:
        print("  Bạn chưa chơi ván nào trong phiên này.")
        return
    # Khởi tạo biến đếm số ván thắng bắt đầu từ 0
    so_van_thang = 0
    # Khởi tạo biến đếm số ván thua bắt đầu từ 0
    so_van_thua = 0
    # Khởi tạo biến đánh số thứ tự ván chơi bắt đầu từ 1
    so_thu_tu = 1
    # Duyệt qua từng bản ghi ván chơi trong danh sách lịch sử
    for van in lich_su:
        # Xác định chữ trạng thái và cập nhật biến đếm thắng/thua
        if van["thang"]:
            trang_thai = "THẮNG"
            so_van_thang = so_van_thang + 1
            chuoi_thay_doi = "+" + dinh_dang_tien(van["tien_thay_doi"])
        else:
            trang_thai = "THUA"
            so_van_thua = so_van_thua + 1
            chuoi_thay_doi = "-" + dinh_dang_tien(abs(van["tien_thay_doi"]))
        # In chi tiết thông tin từng ván chơi trên hai dòng gọn gàng
        print(f"  Ván {so_thu_tu} | {van['che_do']} | Chọn: {van['lua_chon']} | Quay ra: {van['ket_qua']}")
        print(f"         Cược: {dinh_dang_tien(van['tien_cuoc'])} | {trang_thai} ({chuoi_thay_doi}) | Số dư: {dinh_dang_tien(van['so_du_sau'])}")
        # Tăng số thứ tự lên 1 cho ván tiếp theo
        so_thu_tu = so_thu_tu + 1
    # In đường kẻ ngăn cách trước phần thống kê tổng
    in_duong_ke()
    # In tổng số ván đã chơi, số ván thắng và số ván thua
    print(f"  Tổng số ván: {len(lich_su)} | Thắng: {so_van_thang} | Thua: {so_van_thua}")
