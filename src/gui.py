"""
File: src/gui.py
Nhiệm vụ: Tạo giao diện đồ họa (GUI) trực quan bằng thư viện tkinter có sẵn
          trong Python để trình bày và quay video demo trò chơi Xổ số Bingo.
Người phụ trách: Nhóm 8 - Lớp 26CT112 - Đề tài 10.
Kiến thức Python sử dụng: import random, tkinter (Tk, Frame, Label, Entry, Button,
                          Radiobutton, Listbox, Scrollbar, messagebox), def, global,
                          if/elif/else, for, list, dict, try / except ValueError.
"""

# Nạp thư viện random để tạo hiệu ứng nhảy số ngẫu nhiên khi đang quay bóng
import random
# Nạp thư viện tkinter có sẵn trong Python để vẽ cửa sổ và các nút bấm
import tkinter as tk
# Nạp hộp thoại cảnh báo và thông báo từ tkinter
from tkinter import messagebox

# Nạp module game_logic chứa toàn bộ luật chơi Bingo (không chỉnh sửa file cũ)
import game_logic
# Nạp module utils chứa hàm định dạng tiền VNĐ và tạo bản ghi lịch sử
import utils

# ==================== BẢNG MÀU GIAO DIỆN ====================
# Màu xanh navy chủ đạo cho tiêu đề và nút nhấn chính
MAU_NAVY = "#1B365D"
# Màu nền sáng dịu mắt cho toàn bộ cửa sổ
MAU_NEN = "#F4F7FA"
# Màu trắng cho các khung thẻ nội dung
MAU_THE = "#FFFFFF"
# Màu viền xám xanh nhẹ để phân tách các khung
MAU_VIEN = "#CBD5E1"
# Màu xanh lá đậm cho trạng thái thắng và số dư
MAU_XANH_LA = "#16A34A"
# Màu nền xanh lá nhạt cho quả bóng trúng thưởng
MAU_NEN_THANG = "#DCFCE7"
# Màu đỏ cho trạng thái thua hoặc nút thoát
MAU_DO = "#DC2626"
# Màu nền đỏ nhạt cho quả bóng khi thua ở CN3
MAU_NEN_THUA = "#FEE2E2"
# Màu vàng hổ phách nổi bật khi bóng đang quay
MAU_VANG = "#F59E0B"
# Màu nền vàng nhạt cho quả bóng đang nhảy số
MAU_NEN_QUAY = "#FEF3C7"
# Màu chữ tối chính dễ đọc trên màn hình chiếu
MAU_CHU = "#1E293B"
# Màu chữ phụ cho ghi chú
MAU_CHU_PHU = "#475569"

# ==================== BIẾN TRẠNG THÁI TOÀN CỤC ====================
# Vốn ban đầu mặc định 100,000 VNĐ để mở lên có thể demo quay ngay
von_ban_dau = 100000
# Số dư hiện tại trong tài khoản người chơi
so_du = 100000
# Tổng số tiền người chơi đã nạp thêm trong phiên
tong_nap_them = 0
# Danh sách lịch sử các ván đã chơi (list chứa dict từ utils.tao_ban_ghi_lich_su)
lich_su = []
# Cờ kiểm tra xem hiệu ứng quay bóng có đang chạy hay không (tránh bấm trùng)
dang_quay = False
# Đếm số khung hình đã chạy trong hiệu ứng quay bóng (~0.5 giây)
buoc_quay_hien_tai = 0
# Lưu tạm kết quả thật của ván đang quay để hiển thị sau khi hết hiệu ứng
du_lieu_van_cho = None


def cap_nhat_so_du_len_man_hinh():
    """
    Làm gì: Cập nhật lại nhãn hiển thị số dư hiện tại theo định dạng VNĐ.
    Đầu vào: Không có (dùng biến toàn cục so_du).
    Trả về: Không trả về giá trị.
    """
    # Định dạng số dư có dấu phẩy hàng nghìn nhờ hàm utils.dinh_dang_tien
    chuoi_so_du = utils.dinh_dang_tien(so_du)
    # Đổi màu chữ sang đỏ nếu số dư về 0, ngược lại hiển thị màu xanh lá nổi bật
    if so_du <= 0:
        nhan_so_du.config(text=chuoi_so_du, fg=MAU_DO)
    else:
        nhan_so_du.config(text=chuoi_so_du, fg=MAU_XANH_LA)


def cap_nhat_thong_ke_lich_su():
    """
    Làm gì: Đếm lại số ván thắng/thua trong lich_su và hiển thị phía dưới Listbox.
    Đầu vào: Không có (dùng biến toàn cục lich_su).
    Trả về: Không trả về giá trị.
    """
    # Khởi tạo biến đếm số ván thắng và số ván thua
    so_thang = 0
    so_thua = 0
    # Duyệt từng bản ghi ván chơi để cộng dồn số ván thắng và thua
    for van in lich_su:
        if van["thang"]:
            so_thang = so_thang + 1
        else:
            so_thua = so_thua + 1
    # Cập nhật nội dung nhãn thống kê dưới bảng lịch sử
    nhan_thong_ke.config(
        text=f"Tổng: {len(lich_su)} ván  |  Thắng: {so_thang}  |  Thua: {so_thua}"
    )


def dat_lai_3_qua_bong():
    """
    Làm gì: Đưa 3 quả bóng quay số về trạng thái dấu '?' ban đầu.
    Đầu vào: Không có.
    Trả về: Không trả về giá trị.
    """
    # Duyệt qua từng nhãn bóng trong danh sách 3 bóng để đặt lại chữ và màu nền
    for bong in danh_sach_bong:
        bong.config(text="?", bg="#E2E8F0", fg=MAU_NAVY)


def cap_nhat_khu_vuc_chon():
    """
    Làm gì: Ẩn/hiện khu vực chọn số (0-9) hoặc chọn cửa (Xỉu/Hòa/Tài) theo chế độ đang chọn.
    Đầu vào: Không có (đọc từ bien_che_do).
    Trả về: Không trả về giá trị.
    """
    # Lấy mã chế độ hiện tại (1, 2 hoặc 3) từ Radiobutton
    che_do = bien_che_do.get()
    # Nếu chọn chế độ 1 (Bingo 1 số) hoặc 2 (2 số trùng) thì hiện ô chọn số 0-9
    if che_do == 1 or che_do == 2:
        khung_chon_cua.pack_forget()
        khung_chon_so.pack(fill="both", expand=True)
    # Nếu chọn chế độ 3 (Lớn/Nhỏ/Hòa) thì hiện 3 nút chọn Xỉu / Hòa / Tài
    else:
        khung_chon_so.pack_forget()
        khung_chon_cua.pack(fill="both", expand=True)


def gan_tien_cuoc_nhanh(so_tien):
    """
    Làm gì: Điền nhanh một mức tiền cược vào ô nhập Tiền cược.
    Đầu vào: so_tien (số nguyên tiền cược muốn điền).
    Trả về: Không trả về giá trị.
    """
    # Xóa nội dung cũ đang có trong ô nhập tiền cược
    o_nhap_cuoc.delete(0, tk.END)
    # Chèn số tiền mới vào ô nhập tiền cược
    o_nhap_cuoc.insert(0, str(so_tien))


def chon_cuoc_10k():
    """Làm gì: Nút bấm chọn nhanh mức cược 10,000 VNĐ."""
    # Gọi hàm điền nhanh số 10000 vào ô tiền cược
    gan_tien_cuoc_nhanh(10000)


def chon_cuoc_20k():
    """Làm gì: Nút bấm chọn nhanh mức cược 20,000 VNĐ."""
    # Gọi hàm điền nhanh số 20000 vào ô tiền cược
    gan_tien_cuoc_nhanh(20000)


def chon_cuoc_50k():
    """Làm gì: Nút bấm chọn nhanh mức cược 50,000 VNĐ."""
    # Gọi hàm điền nhanh số 50000 vào ô tiền cược
    gan_tien_cuoc_nhanh(50000)


def chon_cuoc_all_in():
    """Làm gì: Nút bấm điền toàn bộ số dư hiện có (All-in) vào ô tiền cược."""
    # Kiểm tra nếu hết tiền thì cảnh báo, ngược lại điền toàn bộ so_du
    if so_du <= 0:
        messagebox.showwarning("Hết tiền", "Tài khoản đang có 0 VNĐ! Hãy nạp thêm tiền trước.")
        return
    gan_tien_cuoc_nhanh(so_du)


def xu_ly_nap_tien():
    """
    Làm gì: Đọc số tiền từ ô tài khoản, kiểm tra lỗi và nạp thêm vào số dư.
    Đầu vào: Không có (đọc từ ô o_nhap_tien_tk).
    Trả về: Không trả về giá trị.
    """
    # Khai báo dùng biến toàn cục so_du và tong_nap_them để cập nhật giá trị mới
    global so_du
    global tong_nap_them
    # Không cho nạp tiền khi bóng đang quay dở
    if dang_quay:
        return
    # Lấy chuỗi người dùng nhập và xóa khoảng trắng thừa
    chuoi_nhap = o_nhap_tien_tk.get().strip()
    # Bắt lỗi nếu người dùng nhập chữ hoặc bỏ trống
    try:
        so_tien_nap = int(chuoi_nhap)
    except ValueError:
        messagebox.showwarning("Lỗi nhập liệu", "Vui lòng nhập số tiền nạp là số nguyên dương!")
        return
    # Gọi hàm game_logic.nap_tien để kiểm tra (> 0) và cộng vào số dư
    try:
        so_du = game_logic.nap_tien(so_du, so_tien_nap)
    except ValueError as loi:
        messagebox.showwarning("Lỗi nạp tiền", str(loi))
        return
    # Cộng dồn vào biến tổng tiền đã nạp thêm
    tong_nap_them = tong_nap_them + so_tien_nap
    # Cập nhật số dư hiển thị trên màn hình
    cap_nhat_so_du_len_man_hinh()
    # Hiển thị thông báo nạp tiền thành công ngay thanh trạng thái
    nhan_ket_qua.config(
        text=f"Đã nạp thêm {utils.dinh_dang_tien(so_tien_nap)} thành công!",
        fg=MAU_XANH_LA,
    )


def xu_ly_dat_von_choi_moi():
    """
    Làm gì: Đặt lại vốn ban đầu từ ô nhập tài khoản và làm mới toàn bộ phiên chơi.
    Đầu vào: Không có (đọc từ ô o_nhap_tien_tk).
    Trả về: Không trả về giá trị.
    """
    # Khai báo dùng các biến toàn cục để thiết lập lại phiên chơi mới
    global von_ban_dau
    global so_du
    global tong_nap_them
    global lich_su
    # Chặn thao tác nếu đang quay bóng
    if dang_quay:
        return
    # Đọc số tiền vốn muốn khởi tạo từ ô nhập
    chuoi_nhap = o_nhap_tien_tk.get().strip()
    # Kiểm tra định dạng số nguyên bằng try/except
    try:
        von_moi = int(chuoi_nhap)
    except ValueError:
        messagebox.showwarning("Lỗi nhập liệu", "Vui lòng nhập vốn ban đầu là số nguyên dương (> 0)!")
        return
    # Kiểm tra vốn mới phải lớn hơn 0
    if von_moi <= 0:
        messagebox.showwarning("Lỗi vốn ban đầu", "Số tiền vốn ban đầu phải lớn hơn 0 VNĐ!")
        return
    # Cập nhật lại toàn bộ trạng thái cho phiên chơi mới
    von_ban_dau = von_moi
    so_du = von_moi
    tong_nap_them = 0
    lich_su = []
    # Xóa sạch các dòng cũ trong khung Listbox lịch sử
    hop_lich_su.delete(0, tk.END)
    # Đặt lại 3 quả bóng, số dư và thống kê
    dat_lai_3_qua_bong()
    cap_nhat_so_du_len_man_hinh()
    cap_nhat_thong_ke_lich_su()
    # Hiện thông báo đã khởi tạo phiên mới
    nhan_ket_qua.config(
        text=f"Bắt đầu phiên mới với vốn {utils.dinh_dang_tien(von_ban_dau)}. Chúc bạn may mắn!",
        fg=MAU_NAVY,
    )


def bat_dau_quay_so():
    """
    Làm gì: Kiểm tra dữ liệu cược, gọi game_logic tính kết quả và kích hoạt hiệu ứng quay ~0.5s.
    Đầu vào: Không có (đọc trực tiếp từ các widget trên giao diện).
    Trả về: Không trả về giá trị.
    """
    # Khai báo các biến toàn cục dùng cho trạng thái quay
    global dang_quay
    global buoc_quay_hien_tai
    global du_lieu_van_cho
    # Nếu bóng đang quay thì bỏ qua cú bấm thừa
    if dang_quay:
        return
    # Chặn đặt cược nếu tài khoản đã hết tiền (<= 0 VNĐ)
    if so_du <= 0:
        messagebox.showwarning(
            "Hết tiền trong tài khoản",
            "Số dư của bạn hiện là 0 VNĐ!\nVui lòng nạp thêm tiền hoặc bấm 'Đặt vốn / Chơi mới'.",
        )
        return
    # Đọc và kiểm tra tiền cược bằng try / except ValueError
    chuoi_cuoc = o_nhap_cuoc.get().strip()
    try:
        tien_cuoc = int(chuoi_cuoc)
    except ValueError:
        messagebox.showwarning("Lỗi tiền cược", "Tiền cược phải là số nguyên (không nhập chữ hoặc bỏ trống)!")
        return
    # Kiểm tra tiền cược phải lớn hơn 0
    if tien_cuoc <= 0:
        messagebox.showwarning("Lỗi tiền cược", "Tiền cược phải lớn hơn 0 VNĐ!")
        return
    # Kiểm tra tiền cược không được vượt quá số dư hiện có
    if tien_cuoc > so_du:
        messagebox.showwarning(
            "Không đủ số dư",
            f"Tiền cược ({utils.dinh_dang_tien(tien_cuoc)}) vượt quá số dư hiện có ({utils.dinh_dang_tien(so_du)})!",
        )
        return

    # Lấy chế độ chơi đang chọn (1, 2 hoặc 3)
    che_do = bien_che_do.get()
    # Gọi đúng hàm logic tương ứng trong src/game_logic.py
    if che_do == 1 or che_do == 2:
        # Đọc số người chơi dự đoán (0-9) và kiểm tra lỗi nhập chữ/bỏ trống
        chuoi_so = o_nhap_so.get().strip()
        try:
            so_chon = int(chuoi_so)
        except ValueError:
            messagebox.showwarning("Lỗi số chọn", "Vui lòng nhập một số nguyên từ 0 đến 9!")
            return
        # Gọi hàm nghiệp vụ CN1 hoặc CN2 trong game_logic
        try:
            if che_do == 1:
                ket_qua_logic = game_logic.choi_bingo_1_so(so_du, so_chon, tien_cuoc)
                ten_che_do = "CN1-Bingo1"
            else:
                ket_qua_logic = game_logic.choi_2_so_trung(so_du, so_chon, tien_cuoc)
                ten_che_do = "CN2-2Trung"
        except ValueError as loi:
            messagebox.showwarning("Lỗi dữ liệu", str(loi))
            return
        # Lưu thông tin lựa chọn của người chơi để hiển thị và ghi lịch sử
        lua_chon_hien_thi = str(so_chon)
        so_can_to_mau = so_chon
    else:
        # Lấy cửa đã chọn (xiu / hoa / tai) ở Chức năng 3
        cua_chon = bien_cua.get()
        # Gọi hàm choi_lon_nho_hoa trong game_logic
        try:
            ket_qua_logic = game_logic.choi_lon_nho_hoa(so_du, cua_chon, tien_cuoc)
        except ValueError as loi:
            messagebox.showwarning("Lỗi dữ liệu", str(loi))
            return
        ten_che_do = "CN3-TàiXỉu"
        lua_chon_hien_thi = cua_chon.upper()
        so_can_to_mau = None

    # Lưu toàn bộ dữ liệu ván vừa quay vào biến chờ để hiện sau khi chạy xong hiệu ứng bóng
    du_lieu_van_cho = {
        "che_do": che_do,
        "ten_che_do": ten_che_do,
        "lua_chon": lua_chon_hien_thi,
        "so_can_to_mau": so_can_to_mau,
        "tien_cuoc": tien_cuoc,
        "ket_qua_logic": ket_qua_logic,
    }
    # Bật cờ đang quay, khóa nút bấm và bắt đầu chạy 8 khung hình (~0.52 giây)
    dang_quay = True
    buoc_quay_hien_tai = 0
    nut_quay.config(state="disabled", text="ĐANG QUAY SỐ...")
    nhan_ket_qua.config(text="Đang quay ngẫu nhiên 3 quả bóng Bingo...", fg=MAU_VANG)
    chay_hieu_ung_quay()


def chay_hieu_ung_quay():
    """
    Làm gì: Tạo hiệu ứng 3 quả bóng nhảy số nhanh trong khoảng 0.5 giây bằng root.after().
    Đầu vào: Không có (dùng buoc_quay_hien_tai).
    Trả về: Không trả về giá trị.
    """
    # Khai báo dùng biến đếm khung hình toàn cục
    global buoc_quay_hien_tai
    # Nếu chưa đủ 8 nhịp nhảy thì tiếp tục đổi số ngẫu nhiên trên 3 quả bóng
    if buoc_quay_hien_tai < 8:
        for bong in danh_sach_bong:
            so_ao = random.randint(0, 9)
            bong.config(text=str(so_ao), bg=MAU_NEN_QUAY, fg=MAU_NAVY)
        # Tăng số nhịp lên 1 và hẹn chạy lại sau 65 mili-giây (8 x 65ms = 0.52 giây)
        buoc_quay_hien_tai = buoc_quay_hien_tai + 1
        cua_so.after(65, chay_hieu_ung_quay)
    else:
        # Khi kết thúc hiệu ứng thì chốt và hiển thị 3 số kết quả thật
        hien_thi_ket_qua_van()


def hien_thi_ket_qua_van():
    """
    Làm gì: Hiển thị 3 số kết quả thật, tô màu quả bóng trúng, cập nhật số dư và lịch sử.
    Đầu vào: Không có (đọc từ biến toàn cục du_lieu_van_cho).
    Trả về: Không trả về giá trị.
    """
    # Khai báo dùng biến toàn cục so_du và dang_quay để cập nhật
    global so_du
    global dang_quay
    # Lấy lại gói dữ liệu kết quả đã tính từ game_logic
    kq = du_lieu_van_cho["ket_qua_logic"]
    che_do = du_lieu_van_cho["che_do"]
    so_can_to_mau = du_lieu_van_cho["so_can_to_mau"]
    bo_ba_so = kq["ket_qua"]

    # Cập nhật số dư toàn cục bằng số dư mới sau ván chơi
    so_du = kq["so_du_moi"]

    # Hiển thị 3 con số thật lên 3 quả bóng và tô màu nổi bật các số trúng
    for chi_so in range(3):
        gia_tri_so = bo_ba_so[chi_so]
        bong = danh_sach_bong[chi_so]
        # Nếu là CN1/CN2 và số trên bóng trùng số người chơi chọn thì tô xanh lá sáng
        if (che_do == 1 or che_do == 2) and gia_tri_so == so_can_to_mau:
            bong.config(text=str(gia_tri_so), bg=MAU_NEN_THANG, fg=MAU_XANH_LA)
        # Nếu là CN3 thì tô xanh lá cả 3 bóng khi thắng, tô đỏ nhạt khi thua
        elif che_do == 3 and kq["thang"]:
            bong.config(text=str(gia_tri_so), bg=MAU_NEN_THANG, fg=MAU_XANH_LA)
        elif che_do == 3 and not kq["thang"]:
            bong.config(text=str(gia_tri_so), bg=MAU_NEN_THUA, fg=MAU_DO)
        # Các bóng bình thường còn lại giữ nền xanh xám sạch sẽ
        else:
            bong.config(text=str(gia_tri_so), bg="#E2E8F0", fg=MAU_NAVY)

    # Chuẩn bị chuỗi tiền lời/lỗ và màu sắc dòng thông báo kết quả
    if kq["thang"]:
        chuoi_loi_lo = "+" + utils.dinh_dang_tien(kq["tien_thay_doi"])
        mau_thong_bao = MAU_XANH_LA
        nhan_trang_thai = "THẮNG"
    else:
        chuoi_loi_lo = "-" + utils.dinh_dang_tien(abs(kq["tien_thay_doi"]))
        mau_thong_bao = MAU_DO
        nhan_trang_thai = "THUA"

    # Hiển thị thông báo kết quả rõ ràng bên dưới 3 quả bóng
    nhan_ket_qua.config(text=f"{kq['thong_bao']}  ({chuoi_loi_lo})", fg=mau_thong_bao)

    # Tạo bản ghi lịch sử chuẩn bằng hàm utils.tao_ban_ghi_lich_su và lưu vào lich_su
    ban_ghi = utils.tao_ban_ghi_lich_su(
        du_lieu_van_cho["ten_che_do"],
        du_lieu_van_cho["lua_chon"],
        bo_ba_so,
        du_lieu_van_cho["tien_cuoc"],
        kq["thang"],
        kq["tien_thay_doi"],
        so_du,
    )
    lich_su.append(ban_ghi)

    # Tạo dòng tóm tắt gọn gàng và thêm vào khung Listbox lịch sử bên phải
    so_van = len(lich_su)
    dong_ls = (
        f"#{so_van:02d} {du_lieu_van_cho['ten_che_do']} | Chọn:{du_lieu_van_cho['lua_chon']} "
        f"| KQ:{bo_ba_so} | {nhan_trang_thai} {chuoi_loi_lo}"
    )
    hop_lich_su.insert(tk.END, dong_ls)
    # Tự động cuộn Listbox xuống dòng mới nhất
    hop_lich_su.see(tk.END)

    # Cập nhật số dư và dòng thống kê thắng/thua trên màn hình
    cap_nhat_so_du_len_man_hinh()
    cap_nhat_thong_ke_lich_su()

    # Mở khóa lại nút QUAY SỐ BINGO cho lượt chơi tiếp theo
    dang_quay = False
    nut_quay.config(state="normal", text="QUAY SỐ BINGO")


def tong_ket_va_thoat():
    """
    Làm gì: Tính bảng tổng kết phiên chơi bằng game_logic.tinh_tong_ket, hiển thị hộp thoại rồi đóng cửa sổ.
    Đầu vào: Không có.
    Trả về: Không trả về giá trị.
    """
    # Gọi hàm tinh_tong_ket trong src/game_logic.py để lấy toàn bộ số liệu phiên chơi
    tk_phien = game_logic.tinh_tong_ket(von_ban_dau, tong_nap_them, so_du, lich_su)
    # Định dạng dòng lãi/lỗ rõ dấu '+' hoặc '-'
    if tk_phien["lai_lo"] > 0:
        dong_lai_lo = "LÃI +" + utils.dinh_dang_tien(tk_phien["lai_lo"])
    elif tk_phien["lai_lo"] < 0:
        dong_lai_lo = "LỖ -" + utils.dinh_dang_tien(abs(tk_phien["lai_lo"]))
    else:
        dong_lai_lo = "HÒA VỐN (0 VNĐ)"
    # Ghép nội dung hộp thoại tổng kết chi tiết
    noi_dung = (
        f"Vốn ban đầu     : {utils.dinh_dang_tien(tk_phien['von_ban_dau'])}\n"
        f"Tổng nạp thêm   : {utils.dinh_dang_tien(tk_phien['tong_nap_them'])}\n"
        f"Tổng vốn bỏ vào : {utils.dinh_dang_tien(tk_phien['tong_von'])}\n"
        f"Số dư cuối cùng : {utils.dinh_dang_tien(tk_phien['so_du_cuoi'])}\n"
        f"Kết quả phiên   : {dong_lai_lo}\n"
        f"Thống kê ván    : {tk_phien['tong_so_van']} ván "
        f"(Thắng: {tk_phien['so_van_thang']} | Thua: {tk_phien['so_van_thua']})\n\n"
        "Cảm ơn bạn đã trải nghiệm Trò chơi Xổ số Bingo - Nhóm 8!"
    )
    # Hiện hộp thoại thông báo tổng kết trước khi đóng cửa sổ
    messagebox.showinfo("Tổng kết phiên chơi Xổ số Bingo", noi_dung)
    # Đóng cửa sổ chính và kết thúc chương trình
    cua_so.destroy()


# ==================== KHỞI TẠO CỬA SỔ CHÍNH TKINTER ====================
# Tạo cửa sổ chính của ứng dụng
cua_so = tk.Tk()
# Đặt tiêu đề thanh trên cùng của cửa sổ
cua_so.title("Trò chơi Xổ số Bingo — Nhóm 8 (Đề tài 10 - Lớp 26CT112)")
# Đặt màu nền sáng dịu cho cửa sổ
cua_so.configure(bg=MAU_NEN)
# Mở khóa cho phép người dùng kéo giãn hoặc phóng to cửa sổ thoải mái
cua_so.resizable(True, True)
# Đặt kích thước tối thiểu để các nút bấm luôn hiển thị trọn vẹn
cua_so.minsize(860, 660)

# Tính toán kích thước mặc định 900x700 nhưng không vượt quá chiều cao màn hình - 60px
chieu_rong = 900
man_hinh_rong = cua_so.winfo_screenwidth()
man_hinh_cao = cua_so.winfo_screenheight()
gioi_han_cao = man_hinh_cao - 60
if 700 > gioi_han_cao:
    chieu_cao = gioi_han_cao
else:
    chieu_cao = 700
# Tính tọa độ căn giữa cửa sổ trên màn hình
vi_tri_x = int((man_hinh_rong - chieu_rong) / 2)
vi_tri_y = int((man_hinh_cao - chieu_cao) / 2)
if vi_tri_x < 0:
    vi_tri_x = 0
if vi_tri_y < 10:
    vi_tri_y = 10
# Áp dụng kích thước và vị trí căn giữa màn hình
cua_so.geometry(f"{chieu_rong}x{chieu_cao}+{vi_tri_x}+{vi_tri_y}")

# ==================== 1. KHUNG TIÊU ĐỀ (HEADER) ====================
# Tạo thanh tiêu đề nền xanh navy gọn gàng ở trên cùng
khung_header = tk.Frame(cua_so, bg=MAU_NAVY)
khung_header.pack(fill="x")
# Nhãn tiêu đề chính giữa thanh header
nhan_tieu_de = tk.Label(
    khung_header,
    text="TRÒ CHƠI XỔ SỐ BINGO — NHÓM 8 (ĐỀ TÀI 10 - LỚP 26CT112)",
    font=("Arial", 13, "bold"),
    bg=MAU_NAVY,
    fg="#FFFFFF",
    pady=10,
)
nhan_tieu_de.pack()

# ==================== 2. KHUNG TÀI KHOẢN & NẠP TIỀN ====================
# Tạo khung trắng chứa số dư hiện tại và các nút quản lý tiền
khung_tai_khoan = tk.Frame(cua_so, bg=MAU_THE, bd=1, relief="solid", padx=14, pady=7)
khung_tai_khoan.pack(fill="x", padx=16, pady=(8, 6))

# Bên trái khung tài khoản: nhãn mô tả và nhãn số dư cỡ lớn
khung_so_du = tk.Frame(khung_tai_khoan, bg=MAU_THE)
khung_so_du.pack(side="left")
tk.Label(
    khung_so_du,
    text="SỐ DƯ HIỆN TẠI:",
    font=("Arial", 9, "bold"),
    bg=MAU_THE,
    fg=MAU_CHU_PHU,
).pack(anchor="w")
nhan_so_du = tk.Label(
    khung_so_du,
    text=utils.dinh_dang_tien(so_du),
    font=("Arial", 17, "bold"),
    bg=MAU_THE,
    fg=MAU_XANH_LA,
)
nhan_so_du.pack(anchor="w")

# Bên phải khung tài khoản: ô nhập tiền + nút Nạp tiền + nút Đặt vốn / Chơi mới
khung_nut_tk = tk.Frame(khung_tai_khoan, bg=MAU_THE)
khung_nut_tk.pack(side="right")
tk.Label(
    khung_nut_tk,
    text="Số tiền (VNĐ):",
    font=("Arial", 10),
    bg=MAU_THE,
    fg=MAU_CHU,
).pack(side="left", padx=(0, 6))
# Ô nhập tiền dùng chung cho chức năng Nạp tiền hoặc Đặt vốn mới
o_nhap_tien_tk = tk.Entry(khung_nut_tk, font=("Arial", 11), width=12, justify="right")
o_nhap_tien_tk.insert(0, "50000")
o_nhap_tien_tk.pack(side="left", padx=(0, 8))
# Nút Nạp thêm tiền vào tài khoản
tk.Button(
    khung_nut_tk,
    text="Nạp tiền",
    font=("Arial", 10, "bold"),
    bg=MAU_XANH_LA,
    fg="#FFFFFF",
    padx=10,
    pady=3,
    cursor="hand2",
    command=xu_ly_nap_tien,
).pack(side="left", padx=(0, 6))
# Nút Đặt vốn ban đầu / Chơi phiên mới
tk.Button(
    khung_nut_tk,
    text="Đặt vốn / Chơi mới",
    font=("Arial", 10, "bold"),
    bg=MAU_NAVY,
    fg="#FFFFFF",
    padx=10,
    pady=3,
    cursor="hand2",
    command=xu_ly_dat_von_choi_moi,
).pack(side="left")

# ==================== 3. KHUNG GIỮA: 3 QUẢ BÓNG QUAY SỐ ====================
# Tạo khung hiển thị 3 quả bóng lớn và dòng thông báo kết quả
khung_bong = tk.Frame(cua_so, bg=MAU_THE, bd=1, relief="solid", padx=14, pady=8)
khung_bong.pack(fill="x", padx=16, pady=(0, 8))

# Nhãn nhỏ phía trên 3 quả bóng
tk.Label(
    khung_bong,
    text="KẾT QUẢ QUAY 3 SỐ NGẪU NHIÊN (0 – 9)",
    font=("Arial", 10, "bold"),
    bg=MAU_THE,
    fg=MAU_NAVY,
).pack(pady=(0, 5))

# Khung con xếp 3 quả bóng nằm ngang ở chính giữa
khung_hang_bong = tk.Frame(khung_bong, bg=MAU_THE)
khung_hang_bong.pack()

# Danh sách lưu 3 widget Label đại diện cho 3 quả bóng số
danh_sach_bong = []
# Dùng vòng lặp for tạo đúng 3 quả bóng giống nhau
for _ in range(3):
    qua_bong = tk.Label(
        khung_hang_bong,
        text="?",
        font=("Arial", 28, "bold"),
        width=4,
        height=1,
        bg="#E2E8F0",
        fg=MAU_NAVY,
        bd=3,
        relief="ridge",
        pady=4,
    )
    qua_bong.pack(side="left", padx=18)
    danh_sach_bong.append(qua_bong)

# Nhãn hiển thị thông báo kết quả thắng/thua ngay phía dưới 3 quả bóng
nhan_ket_qua = tk.Label(
    khung_bong,
    text="Chọn chế độ chơi, nhập mức cược rồi bấm 'QUAY SỐ BINGO' để bắt đầu!",
    font=("Arial", 10, "bold"),
    bg=MAU_THE,
    fg=MAU_CHU_PHU,
    pady=4,
)
nhan_ket_qua.pack()

# ==================== 4. KHUNG CHÍNH DƯỚI (TRÁI: CƯỢC | PHẢI: LỊCH SỬ) ====================
# Tạo khung chứa 2 cột trái và phải
khung_noi_dung = tk.Frame(cua_so, bg=MAU_NEN)
khung_noi_dung.pack(fill="both", expand=True, padx=16, pady=(0, 10))

# ---------- CỘT TRÁI: ĐIỀU KHIỂN ĐẶT CƯỢC ----------
khung_trai = tk.Frame(khung_noi_dung, bg=MAU_THE, bd=1, relief="solid", padx=14, pady=10)
khung_trai.pack(side="left", fill="both", expand=True, padx=(0, 8))

# Ghim cố định nút QUAY SỐ BINGO ở đáy khung trái trước để không bao giờ bị che khuất
nut_quay = tk.Button(
    khung_trai,
    text="QUAY SỐ BINGO",
    font=("Arial", 13, "bold"),
    bg=MAU_NAVY,
    fg="#FFFFFF",
    activebackground="#274C82",
    activeforeground="#FFFFFF",
    pady=9,
    cursor="hand2",
    command=bat_dau_quay_so,
)
nut_quay.pack(side="bottom", fill="x", pady=(8, 0))

# Nhãn tiêu đề phần chọn chế độ
tk.Label(
    khung_trai,
    text="1. CHỌN CHẾ ĐỘ CHƠI",
    font=("Arial", 10, "bold"),
    bg=MAU_THE,
    fg=MAU_NAVY,
).pack(anchor="w", pady=(0, 2))

# Biến lưu lựa chọn chế độ (1, 2 hoặc 3) cho 3 nút Radiobutton
bien_che_do = tk.IntVar(value=1)
# Nút chọn Chế độ 1: Bingo 1 số
tk.Radiobutton(
    khung_trai,
    text="Bingo 1 số (Thưởng x2 tiền cược)",
    variable=bien_che_do,
    value=1,
    font=("Arial", 10),
    bg=MAU_THE,
    fg=MAU_CHU,
    activebackground=MAU_THE,
    command=cap_nhat_khu_vuc_chon,
).pack(anchor="w", pady=1)
# Nút chọn Chế độ 2: 2 số trùng nhau
tk.Radiobutton(
    khung_trai,
    text="2 số trùng nhau (Thưởng x3 tiền cược)",
    variable=bien_che_do,
    value=2,
    font=("Arial", 10),
    bg=MAU_THE,
    fg=MAU_CHU,
    activebackground=MAU_THE,
    command=cap_nhat_khu_vuc_chon,
).pack(anchor="w", pady=1)
# Nút chọn Chế độ 3: Lớn / Nhỏ / Hòa
tk.Radiobutton(
    khung_trai,
    text="Lớn / Nhỏ / Hòa (Thắng +50% tiền cược)",
    variable=bien_che_do,
    value=3,
    font=("Arial", 10),
    bg=MAU_THE,
    fg=MAU_CHU,
    activebackground=MAU_THE,
    command=cap_nhat_khu_vuc_chon,
).pack(anchor="w", pady=(1, 4))

# Khu vực động có chiều cao cố định (66px) để chuyển chế độ không bị giật giao diện
khung_lua_chon_dong = tk.Frame(khung_trai, bg=MAU_THE, height=66)
khung_lua_chon_dong.pack(fill="x", pady=(2, 6))
# Giữ nguyên chiều cao 66px của khung mục 2 dù nội dung bên trong là Chọn số hay Chọn cửa
khung_lua_chon_dong.pack_propagate(False)

# Khung con 1: Chọn số từ 0 đến 9 (dùng cho CN1 và CN2)
khung_chon_so = tk.Frame(khung_lua_chon_dong, bg="#F8FAFC", bd=1, relief="groove", padx=10, pady=6)
tk.Label(
    khung_chon_so,
    text="2. Chọn 1 số may mắn (0 – 9):",
    font=("Arial", 10, "bold"),
    bg="#F8FAFC",
    fg=MAU_NAVY,
).pack(side="left", pady=8)
o_nhap_so = tk.Entry(khung_chon_so, font=("Arial", 13, "bold"), width=5, justify="center")
o_nhap_so.insert(0, "7")
o_nhap_so.pack(side="left", padx=10, pady=8)

# Khung con 2: Chọn cửa Xỉu / Hòa / Tài (dùng cho CN3)
khung_chon_cua = tk.Frame(khung_lua_chon_dong, bg="#F8FAFC", bd=1, relief="groove", padx=10, pady=4)
tk.Label(
    khung_chon_cua,
    text="2. Chọn cửa dự đoán tổng 3 số:",
    font=("Arial", 10, "bold"),
    bg="#F8FAFC",
    fg=MAU_NAVY,
).pack(anchor="w")
# Biến lưu mã cửa chọn ("xiu", "hoa" hoặc "tai")
bien_cua = tk.StringVar(value="hoa")
khung_3_cua = tk.Frame(khung_chon_cua, bg="#F8FAFC")
khung_3_cua.pack(anchor="w", pady=(2, 0))
tk.Radiobutton(
    khung_3_cua, text="Xỉu (0–8)", variable=bien_cua, value="xiu", font=("Arial", 10), bg="#F8FAFC"
).pack(side="left", padx=(0, 10))
tk.Radiobutton(
    khung_3_cua, text="Hòa (9–18)", variable=bien_cua, value="hoa", font=("Arial", 10), bg="#F8FAFC"
).pack(side="left", padx=(0, 10))
tk.Radiobutton(
    khung_3_cua, text="Tài (19–27)", variable=bien_cua, value="tai", font=("Arial", 10), bg="#F8FAFC"
).pack(side="left")

# Hiển thị mặc định khung chọn số cho chế độ 1 lấp đầy khung mục 2
khung_chon_so.pack(fill="both", expand=True)

# Khu vực nhập tiền cược và 4 nút chọn nhanh
tk.Label(
    khung_trai,
    text="3. NHẬP TIỀN CƯỢC (VNĐ)",
    font=("Arial", 10, "bold"),
    bg=MAU_THE,
    fg=MAU_NAVY,
).pack(anchor="w", pady=(2, 3))
o_nhap_cuoc = tk.Entry(khung_trai, font=("Arial", 12, "bold"), justify="right")
o_nhap_cuoc.insert(0, "20000")
o_nhap_cuoc.pack(fill="x", pady=(0, 6))

# Hàng 4 nút chọn nhanh mức tiền cược chia đều bề ngang và luôn hiện trọn vẹn
khung_cuoc_nhanh = tk.Frame(khung_trai, bg=MAU_THE)
khung_cuoc_nhanh.pack(fill="x", pady=(0, 4))
tk.Button(
    khung_cuoc_nhanh, text="10,000", font=("Arial", 9, "bold"), bg="#E2E8F0", fg=MAU_CHU,
    pady=4, cursor="hand2", command=chon_cuoc_10k
).pack(side="left", fill="x", expand=True, padx=(0, 5))
tk.Button(
    khung_cuoc_nhanh, text="20,000", font=("Arial", 9, "bold"), bg="#E2E8F0", fg=MAU_CHU,
    pady=4, cursor="hand2", command=chon_cuoc_20k
).pack(side="left", fill="x", expand=True, padx=(0, 5))
tk.Button(
    khung_cuoc_nhanh, text="50,000", font=("Arial", 9, "bold"), bg="#E2E8F0", fg=MAU_CHU,
    pady=4, cursor="hand2", command=chon_cuoc_50k
).pack(side="left", fill="x", expand=True, padx=(0, 5))
tk.Button(
    khung_cuoc_nhanh, text="All-in", font=("Arial", 9, "bold"), bg=MAU_VANG, fg="#FFFFFF",
    pady=4, cursor="hand2", command=chon_cuoc_all_in
).pack(side="left", fill="x", expand=True)

# ---------- CỘT PHẢI: LỊCH SỬ CHƠI & TỔNG KẾT ----------
khung_phai = tk.Frame(khung_noi_dung, bg=MAU_THE, bd=1, relief="solid", padx=14, pady=10)
khung_phai.pack(side="right", fill="both", expand=True, padx=(8, 0))

# Ghim cố định nút Tổng kết & Thoát ở đáy khung phải ngang hàng nút QUAY SỐ BINGO
tk.Button(
    khung_phai,
    text="Tổng kết & Thoát",
    font=("Arial", 11, "bold"),
    bg=MAU_DO,
    fg="#FFFFFF",
    activebackground="#B91C1C",
    activeforeground="#FFFFFF",
    pady=9,
    cursor="hand2",
    command=tong_ket_va_thoat,
).pack(side="bottom", fill="x", pady=(6, 0))

# Nhãn thống kê tổng số ván, số ván thắng và số ván thua nằm ngay trên nút Thoát
nhan_thong_ke = tk.Label(
    khung_phai,
    text="Tổng: 0 ván  |  Thắng: 0  |  Thua: 0",
    font=("Arial", 10, "bold"),
    bg=MAU_THE,
    fg=MAU_NAVY,
    pady=4,
)
nhan_thong_ke.pack(side="bottom", anchor="w")

# Tiêu đề khung lịch sử
tk.Label(
    khung_phai,
    text="LỊCH SỬ CÁC VÁN CHƠI",
    font=("Arial", 10, "bold"),
    bg=MAU_THE,
    fg=MAU_NAVY,
).pack(anchor="w", pady=(0, 5))

# Khung chứa Listbox và thanh cuộn dọc Scrollbar chiếm trọn khoảng trống ở giữa
khung_list = tk.Frame(khung_phai, bg=MAU_THE)
khung_list.pack(fill="both", expand=True)

thanh_cuon = tk.Scrollbar(khung_list)
thanh_cuon.pack(side="right", fill="y")

# Listbox hiển thị danh sách từng ván chơi đã thực hiện
hop_lich_su = tk.Listbox(
    khung_list,
    font=("Consolas", 9),
    bg="#F8FAFC",
    fg=MAU_CHU,
    yscrollcommand=thanh_cuon.set,
    bd=1,
    relief="solid",
    width=48,
)
hop_lich_su.pack(side="left", fill="both", expand=True)
# Kết nối thanh cuộn dọc với Listbox
thanh_cuon.config(command=hop_lich_su.yview)

# Khởi chạy vòng lặp giao diện chỉ khi chạy trực tiếp file src/gui.py
if __name__ == "__main__":
    cua_so.mainloop()
