"""
File: src/game_logic.py
Nhiệm vụ: Chứa toàn bộ logic cốt lõi của trò chơi Xổ số Bingo (quay 3 số ngẫu nhiên,
          xử lý 3 chế độ chơi CN1, CN2, CN3, nạp tiền và tính tổng kết phiên chơi).
Người phụ trách: Nguyễn Hoài Ân (Nhóm 8 - Lớp 26CT112 - Đề tài 10).
Kiến thức Python sử dụng: import random, hằng số, def, return, for, if/elif/else,
                          list (.append(), .count(), sum(), len(), in), dict, raise ValueError.
"""

# Nạp thư viện random có sẵn trong Python để sinh số ngẫu nhiên
import random

# [VẤN ĐÁP] Số lượng số được quay trong mỗi ván chơi (mặc định 3 số; thầy có thể hỏi sửa thành 4 hoặc 5 số)
SO_LUONG_SO_QUAY = 3
# Giá trị nhỏ nhất của mỗi số quay
SO_NHO_NHAT = 0
# Giá trị lớn nhất của mỗi số quay
SO_LON_NHAT = 9

# [VẤN ĐÁP] Số lần xuất hiện tối thiểu để thắng ở Chức năng 2 (mặc định >= 2, tính cả 3 số giống nhau)
SO_LAN_TRUNG_TOI_THIEU_CN2 = 2

# [VẤN ĐÁP] Mốc trên của cửa Xỉu (tổng từ 0 đến 8 là Xỉu)
NGUONG_XIU_MAX = 8
# [VẤN ĐÁP] Mốc trên của cửa Hòa (tổng từ 9 đến 18 là Hòa; từ 19 đến 27 là Tài)
NGUONG_HOA_MAX = 18

# [VẤN ĐÁP] Hệ số lãi Chức năng 1: thưởng nhân đôi tiền cược nên số dư cộng thêm 1 lần tiền cược (+tien_cuoc)
HE_SO_LAI_CN1 = 1
# [VẤN ĐÁP] Hệ số lãi Chức năng 2: thưởng nhân 3 tiền cược nên số dư cộng thêm 2 lần tiền cược (+2 * tien_cuoc)
HE_SO_LAI_CN2 = 2
# [VẤN ĐÁP] Tỷ lệ thưởng Chức năng 3: thắng được cộng thêm 50% tiền cược (0.5)
TY_LE_THUONG_CN3 = 0.5


def quay_so(ket_qua_mau=None):
    """
    Làm gì: Quay ngẫu nhiên 3 số nguyên trong đoạn [0, 9] (hoặc dùng bộ số mẫu khi kiểm thử).
    Đầu vào: ket_qua_mau (danh sách 3 số cố định nếu muốn kiểm thử; mặc định là None).
    Trả về: Danh sách (list) gồm 3 số nguyên từ 0 đến 9.
    """
    # Nếu có truyền ket_qua_mau (dùng khi viết test) thì tạo bản sao và trả về luôn
    if ket_qua_mau is not None:
        # Tạo danh sách rỗng để chép từng số từ ket_qua_mau sang
        danh_sach_mau = []
        # Duyệt từng số trong ket_qua_mau và thêm vào danh sách mới
        for so in ket_qua_mau:
            danh_sach_mau.append(so)
        # Trả về danh sách mẫu
        return danh_sach_mau
    # Tạo danh sách rỗng để chứa kết quả các lần quay ngẫu nhiên
    ket_qua = []
    # [VẤN ĐÁP] Lặp đúng SO_LUONG_SO_QUAY (3) lần để quay đủ 3 số ngẫu nhiên
    for _ in range(SO_LUONG_SO_QUAY):
        # Sinh một số nguyên ngẫu nhiên từ 0 đến 9 (bao gồm cả 0 và 9)
        so_ngau_nhien = random.randint(SO_NHO_NHAT, SO_LON_NHAT)
        # Thêm số vừa quay được vào cuối danh sách ket_qua
        ket_qua.append(so_ngau_nhien)
    # Trả về danh sách gồm 3 số vừa quay
    return ket_qua


def kiem_tra_du_lieu_cuoc(so_du, tien_cuoc):
    """
    Làm gì: Kiểm tra số dư và số tiền cược có hợp lệ trước khi bắt đầu ván chơi.
    Đầu vào: so_du (số dư tài khoản), tien_cuoc (tiền đặt cược).
    Trả về: Không trả về giá trị; sẽ báo lỗi ValueError nếu dữ liệu sai.
    """
    # Nếu tiền cược nhỏ hơn hoặc bằng 0 thì báo lỗi ValueError
    if tien_cuoc <= 0:
        raise ValueError("Tiền cược phải lớn hơn 0.")
    # Nếu số dư không đủ để đặt số tiền cược đó thì báo lỗi ValueError
    if tien_cuoc > so_du:
        raise ValueError("Tiền cược không được vượt quá số dư hiện có.")


def kiem_tra_so_chon(so_chon):
    """
    Làm gì: Kiểm tra số người chơi chọn có nằm trong đoạn từ 0 đến 9 hay không.
    Đầu vào: so_chon (số nguyên người chơi đặt cược).
    Trả về: Không trả về giá trị; sẽ báo lỗi ValueError nếu số ngoài đoạn [0, 9].
    """
    # Nếu số chọn nhỏ hơn 0 hoặc lớn hơn 9 thì báo lỗi ValueError
    if so_chon < SO_NHO_NHAT or so_chon > SO_LON_NHAT:
        raise ValueError("Số chọn phải nằm trong khoảng từ 0 đến 9.")


def choi_bingo_1_so(so_du, so_chon, tien_cuoc, ket_qua_mau=None):
    """
    Làm gì: Xử lý Chức năng 1 (Bingo 1 số): trúng nếu số chọn có trong 3 số quay ra.
    Đầu vào: so_du, so_chon (0-9), tien_cuoc (> 0 và <= so_du), ket_qua_mau (tùy chọn).
    Trả về: dict chứa ket_qua, thang, tien_thay_doi, so_du_moi, thong_bao.
    """
    # Kiểm tra số người chơi chọn có thuộc đoạn 0-9 không
    kiem_tra_so_chon(so_chon)
    # Kiểm tra tiền cược có hợp lệ với số dư hiện tại không
    kiem_tra_du_lieu_cuoc(so_du, tien_cuoc)
    # Gọi hàm quay_so để lấy danh sách 3 số kết quả
    ket_qua = quay_so(ket_qua_mau)
    # Kiểm tra xem số người chơi chọn có xuất hiện trong danh sách 3 số hay không
    if so_chon in ket_qua:
        # Đánh dấu người chơi thắng ván này
        thang = True
        # [VẤN ĐÁP] Thưởng nhân đôi tiền cược (gồm hoàn cược + lãi 1 lần cược) nên số dư tăng +tien_cuoc
        tien_thay_doi = tien_cuoc * HE_SO_LAI_CN1
        # Cộng tiền lãi vào số dư để ra số dư mới
        so_du_moi = so_du + tien_thay_doi
        # Tạo câu thông báo chúc mừng trúng thưởng
        thong_bao = f"CHÚC MỪNG! Số {so_chon} có trong {ket_qua}. Bạn thắng (thưởng x2 cược)!"
    else:
        # Đánh dấu người chơi thua ván này
        thang = False
        # Khi thua sẽ bị trừ đúng số tiền đã đặt cược
        tien_thay_doi = -tien_cuoc
        # Cập nhật số dư mới sau khi trừ tiền cược
        so_du_moi = so_du + tien_thay_doi
        # Tạo câu thông báo rất tiếc khi không trúng
        thong_bao = f"RẤT TIẾC! Số {so_chon} không có trong {ket_qua}. Bạn thua cược."
    # Đóng gói toàn bộ kết quả ván chơi vào một dictionary để trả về
    ket_qua_van = {
        "ket_qua": ket_qua,
        "thang": thang,
        "tien_thay_doi": tien_thay_doi,
        "so_du_moi": so_du_moi,
        "thong_bao": thong_bao,
    }
    # Trả dictionary kết quả về cho chương trình chính hoặc hàm kiểm thử
    return ket_qua_van


def choi_2_so_trung(so_du, so_chon, tien_cuoc, ket_qua_mau=None):
    """
    Làm gì: Xử lý Chức năng 2 (2 số trùng nhau): trúng nếu số chọn xuất hiện >= 2 lần.
    Đầu vào: so_du, so_chon (0-9), tien_cuoc (> 0 và <= so_du), ket_qua_mau (tùy chọn).
    Trả về: dict chứa ket_qua, so_lan_trung, thang, tien_thay_doi, so_du_moi, thong_bao.
    """
    # Kiểm tra số người chơi chọn có nằm trong đoạn 0-9 không
    kiem_tra_so_chon(so_chon)
    # Kiểm tra tiền cược có hợp lệ với số dư hiện có không
    kiem_tra_du_lieu_cuoc(so_du, tien_cuoc)
    # Quay 3 số kết quả (hoặc dùng bộ số mẫu khi kiểm thử)
    ket_qua = quay_so(ket_qua_mau)
    # Đếm xem so_chon xuất hiện bao nhiêu lần trong danh sách 3 số kết quả
    so_lan_trung = ket_qua.count(so_chon)
    # [VẤN ĐÁP] Điều kiện >= 2 để tính cả trường hợp đặc biệt 3 số giống nhau (ví dụ [5, 5, 5])
    if so_lan_trung >= SO_LAN_TRUNG_TOI_THIEU_CN2:
        # Đánh dấu người chơi thắng ván này
        thang = True
        # [VẤN ĐÁP] Thưởng nhân 3 tiền cược (hoàn cược + lãi 2 lần cược) nên số dư tăng +2 * tien_cuoc
        tien_thay_doi = tien_cuoc * HE_SO_LAI_CN2
        # Cộng tiền lãi vào số dư hiện tại
        so_du_moi = so_du + tien_thay_doi
        # Tạo câu thông báo trúng thưởng nêu rõ số lần xuất hiện
        thong_bao = f"CHÚC MỪNG! Số {so_chon} xuất hiện {so_lan_trung} lần trong {ket_qua}. Bạn thắng (thưởng x3 cược)!"
    else:
        # Đánh dấu người chơi thua ván này
        thang = False
        # Khi thua bị trừ số tiền đã đặt cược
        tien_thay_doi = -tien_cuoc
        # Tính số dư mới sau khi trừ tiền thua
        so_du_moi = so_du + tien_thay_doi
        # Tạo câu thông báo khi chỉ xuất hiện 0 hoặc 1 lần
        thong_bao = f"RẤT TIẾC! Số {so_chon} chỉ xuất hiện {so_lan_trung} lần trong {ket_qua}. Bạn thua cược."
    # Đóng gói kết quả ván chơi thành dictionary
    ket_qua_van = {
        "ket_qua": ket_qua,
        "so_lan_trung": so_lan_trung,
        "thang": thang,
        "tien_thay_doi": tien_thay_doi,
        "so_du_moi": so_du_moi,
        "thong_bao": thong_bao,
    }
    # Trả kết quả ván chơi cho nơi gọi
    return ket_qua_van


def phan_loai_tong(tong_ba_so):
    """
    Làm gì: Phân loại tổng của 3 số quay ra thành "xiu" (0-8), "hoa" (9-18), hoặc "tai" (19-27).
    Đầu vào: tong_ba_so (số nguyên từ 0 đến 27).
    Trả về: Chuỗi "xiu", "hoa" hoặc "tai".
    """
    # [VẤN ĐÁP] Nếu tổng từ 0 đến 8 thì xếp vào cửa Xỉu
    if tong_ba_so <= NGUONG_XIU_MAX:
        return "xiu"
    # [VẤN ĐÁP] Nếu tổng từ 9 đến 18 thì xếp vào cửa Hòa
    elif tong_ba_so <= NGUONG_HOA_MAX:
        return "hoa"
    # Các trường hợp còn lại (tổng từ 19 đến 27) thuộc cửa Tài
    else:
        return "tai"


def choi_lon_nho_hoa(so_du, cua_chon, tien_cuoc, ket_qua_mau=None):
    """
    Làm gì: Xử lý Chức năng 3 (Lớn / Nhỏ / Hòa) dựa trên tổng của 3 số quay ra.
    Đầu vào: so_du, cua_chon ("xiu", "hoa", "tai"), tien_cuoc, ket_qua_mau (tùy chọn).
    Trả về: dict chứa ket_qua, tong, cua_ket_qua, thang, tien_thay_doi, so_du_moi, thong_bao.
    """
    # Chuẩn hóa chuỗi cửa chọn bằng cách bỏ khoảng trắng thừa và chuyển chữ thường
    cua_hop_le = cua_chon.strip().lower()
    # Kiểm tra cửa người chơi chọn có thuộc danh sách 3 cửa hợp lệ không
    if cua_hop_le not in ["xiu", "hoa", "tai"]:
        raise ValueError("Cửa chọn phải là 'xiu', 'hoa' hoặc 'tai'.")
    # Kiểm tra tiền cược có hợp lệ với số dư hiện có không
    kiem_tra_du_lieu_cuoc(so_du, tien_cuoc)
    # Quay 3 số kết quả (hoặc dùng bộ số mẫu khi kiểm thử)
    ket_qua = quay_so(ket_qua_mau)
    # Tính tổng của cả 3 số vừa quay bằng hàm sum()
    tong = sum(ket_qua)
    # Phân loại tổng thành "xiu", "hoa" hoặc "tai"
    cua_ket_qua = phan_loai_tong(tong)
    # Tạo bảng đổi mã cửa sang tên tiếng Việt có dấu để in thông báo dễ hiểu
    ten_cua = {
        "xiu": "Xỉu (0-8)",
        "hoa": "Hòa (9-18)",
        "tai": "Tài (19-27)",
    }
    # So sánh cửa người chơi chọn với cửa kết quả thực tế
    if cua_hop_le == cua_ket_qua:
        # Đánh dấu người chơi thắng ván này
        thang = True
        # [VẤN ĐÁP] Thắng cửa Lớn/Nhỏ/Hòa được cộng thêm 50% tiền cược, lấy phần nguyên bằng int()
        tien_thay_doi = int(tien_cuoc * TY_LE_THUONG_CN3)
        # Cộng tiền thưởng 50% vào số dư
        so_du_moi = so_du + tien_thay_doi
        # Tạo câu thông báo trúng thưởng kèm tổng 3 số
        thong_bao = f"CHÚC MỪNG! Tổng {ket_qua} = {tong} ({ten_cua[cua_ket_qua]}). Bạn thắng (+50% cược)!"
    else:
        # Đánh dấu người chơi thua ván này
        thang = False
        # Thua sẽ trừ đúng số tiền cược đã đặt
        tien_thay_doi = -tien_cuoc
        # Cập nhật số dư mới sau khi trừ tiền
        so_du_moi = so_du + tien_thay_doi
        # Tạo câu thông báo thua cuộc kèm kết quả thực tế
        thong_bao = f"RẤT TIẾC! Tổng {ket_qua} = {tong} ({ten_cua[cua_ket_qua]}). Bạn thua cược."
    # Đóng gói toàn bộ thông tin kết quả vào dictionary
    ket_qua_van = {
        "ket_qua": ket_qua,
        "tong": tong,
        "cua_ket_qua": cua_ket_qua,
        "thang": thang,
        "tien_thay_doi": tien_thay_doi,
        "so_du_moi": so_du_moi,
        "thong_bao": thong_bao,
    }
    # Trả kết quả ván chơi
    return ket_qua_van


def nap_tien(so_du, so_tien_nap):
    """
    Làm gì: Cộng thêm tiền nạp vào số dư tài khoản hiện tại.
    Đầu vào: so_du (số dư hiện có), so_tien_nap (số tiền muốn nạp thêm, phải > 0).
    Trả về: Số dư mới sau khi nạp tiền.
    """
    # Nếu số tiền nạp nhỏ hơn hoặc bằng 0 thì báo lỗi ValueError
    if so_tien_nap <= 0:
        raise ValueError("Số tiền nạp phải lớn hơn 0.")
    # Tính số dư mới bằng cách cộng số dư cũ với số tiền nạp
    so_du_moi = so_du + so_tien_nap
    # Trả về số dư sau khi nạp
    return so_du_moi


def tinh_tong_ket(von_ban_dau, tong_nap_them, so_du_cuoi, lich_su):
    """
    Làm gì: Tính toán bảng tổng kết phiên chơi khi người dùng thoát chương trình.
    Đầu vào: von_ban_dau, tong_nap_them, so_du_cuoi, lich_su (list các dict ván chơi).
    Trả về: dict chứa tong_von, lai_lo, tong_so_van, so_van_thang, so_van_thua.
    """
    # Tính tổng số tiền người chơi đã bỏ vào (vốn đầu + toàn bộ tiền nạp thêm)
    tong_von = von_ban_dau + tong_nap_them
    # Tính lãi hoặc lỗ bằng cách lấy số dư cuối trừ đi tổng vốn đã bỏ vào
    lai_lo = so_du_cuoi - tong_von
    # Khởi tạo biến đếm số ván thắng
    so_van_thang = 0
    # Khởi tạo biến đếm số ván thua
    so_van_thua = 0
    # Duyệt qua từng ván trong lịch sử để đếm số ván thắng và thua
    for van in lich_su:
        # Nếu trường "thang" là True thì tăng biến đếm thắng
        if van["thang"]:
            so_van_thang = so_van_thang + 1
        # Ngược lại tăng biến đếm thua
        else:
            so_van_thua = so_van_thua + 1
    # Tạo dictionary chứa đầy đủ các chỉ số tổng kết
    tong_ket = {
        "von_ban_dau": von_ban_dau,
        "tong_nap_them": tong_nap_them,
        "tong_von": tong_von,
        "so_du_cuoi": so_du_cuoi,
        "lai_lo": lai_lo,
        "tong_so_van": len(lich_su),
        "so_van_thang": so_van_thang,
        "so_van_thua": so_van_thua,
    }
    # Trả về bảng tổng kết
    return tong_ket
