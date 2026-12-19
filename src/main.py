"""
File: src/main.py
Nhiệm vụ: Chương trình chính điều khiển giao diện Console và luồng menu
          của trò chơi Xổ số Bingo (Chức năng 1, 2, 3, 4, 5, 6 và 0).
Người phụ trách: Nguyễn Hoài Ân (Nhóm 8 - Lớp 26CT112 - Đề tài 10).
Kiến thức Python sử dụng: import module tự viết, def, while True, if/elif/else,
                          break, continue, print(), list, dict.
"""

# Nạp module game_logic chứa các hàm xử lý luật chơi Bingo
import game_logic
# Nạp module utils chứa các hàm nhập liệu an toàn, định dạng tiền và hiển thị lịch sử
import utils


def hien_thi_menu(so_du):
    """
    Làm gì: In ra menu chính gồm 7 lựa chọn (CN 1-6 và CN 0) cùng số dư hiện tại.
    Đầu vào: so_du (số dư tài khoản hiện có).
    Trả về: Không trả về giá trị.
    """
    # In tiêu đề menu chính của trò chơi
    utils.in_tieu_de("TRÒ CHƠI XỔ SỐ BINGO - NHÓM 8 (ĐỀ TÀI 10)")
    # Hiển thị số dư tài khoản hiện tại được định dạng dấu phẩy
    print(f"  Số dư hiện tại: {utils.dinh_dang_tien(so_du)}")
    # In đường kẻ phân cách phần số dư và danh sách chức năng
    utils.in_duong_ke()
    # Liệt kê đầy đủ các chức năng theo yêu cầu đề tài
    print("  1. Chơi Bingo 1 số (Thưởng x2 tiền cược)")
    print("  2. Chơi 2 số trùng nhau (Thưởng x3 tiền cược)")
    print("  3. Chơi Lớn / Nhỏ / Hòa (Thưởng +50% tiền cược)")
    print("  4. Xem số tiền hiện có trong tài khoản")
    print("  5. Xem lịch sử chơi & thống kê thắng/thua")
    print("  6. Nạp thêm tiền vào tài khoản")
    print("  0. Thoát chương trình & xem tổng kết phiên chơi")
    # In đường kẻ đóng khung menu
    utils.in_duong_ke()


def kiem_tra_het_tien(so_du):
    """
    Làm gì: Kiểm tra nếu số dư <= 0 thì thông báo chặn đặt cược và gợi ý nạp tiền/thoát.
    Đầu vào: so_du (số dư hiện tại).
    Trả về: True nếu hết tiền (cần chặn cược), False nếu vẫn còn tiền chơi.
    """
    # Kiểm tra điều kiện số dư đã về 0 hoặc nhỏ hơn 0 hay chưa
    if so_du <= 0:
        # In cảnh báo không cho phép đặt cược khi hết tiền
        print("  [Cảnh báo] Tài khoản của bạn hiện đã hết tiền (0 VNĐ)!")
        # Gợi ý người chơi chọn chức năng 6 để nạp thêm hoặc 0 để thoát
        print("  -> Vui lòng chọn [6] Nạp thêm tiền hoặc [0] Thoát chương trình.")
        # Trả về True để báo hiệu phải chặn lượt cược
        return True
    # Nếu vẫn còn tiền (> 0) thì trả về False để cho phép chơi tiếp
    return False


def in_tong_ket_phien(tong_ket):
    """
    Làm gì: In bảng tổng kết chi tiết phiên chơi khi người dùng chọn Thoát (CN 0).
    Đầu vào: tong_ket (dict kết quả trả về từ hàm game_logic.tinh_tong_ket).
    Trả về: Không trả về giá trị.
    """
    # In tiêu đề bảng tổng kết phiên chơi
    utils.in_tieu_de("TỔNG KẾT PHIÊN CHƠI XỔ SỐ BINGO")
    # In vốn khởi tạo ban đầu
    print(f"  Vốn ban đầu     : {utils.dinh_dang_tien(tong_ket['von_ban_dau'])}")
    # In tổng số tiền đã nạp thêm trong phiên
    print(f"  Tổng nạp thêm   : {utils.dinh_dang_tien(tong_ket['tong_nap_them'])}")
    # In tổng số vốn đã bỏ vào
    print(f"  Tổng vốn bỏ vào : {utils.dinh_dang_tien(tong_ket['tong_von'])}")
    # In số dư cuối cùng còn lại khi thoát
    print(f"  Số dư cuối cùng : {utils.dinh_dang_tien(tong_ket['so_du_cuoi'])}")
    # Kiểm tra lãi/lỗ để in kèm dấu '+' hoặc '-' rõ ràng
    if tong_ket["lai_lo"] > 0:
        print(f"  Kết quả phiên   : LÃI +{utils.dinh_dang_tien(tong_ket['lai_lo'])}")
    elif tong_ket["lai_lo"] < 0:
        print(f"  Kết quả phiên   : LỖ -{utils.dinh_dang_tien(abs(tong_ket['lai_lo']))}")
    else:
        print("  Kết quả phiên   : HÒA VỐN (0 VNĐ)")
    # In thống kê số ván chơi, số ván thắng và số ván thua
    print(f"  Thống kê ván    : {tong_ket['tong_so_van']} ván (Thắng: {tong_ket['so_van_thang']} | Thua: {tong_ket['so_van_thua']})")
    # In đường kẻ kết thúc và lời chào tạm biệt
    utils.in_duong_ke()
    print("  Cảm ơn bạn đã tham gia trò chơi Xổ số Bingo! Hẹn gặp lại.")


def chay_chuong_trinh():
    """
    Làm gì: Chạy vòng lặp chính của trò chơi từ lúc nạp vốn đầu tiên đến khi thoát.
    Đầu vào: Không có.
    Trả về: Không trả về giá trị.
    """
    # In tiêu đề chào mừng khi bắt đầu mở chương trình
    utils.in_tieu_de("CHÀO MỪNG ĐẾN VỚI TRÒ CHƠI XỔ SỐ BINGO")
    # Yêu cầu người chơi nhập số tiền vốn ban đầu (> 0), tự động bắt lỗi nhập sai
    von_ban_dau = utils.nhap_so_nguyen_duong("Nhập số tiền ban đầu để bắt đầu chơi (VNĐ): ")
    # Gán số dư hiện tại ban đầu bằng vốn người chơi vừa nhập
    so_du = von_ban_dau
    # Khởi tạo biến lưu tổng số tiền nạp thêm trong suốt phiên chơi
    tong_nap_them = 0
    # Khởi tạo danh sách rỗng để lưu lịch sử tất cả các ván đã chơi
    lich_su = []
    # Thông báo khởi tạo tài khoản thành công
    print(f"  Khởi tạo tài khoản thành công! Số dư ban đầu: {utils.dinh_dang_tien(so_du)}")

    # Vòng lặp chính giữ chương trình chạy liên tục cho tới khi người chơi chọn 0
    while True:
        # In dòng trống cho dễ nhìn rồi hiển thị menu chính
        print()
        hien_thi_menu(so_du)
        # Yêu cầu người chơi chọn một chức năng từ 0 đến 6
        lua_chon = utils.nhap_so_trong_khoang("Chọn chức năng (0-6): ", 0, 6)

        # Xử lý Chức năng 1: Chơi Bingo 1 số
        if lua_chon == 1:
            # Chặn đặt cược nếu tài khoản đã về 0 VNĐ
            if kiem_tra_het_tien(so_du):
                continue
            # In tiêu đề chức năng 1
            utils.in_tieu_de("CHỨC NĂNG 1: BINGO 1 SỐ (THƯỞNG X2)")
            # Nhập 1 số dự đoán trong đoạn 0 đến 9
            so_chon = utils.nhap_so_trong_khoang("Chọn 1 số may mắn (0-9): ", 0, 9)
            # Nhập số tiền đặt cược hợp lệ trong phạm vi số dư
            tien_cuoc = utils.nhap_tien_cuoc(so_du)
            # Gọi hàm xử lý logic Chức năng 1
            kq = game_logic.choi_bingo_1_so(so_du, so_chon, tien_cuoc)
            # Cập nhật số dư hiện tại bằng số dư mới sau ván chơi
            so_du = kq["so_du_moi"]
            # In 3 số quay ra, thông báo thắng/thua và số dư mới
            print(f"  -> Kết quả quay 3 số: {kq['ket_qua']}")
            print(f"  -> {kq['thong_bao']}")
            print(f"  -> Số dư hiện tại: {utils.dinh_dang_tien(so_du)}")
            # Tạo bản ghi lịch sử cho ván chơi vừa xong và thêm vào danh sách lich_su
            ban_ghi = utils.tao_ban_ghi_lich_su(
                "CN1 - Bingo 1 số",
                str(so_chon),
                kq["ket_qua"],
                tien_cuoc,
                kq["thang"],
                kq["tien_thay_doi"],
                so_du,
            )
            lich_su.append(ban_ghi)

        # Xử lý Chức năng 2: Chơi 2 số trùng nhau
        elif lua_chon == 2:
            # Chặn đặt cược nếu số dư hiện tại là 0 VNĐ
            if kiem_tra_het_tien(so_du):
                continue
            # In tiêu đề chức năng 2
            utils.in_tieu_de("CHỨC NĂNG 2: 2 SỐ TRÙNG NHAU (THƯỞNG X3)")
            # Nhập số người chơi dự đoán sẽ xuất hiện ít nhất 2 lần
            so_chon = utils.nhap_so_trong_khoang("Chọn 1 số may mắn (0-9): ", 0, 9)
            # Nhập số tiền cược hợp lệ
            tien_cuoc = utils.nhap_tien_cuoc(so_du)
            # Gọi hàm xử lý logic Chức năng 2
            kq = game_logic.choi_2_so_trung(so_du, so_chon, tien_cuoc)
            # Cập nhật số dư mới sau ván chơi
            so_du = kq["so_du_moi"]
            # Hiển thị kết quả quay số, thông báo và số dư mới
            print(f"  -> Kết quả quay 3 số: {kq['ket_qua']}")
            print(f"  -> {kq['thong_bao']}")
            print(f"  -> Số dư hiện tại: {utils.dinh_dang_tien(so_du)}")
            # Lưu bản ghi ván chơi vào lịch sử
            ban_ghi = utils.tao_ban_ghi_lich_su(
                "CN2 - 2 số trùng",
                str(so_chon),
                kq["ket_qua"],
                tien_cuoc,
                kq["thang"],
                kq["tien_thay_doi"],
                so_du,
            )
            lich_su.append(ban_ghi)

        # Xử lý Chức năng 3: Chơi Lớn / Nhỏ / Hòa
        elif lua_chon == 3:
            # Chặn đặt cược nếu tài khoản đã hết tiền
            if kiem_tra_het_tien(so_du):
                continue
            # In tiêu đề chức năng 3
            utils.in_tieu_de("CHỨC NĂNG 3: LỚN / NHỎ / HÒA (THƯỞNG +50%)")
            # Cho người chơi chọn cửa Xỉu, Hòa hoặc Tài
            cua_chon = utils.nhap_cua_lon_nho_hoa()
            # Nhập số tiền đặt cược hợp lệ
            tien_cuoc = utils.nhap_tien_cuoc(so_du)
            # Gọi hàm xử lý logic Chức năng 3
            kq = game_logic.choi_lon_nho_hoa(so_du, cua_chon, tien_cuoc)
            # Cập nhật số dư mới sau ván chơi
            so_du = kq["so_du_moi"]
            # Hiển thị 3 số quay ra, tổng 3 số, thông báo thắng/thua và số dư mới
            print(f"  -> Kết quả quay 3 số: {kq['ket_qua']} (Tổng = {kq['tong']})")
            print(f"  -> {kq['thong_bao']}")
            print(f"  -> Số dư hiện tại: {utils.dinh_dang_tien(so_du)}")
            # Tạo và lưu bản ghi ván chơi vào danh sách lịch sử
            ban_ghi = utils.tao_ban_ghi_lich_su(
                "CN3 - Lớn/Nhỏ/Hòa",
                cua_chon.upper(),
                kq["ket_qua"],
                tien_cuoc,
                kq["thang"],
                kq["tien_thay_doi"],
                so_du,
            )
            lich_su.append(ban_ghi)

        # Xử lý Chức năng 4: Xem số tiền hiện có
        elif lua_chon == 4:
            # In tiêu đề mục xem số dư
            utils.in_tieu_de("THÔNG TIN SỐ DƯ TÀI KHOẢN")
            # In số dư hiện có theo định dạng dấu phẩy hàng nghìn
            print(f"  Số tiền hiện có trong tài khoản: {utils.dinh_dang_tien(so_du)}")

        # Xử lý Chức năng 5: Xem lịch sử chơi
        elif lua_chon == 5:
            # Gọi hàm hiển thị toàn bộ lịch sử và thống kê thắng/thua
            utils.hien_thi_lich_su(lich_su)

        # Xử lý Chức năng 6: Nạp thêm tiền
        elif lua_chon == 6:
            # In tiêu đề mục nạp tiền
            utils.in_tieu_de("NẠP THÊM TIỀN VÀO TÀI KHOẢN")
            # Nhập số tiền muốn nạp thêm (> 0)
            so_tien_nap = utils.nhap_so_nguyen_duong("Nhập số tiền muốn nạp thêm (VNĐ): ")
            # Gọi hàm nap_tien để cập nhật số dư mới
            so_du = game_logic.nap_tien(so_du, so_tien_nap)
            # Cộng dồn vào biến tổng nạp thêm để tính lãi/lỗ khi thoát
            tong_nap_them = tong_nap_them + so_tien_nap
            # In xác nhận nạp tiền thành công và số dư mới
            print(f"  -> Đã nạp thành công {utils.dinh_dang_tien(so_tien_nap)}!")
            print(f"  -> Số dư mới: {utils.dinh_dang_tien(so_du)}")

        # Xử lý Chức năng 0: Thoát chương trình & in tổng kết
        elif lua_chon == 0:
            # Tính toàn bộ số liệu tổng kết phiên chơi
            tong_ket = game_logic.tinh_tong_ket(von_ban_dau, tong_nap_them, so_du, lich_su)
            # In bảng tổng kết chi tiết ra màn hình
            in_tong_ket_phien(tong_ket)
            # Thoát khỏi vòng lặp while True để kết thúc chương trình
            break


# Chỉ chạy chương trình chính khi file này được chạy trực tiếp bằng lệnh python src/main.py
if __name__ == "__main__":
    chay_chuong_trinh()
