# KỊCH BẢN QUAY VIDEO DEMO & THUYẾT TRÌNH ĐỒ ÁN

- **Học phần:** Nhập môn Lập trình (Python - VS Code)
- **Đề tài 10:** Xây dựng chương trình trò chơi xổ số Bingo bằng ngôn ngữ Python
- **Nhóm thực hiện:** Nhóm 8 — Lớp 26CT112 — Khoa CNTT, Trường Đại học Lạc Hồng
- **Người biên soạn:** Nguyễn Trần Anh Tú (phối hợp cả 5 thành viên)
- **Thời lượng mục tiêu:** 7 – 9 phút (độ phân giải 1080p, âm thanh rõ, phóng to font VS Code 16–18pt)
- **Ngày hoàn thiện kịch bản:** 19/12/2026

---

## 1. Bảng Phân vai 5 Thành viên

| Phân đoạn | Thời lượng | Người trình bày | Màn hình hiển thị | Nội dung trọng tâm |
| :---: | :---: | :--- | :--- | :--- |
| **Phần 1** | 0:00 – 1:15 | **Nguyễn Ngọc Trà My** (Nhóm trưởng) | Slide 1–9 & file Excel `PhanCongCongViec_Nhom8.xlsx` | Chào thầy cô, giới thiệu Nhóm 8, Đề tài 10, mục tiêu, phân công 5 thành viên & kế hoạch đến 19/12/2026. |
| **Phần 2** | 1:15 – 2:45 | **Trần Thị Như Mai** | `diagrams/flowchart_all.drawio` & Slide 11 | Trình bày kiến trúc 3 module, giao diện Console và giải thích 4 lưu đồ (Main, CN1, CN2, CN3). |
| **Phần 3** | 2:45 – 5:15 | **Nguyễn Hoài Ân** | VS Code (`src/game_logic.py`, `src/main.py`) & Terminal | Giải thích mã nguồn Python cơ bản (hằng số `# [VẤN ĐÁP]`, `quay_so`, `choi_bingo_1_so`, `choi_2_so_trung`, `choi_lon_nho_hoa`) và **chạy demo trực tiếp `python src/main.py`**. |
| **Phần 4** | 5:15 – 7:00 | **Huỳnh Đỗ Tiến Đạt** | VS Code (`src/utils.py`, `tests/test_bingo.py`) & Terminal | Giới thiệu hàm bắt lỗi nhập liệu `try/except`, chạy trực tiếp lệnh **`pytest -v` (20/20 PASSED)** và giải thích các test case biên/ngoại lệ. |
| **Phần 5** | 7:00 – 8:30 | **Nguyễn Trần Anh Tú** | GitHub (`DoAn_XoSoBingo_Nhom8`) & Slide 14–19 | Minh chứng 5 nhánh Pull Request trên GitHub (ngày 19/12/2026), đánh giá kết quả, hướng phát triển và lời cảm ơn. |

---

## 2. Kịch bản Chi tiết & Thao tác Demo Từng Bước

### Phần 1: Giới thiệu & Kế hoạch (Nguyễn Ngọc Trà My — 1 phút 15 giây)
- **Màn hình:** Mở `docs/Slide_BaoCao_XoSoBingo_Nhom8.pptx` (Slide 1 → 4 → 7 → 9) và chuyển nhanh sang `docs/PhanCongCongViec_Nhom8.xlsx`.
- **Lời thoại gợi ý:**
  > “Xin chào thầy `[Điền tên GVHD]` và các bạn. Em là Nguyễn Ngọc Trà My, đại diện Nhóm 8 lớp 26CT112 trình bày Đồ án cuối kỳ môn Nhập môn Lập trình với Đề tài 10: Xây dựng chương trình trò chơi xổ số Bingo bằng ngôn ngữ Python. Nhóm em gồm 5 thành viên được phân công rõ ràng 15 đầu việc qua 5 giai đoạn đến ngày 19/12/2026 trên file Excel có công thức tự động tổng hợp tiến độ 100% và 5 nhánh GitHub không trùng tệp.”

### Phần 2: Thiết kế & 4 Lưu đồ Thuật toán (Trần Thị Như Mai — 1 phút 30 giây)
- **Màn hình:** Mở trực tiếp `diagrams/flowchart_all.drawio` trên `app.diagrams.net` (lướt qua 4 tab `Main_Menu`, `CN1_Bingo1So`, `CN2_2SoTrung`, `CN3_LonNhoHoa`) hoặc Slide 11.
- **Lời thoại gợi ý:**
  > “Em là Trần Thị Như Mai phụ trách thiết kế giao diện Console và lưu đồ. Chương trình chia thành 3 module gọn gàng: `game_logic.py` xử lý luật chơi, `utils.py` kiểm tra nhập liệu/lịch sử và `main.py` điều khiển menu. Trên màn hình là 4 lưu đồ chuẩn ký hiệu Oval, Bình hành, Chữ nhật và Hình thoi: ở lưu đồ chính có nhánh kiểm tra `so_du <= 0` để chặn đặt cược khi hết tiền; ở CN2 điều kiện thắng là `so_lan >= 2` để tính cả trường hợp đặc biệt 3 số giống nhau như `[5, 5, 5]`; còn ở CN3 tổng 3 số được phân loại rõ theo 3 ngưỡng `0–8` (Xỉu), `9–18` (Hòa) và `19–27` (Tài).”

### Phần 3: Trình bày Mã nguồn & Demo Trực tiếp (Nguyễn Hoài Ân — 2 phút 30 giây)
- **Thao tác 1 (Xem code — 45 giây):**
  - Mở `pytest.ini` (chỉ 2 dòng `pythonpath = src` để import gọn `import game_logic`, `import utils`).
  - Mở `src/game_logic.py`: chỉ nhanh khối hằng số `# [VẤN ĐÁP]` (dòng 13–33), hàm `quay_so` (dòng 36), `choi_bingo_1_so` (dòng 88), `choi_2_so_trung` (dòng 131), `choi_lon_nho_hoa` (dòng 194).
- **Thao tác 2 (Chạy demo trên Terminal VS Code — 1 phút 45 giây):**
  1. Gõ lệnh: `python src/main.py`
  2. **Kiểm tra bắt lỗi nhập vốn ban đầu:**
     - Nhập `abc` → hệ thống báo `[Lỗi] Vui lòng chỉ nhập số nguyên...`
     - Nhấn Enter (bỏ trống) → báo lỗi và cho nhập lại.
     - Nhập `-50000` → báo `[Lỗi] Giá trị phải lớn hơn 0!`
     - Nhập `100000` → khởi tạo thành công `100,000 VNĐ`.
  3. **Chơi Chức năng 1 (Bingo 1 số):** Chọn `1` → thử nhập số `15` (bị chặn ngoài `0–9`) → nhập số `7` → thử cược `200000` (bị chặn vượt số dư) → cược `20000` → xem kết quả 3 số và số dư mới.
  4. **Chơi Chức năng 2 (2 số trùng):** Chọn `2` → nhập số `5`, cược `15000`.
  5. **Chơi Chức năng 3 (Lớn/Nhỏ/Hòa):** Chọn `3` → thử nhập `9` (báo lỗi) → chọn `2` (Hòa `9–18`), cược `20000`.
  6. **Chức năng 4, 5, 6:** Chọn `4` xem số dư định dạng `VNĐ` → chọn `5` xem lịch sử chơi & số ván thắng/thua → chọn `6` nạp thêm `50000` VNĐ.
  7. **Chức năng 0 (Thoát):** Chọn `0` → hiển thị bảng tổng kết phiên chơi (Vốn ban đầu, Tổng nạp thêm, Tổng vốn, Số dư cuối cùng, Lãi/Lỗ, Thống kê ván).

### Phần 4: Tiện ích & Kiểm thử Tự động 20/20 Test Case (Huỳnh Đỗ Tiến Đạt — 1 phút 45 giây)
- **Thao tác 1:** Mở `src/utils.py` giới thiệu nhanh hàm `nhap_so_nguyen_duong` (dòng 47), `dinh_dang_tien` (dòng 11), `tao_ban_ghi_lich_su` (dòng 157).
- **Thao tác 2:** Mở `tests/test_bingo.py` giới thiệu cấu trúc 3 bước (Chuẩn bị → Gọi hàm → `assert`) của 20 hàm `test_01` đến `test_20`.
- **Thao tác 3:** Gõ lệnh trên Terminal: `pytest -v` → chỉ rõ kết quả **20 passed** (bao gồm `test_05` all-in về 0, `test_07` biên `[5,5,5]`, `test_09`–`test_11` đủ 6 mốc tổng `0, 8, 9, 18, 19, 27`, và `test_13`–`test_16`, `test_18` kiểm thử ngoại lệ `ValueError`).

### Phần 5: GitHub, Đánh giá & Kết thúc (Nguyễn Trần Anh Tú — 1 phút 30 giây)
- **Màn hình:** Mở trình duyệt kho GitHub `DoAn_XoSoBingo_Nhom8` (tab **Branches**, **Pull requests**, **Commits** của 5 thành viên ngày 19/12/2026), sau đó chuyển về Slide 16–19.
- **Lời thoại gợi ý:**
  > “Cuối cùng, em là Nguyễn Trần Anh Tú xin tổng kết quá trình làm việc nhóm trên GitHub với 5 nhánh riêng biệt được 5 thành viên đẩy bài và tạo Pull Request ngày 19/12/2026 để bạn Nguyễn Hoài Ân duyệt Merge. Nhóm đã hoàn thành 100% chức năng đề tài và đạt 20/20 test case PASS. Trong tương lai, nhóm dự kiến bổ sung lưu lịch sử ra file CSV/JSON và nâng cấp giao diện đồ họa Tkinter. Nhóm 8 xin cảm ơn thầy và các bạn đã lắng nghe, rất mong nhận được câu hỏi góp ý từ thầy!”

---

## 3. Danh sách Kiểm tra Trước khi Bấm Quay (Checklist)
- [ ] Tắt thông báo Zalo/Facebook trên máy tính; bật chế độ toàn màn hình hoặc thu gọn thanh sidebar VS Code.
- [ ] Cỡ chữ Terminal và Editor trong VS Code đặt `16pt`–`18pt` để người xem đọc rõ từng dòng.
- [ ] Chạy thử trước `python src/main.py` và `pytest -v` 1 lần để chắc chắn không có lỗi môi trường.
- [ ] Kiểm tra micro cả 5 thành viên đều thu âm to, rõ, không rè.
