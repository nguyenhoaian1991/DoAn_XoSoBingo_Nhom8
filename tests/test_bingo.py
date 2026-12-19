"""
File: tests/test_bingo.py
Nhiệm vụ: Kiểm thử tự động 20 trường hợp (test case) cho toàn bộ chức năng
          của trò chơi Xổ số Bingo bằng thư viện pytest.
Người phụ trách: Huỳnh Đỗ Tiến Đạt (Nhóm 8 - Lớp 26CT112 - Đề tài 10).
Kiến thức Python sử dụng: import module tự viết, def, assert, for, in, len(),
                          try / except ValueError (không dùng kỹ thuật nâng cao).
"""

# Nạp module game_logic nhờ cấu hình pythonpath = src trong file pytest.ini
import game_logic
# Nạp module utils để kiểm thử hàm định dạng tiền và tạo bản ghi lịch sử
import utils


def test_01_quay_so_ngau_nhien_hop_le():
    """Kiểm thử hàm quay_so() trả về đúng 3 số nguyên trong đoạn 0 đến 9."""
    # Bước 1: Chuẩn bị số lượng phần tử kỳ vọng
    so_luong_ky_vong = 3
    # Bước 2: Gọi hàm quay_so() ở chế độ ngẫu nhiên
    ket_qua = game_logic.quay_so()
    # Bước 3: Kiểm tra kết quả có đủ 3 số và mỗi số đều nằm trong đoạn 0..9
    assert len(ket_qua) == so_luong_ky_vong
    for so in ket_qua:
        assert 0 <= so <= 9


def test_02_quay_so_voi_ket_qua_mau():
    """Kiểm thử hàm quay_so(ket_qua_mau) trả về đúng bộ 3 số mẫu đã truyền vào."""
    # Bước 1: Chuẩn bị bộ 3 số mẫu cố định
    bo_so_mau = [2, 7, 9]
    # Bước 2: Gọi hàm quay_so với tham số ket_qua_mau
    ket_qua = game_logic.quay_so(bo_so_mau)
    # Bước 3: Kiểm tra kết quả trả về trùng khớp với bộ số mẫu
    assert ket_qua == [2, 7, 9]


def test_03_cn1_thang_bingo_1_so():
    """Kiểm thử CN1 thắng: chọn 7, quay ra [3, 7, 9] -> thưởng x2 cược (lãi +20,000)."""
    # Bước 1: Chuẩn bị số dư, số chọn, tiền cược và kết quả quay mẫu
    so_du = 100000
    so_chon = 7
    tien_cuoc = 20000
    # Bước 2: Gọi hàm choi_bingo_1_so với bộ số có chứa số 7
    kq = game_logic.choi_bingo_1_so(so_du, so_chon, tien_cuoc, [3, 7, 9])
    # Bước 3: Kiểm tra trạng thái thắng, tiền lãi và số dư mới
    assert kq["thang"] is True
    assert kq["tien_thay_doi"] == 20000
    assert kq["so_du_moi"] == 120000


def test_04_cn1_thua_bingo_1_so():
    """Kiểm thử CN1 thua: chọn 4, quay ra [1, 2, 8] -> trừ đúng tiền cược (-20,000)."""
    # Bước 1: Chuẩn bị dữ liệu đầu vào cho trường hợp thua
    so_du = 100000
    so_chon = 4
    tien_cuoc = 20000
    # Bước 2: Gọi hàm choi_bingo_1_so với bộ số không chứa số 4
    kq = game_logic.choi_bingo_1_so(so_du, so_chon, tien_cuoc, [1, 2, 8])
    # Bước 3: Kiểm tra trạng thái thua, tiền bị trừ và số dư còn lại
    assert kq["thang"] is False
    assert kq["tien_thay_doi"] == -20000
    assert kq["so_du_moi"] == 80000


def test_05_cn1_all_in_thua_ve_0():
    """Kiểm thử đặt toàn bộ số dư (all-in) và thua -> số dư về đúng 0 VNĐ."""
    # Bước 1: Chuẩn bị cược đúng bằng toàn bộ số dư hiện có
    so_du = 50000
    tien_cuoc = 50000
    # Bước 2: Gọi hàm choi_bingo_1_so với kết quả không trúng
    kq = game_logic.choi_bingo_1_so(so_du, 5, tien_cuoc, [1, 2, 3])
    # Bước 3: Kiểm tra số dư mới đã giảm về đúng 0
    assert kq["thang"] is False
    assert kq["so_du_moi"] == 0


def test_06_cn2_thang_2_so_trung():
    """Kiểm thử CN2 thắng khi xuất hiện đúng 2 lần -> thưởng x3 cược (lãi +2 * cược)."""
    # Bước 1: Chuẩn bị dữ liệu cược 10,000 vào số 6
    so_du = 100000
    so_chon = 6
    tien_cuoc = 10000
    # Bước 2: Gọi hàm choi_2_so_trung với bộ số có hai số 6
    kq = game_logic.choi_2_so_trung(so_du, so_chon, tien_cuoc, [6, 2, 6])
    # Bước 3: Kiểm tra đếm đúng 2 lần, thắng và số dư cộng thêm 20,000
    assert kq["thang"] is True
    assert kq["so_lan_trung"] == 2
    assert kq["tien_thay_doi"] == 20000
    assert kq["so_du_moi"] == 120000


def test_07_cn2_thang_bien_3_so_giong_nhau():
    """Kiểm thử biên CN2: cả 3 số giống nhau [5, 5, 5] vẫn được tính thắng x3."""
    # Bước 1: Chuẩn bị dữ liệu cược 15,000 vào số 5
    so_du = 100000
    so_chon = 5
    tien_cuoc = 15000
    # Bước 2: Gọi hàm choi_2_so_trung với bộ 3 số giống nhau [5, 5, 5]
    kq = game_logic.choi_2_so_trung(so_du, so_chon, tien_cuoc, [5, 5, 5])
    # Bước 3: Kiểm tra xuất hiện 3 lần vẫn thỏa >= 2 và thưởng +30,000
    assert kq["thang"] is True
    assert kq["so_lan_trung"] == 3
    assert kq["tien_thay_doi"] == 30000
    assert kq["so_du_moi"] == 130000


def test_08_cn2_thua_chi_trung_1_so():
    """Kiểm thử CN2 thua: số chọn chỉ xuất hiện 1 lần trong 3 số -> trừ tiền cược."""
    # Bước 1: Chuẩn bị dữ liệu cược 25,000 vào số 8
    so_du = 100000
    so_chon = 8
    tien_cuoc = 25000
    # Bước 2: Gọi hàm choi_2_so_trung với bộ số chỉ có một số 8
    kq = game_logic.choi_2_so_trung(so_du, so_chon, tien_cuoc, [8, 1, 4])
    # Bước 3: Kiểm tra trạng thái thua và số dư giảm 25,000
    assert kq["thang"] is False
    assert kq["so_lan_trung"] == 1
    assert kq["so_du_moi"] == 75000


def test_09_cn3_thang_xiu_bien_0_va_8():
    """Kiểm thử CN3 cửa Xỉu tại hai giá trị biên tổng = 0 và tổng = 8 (+50% cược)."""
    # Bước 1: Chuẩn bị số dư và tiền cược
    so_du = 100000
    tien_cuoc = 20000
    # Bước 2: Gọi hàm choi_lon_nho_hoa tại biên tổng = 0 ([0, 0, 0]) và tổng = 8 ([2, 3, 3])
    kq_0 = game_logic.choi_lon_nho_hoa(so_du, "xiu", tien_cuoc, [0, 0, 0])
    kq_8 = game_logic.choi_lon_nho_hoa(so_du, "xiu", tien_cuoc, [2, 3, 3])
    # Bước 3: Kiểm tra cả hai biên đều thắng cửa Xỉu và cộng thêm 10,000 (50%)
    assert kq_0["tong"] == 0
    assert kq_0["thang"] is True
    assert kq_0["so_du_moi"] == 110000
    assert kq_8["tong"] == 8
    assert kq_8["thang"] is True
    assert kq_8["so_du_moi"] == 110000


def test_10_cn3_thang_hoa_bien_9_va_18():
    """Kiểm thử CN3 cửa Hòa tại hai giá trị biên tổng = 9 và tổng = 18 (+50% cược)."""
    # Bước 1: Chuẩn bị số dư và tiền cược
    so_du = 100000
    tien_cuoc = 20000
    # Bước 2: Gọi hàm tại biên tổng = 9 ([3, 3, 3]) và tổng = 18 ([6, 6, 6])
    kq_9 = game_logic.choi_lon_nho_hoa(so_du, "hoa", tien_cuoc, [3, 3, 3])
    kq_18 = game_logic.choi_lon_nho_hoa(so_du, "hoa", tien_cuoc, [6, 6, 6])
    # Bước 3: Kiểm tra cả hai biên đều thuộc cửa Hòa và cộng thêm 10,000
    assert kq_9["tong"] == 9
    assert kq_9["thang"] is True
    assert kq_9["so_du_moi"] == 110000
    assert kq_18["tong"] == 18
    assert kq_18["thang"] is True
    assert kq_18["so_du_moi"] == 110000


def test_11_cn3_thang_tai_bien_19_va_27():
    """Kiểm thử CN3 cửa Tài tại hai giá trị biên tổng = 19 và tổng = 27 (+50% cược)."""
    # Bước 1: Chuẩn bị số dư và tiền cược
    so_du = 100000
    tien_cuoc = 20000
    # Bước 2: Gọi hàm tại biên tổng = 19 ([6, 6, 7]) và tổng = 27 ([9, 9, 9])
    kq_19 = game_logic.choi_lon_nho_hoa(so_du, "tai", tien_cuoc, [6, 6, 7])
    kq_27 = game_logic.choi_lon_nho_hoa(so_du, "tai", tien_cuoc, [9, 9, 9])
    # Bước 3: Kiểm tra cả hai biên đều thuộc cửa Tài và cộng thêm 10,000
    assert kq_19["tong"] == 19
    assert kq_19["thang"] is True
    assert kq_19["so_du_moi"] == 110000
    assert kq_27["tong"] == 27
    assert kq_27["thang"] is True
    assert kq_27["so_du_moi"] == 110000


def test_12_cn3_thua_lon_nho_hoa():
    """Kiểm thử CN3 thua: đặt cửa Xỉu nhưng kết quả ra Tài -> trừ đúng tiền cược."""
    # Bước 1: Chuẩn bị số dư và tiền cược
    so_du = 100000
    tien_cuoc = 30000
    # Bước 2: Gọi hàm chọn "xiu" nhưng bộ số quay ra có tổng 24 (Tài)
    kq = game_logic.choi_lon_nho_hoa(so_du, "xiu", tien_cuoc, [8, 8, 8])
    # Bước 3: Kiểm tra trạng thái thua, cửa kết quả là "tai" và số dư còn 70,000
    assert kq["cua_ket_qua"] == "tai"
    assert kq["thang"] is False
    assert kq["so_du_moi"] == 70000


def test_13_ngoai_le_cuoc_am_hoac_bang_0():
    """Kiểm thử ngoại lệ: đặt cược bằng 0 hoặc số âm phải báo lỗi ValueError."""
    # Bước 1: Chuẩn bị cờ đánh dấu đã bắt được lỗi cho hai trường hợp
    loi_cuoc_0 = False
    loi_cuoc_am = False
    # Bước 2: Gọi hàm với tiền cược = 0 và tiền cược = -5000 trong khối try/except
    try:
        game_logic.choi_bingo_1_so(100000, 3, 0, [1, 2, 3])
    except ValueError:
        loi_cuoc_0 = True
    try:
        game_logic.choi_2_so_trung(100000, 3, -5000, [3, 3, 1])
    except ValueError:
        loi_cuoc_am = True
    # Bước 3: Kiểm tra cả hai trường hợp đều đã báo lỗi ValueError
    assert loi_cuoc_0 is True
    assert loi_cuoc_am is True


def test_14_ngoai_le_cuoc_vuot_so_du():
    """Kiểm thử ngoại lệ: đặt tiền cược lớn hơn số dư hiện có phải báo ValueError."""
    # Bước 1: Chuẩn bị cờ kiểm tra lỗi
    da_bao_loi = False
    # Bước 2: Gọi hàm với tiền cược 150,000 khi số dư chỉ có 100,000
    try:
        game_logic.choi_bingo_1_so(100000, 5, 150000, [5, 1, 2])
    except ValueError:
        da_bao_loi = True
    # Bước 3: Kiểm tra lỗi đã được phát sinh đúng quy định
    assert da_bao_loi is True


def test_15_ngoai_le_so_chon_ngoai_0_den_9():
    """Kiểm thử ngoại lệ: chọn số -1 hoặc 10 (ngoài đoạn 0-9) phải báo ValueError."""
    # Bước 1: Chuẩn bị cờ cho hai giá trị sai phạm vi
    loi_so_am = False
    loi_so_10 = False
    # Bước 2: Gọi hàm với số -1 và số 10
    try:
        game_logic.choi_bingo_1_so(100000, -1, 10000, [1, 2, 3])
    except ValueError:
        loi_so_am = True
    try:
        game_logic.choi_2_so_trung(100000, 10, 10000, [1, 2, 3])
    except ValueError:
        loi_so_10 = True
    # Bước 3: Kiểm tra cả hai trường hợp đều báo ValueError
    assert loi_so_am is True
    assert loi_so_10 is True


def test_16_ngoai_le_cua_chon_khong_hop_le():
    """Kiểm thử ngoại lệ CN3: truyền cửa chọn sai tên (ví dụ 'chan') phải báo ValueError."""
    # Bước 1: Chuẩn bị cờ kiểm tra lỗi
    da_bao_loi = False
    # Bước 2: Gọi hàm choi_lon_nho_hoa với cửa chọn không tồn tại
    try:
        game_logic.choi_lon_nho_hoa(100000, "chan", 10000, [4, 5, 6])
    except ValueError:
        da_bao_loi = True
    # Bước 3: Kiểm tra lỗi ValueError đã được báo ra
    assert da_bao_loi is True


def test_17_nap_tien_hop_le():
    """Kiểm thử nạp thêm tiền hợp lệ (> 0) vào tài khoản."""
    # Bước 1: Chuẩn bị số dư hiện tại và số tiền nạp thêm
    so_du = 50000
    so_tien_nap = 150000
    # Bước 2: Gọi hàm nap_tien
    so_du_moi = game_logic.nap_tien(so_du, so_tien_nap)
    # Bước 3: Kiểm tra số dư mới bằng đúng tổng hai số
    assert so_du_moi == 200000


def test_18_ngoai_le_nap_tien_khong_hop_le():
    """Kiểm thử ngoại lệ nạp tiền: nạp 0 hoặc số âm phải báo ValueError."""
    # Bước 1: Chuẩn bị cờ cho hai tình huống nạp sai
    loi_nap_0 = False
    loi_nap_am = False
    # Bước 2: Gọi hàm nap_tien với 0 và -10000
    try:
        game_logic.nap_tien(50000, 0)
    except ValueError:
        loi_nap_0 = True
    try:
        game_logic.nap_tien(50000, -10000)
    except ValueError:
        loi_nap_am = True
    # Bước 3: Kiểm tra cả hai đều báo ValueError
    assert loi_nap_0 is True
    assert loi_nap_am is True


def test_19_dinh_dang_tien_dau_phay():
    """Kiểm thử hàm dinh_dang_tien() hiển thị dấu phẩy hàng nghìn và đơn vị VNĐ."""
    # Bước 1: Chuẩn bị các mốc tiền kiểm tra
    so_lon = 100000
    so_khong = 0
    # Bước 2: Gọi hàm định dạng tiền
    chuoi_lon = utils.dinh_dang_tien(so_lon)
    chuoi_khong = utils.dinh_dang_tien(so_khong)
    # Bước 3: Kiểm tra chuỗi đầu ra đúng định dạng yêu cầu
    assert chuoi_lon == "100,000 VNĐ"
    assert chuoi_khong == "0 VNĐ"


def test_20_luu_lich_su_va_tong_ket():
    """Kiểm thử lưu danh sách lịch sử (list chứa dict) và tính tổng kết phiên chơi."""
    # Bước 1: Chuẩn bị danh sách lịch sử gồm 1 ván thắng và 1 ván thua
    lich_su = []
    van_1 = utils.tao_ban_ghi_lich_su("CN1 - Bingo 1 số", "7", [3, 7, 9], 20000, True, 20000, 120000)
    van_2 = utils.tao_ban_ghi_lich_su("CN3 - Lớn/Nhỏ/Hòa", "XIU", [8, 8, 8], 30000, False, -30000, 90000)
    lich_su.append(van_1)
    lich_su.append(van_2)
    # Bước 2: Gọi hàm tinh_tong_ket với vốn đầu 100,000, nạp thêm 50,000, số dư cuối 140,000
    tong_ket = game_logic.tinh_tong_ket(100000, 50000, 140000, lich_su)
    # Bước 3: Kiểm tra đầy đủ tổng vốn, lãi/lỗ và thống kê ván thắng/thua
    assert tong_ket["tong_von"] == 150000
    assert tong_ket["lai_lo"] == -10000
    assert tong_ket["tong_so_van"] == 2
    assert tong_ket["so_van_thang"] == 1
    assert tong_ket["so_van_thua"] == 1
