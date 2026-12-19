# ĐỒ ÁN CUỐI KỲ NHẬP MÔN LẬP TRÌNH (PYTHON - VS CODE)

**Đề tài 10: Xây dựng chương trình trò chơi xổ số Bingo bằng ngôn ngữ Python**

- **Trường:** Đại học Lạc Hồng — Khoa Công nghệ Thông tin
- **Lớp:** 26CT112
- **Nhóm thực hiện:** Nhóm 8
- **Giảng viên hướng dẫn:** Đoàn Thiện Minh - Lê Minh Nhật
- **Ngày hoàn thiện & đồng bộ GitHub:** 19/12/2026

---

## 1. Thành viên Nhóm 8 & Phân công Nhánh GitHub

| STT | Họ và tên | MSSV | Vai trò & Nhiệm vụ chính | Nhánh GitHub |
| :---: | :--- | :---: | :--- | :--- |
| 1 | **Nguyễn Ngọc Trà My** | `[Điền MSSV]` | Nhóm trưởng — Kế hoạch Excel, Khảo sát, Chương 1–2, Tổng hợp Word | `docs/report` |
| 2 | **Nguyễn Hoài Ân** | `[Điền MSSV]` | Lập trình chính & Quản trị GitHub — `src/game_logic.py`, `src/main.py`, `README.md`, `pytest.ini`, duyệt Pull Request | `main` |
| 3 | **Trần Thị Như Mai** | `[Điền MSSV]` | Thiết kế & Lưu đồ — Lưu đồ Draw.io (`diagrams/`), Giao diện Console, Chương 3 | `feature/diagrams` |
| 4 | **Huỳnh Đỗ Tiến Đạt** | `[Điền MSSV]` | Lập trình Utils & Kiểm thử — `src/utils.py`, `tests/test_bingo.py`, Chương 4 | `feature/utils-test` |
| 5 | **Nguyễn Trần Anh Tú** | `[Điền MSSV]` | Slide, Video & Đánh giá — Slide theo mẫu gốc, Kịch bản Video, Chương 5 | `docs/slide-video` |

---

## 2. Luật chơi & Các Chức năng Đã Cài Đặt

Mỗi lượt chơi, hệ thống quay ngẫu nhiên **3 số nguyên** trong đoạn `[0, 9]`:

1. **Chức năng 1 — Bingo 1 số:** Chọn 1 số từ `0` đến `9` và số tiền cược (`0 < cược <= số dư`). Trúng nếu số chọn nằm trong 3 số quay ra → thưởng nhân đôi tiền cược (**lãi `+tien_cuoc`**); thua → trừ `tien_cuoc`.
2. **Chức năng 2 — 2 số trùng nhau:** Chọn 1 số từ `0` đến `9` và số tiền cược. Trúng nếu số chọn xuất hiện **từ 2 lần trở lên** (tính cả trường hợp đặc biệt 3 số giống nhau như `[5, 5, 5]`) → thưởng nhân 3 tiền cược (**lãi `+2 * tien_cuoc`**); thua → trừ `tien_cuoc`.
3. **Chức năng 3 — Lớn / Nhỏ / Hòa:** Dự đoán tổng của 3 số:
   - **Xỉu:** Tổng từ `0` đến `8`
   - **Hòa:** Tổng từ `9` đến `18`
   - **Tài:** Tổng từ `19` đến `27`
   - Trúng → cộng thêm **50%** tiền cược (`int(tien_cuoc * 0.5)`); thua → trừ `tien_cuoc`.
4. **Chức năng 4 — Xem số dư:** In số tiền hiện có định dạng dấu phẩy (`100,000 VNĐ`).
5. **Chức năng 5 — Xem lịch sử chơi:** Hiển thị danh sách ván đã chơi (`list` chứa `dict`) và thống kê số ván thắng/thua.
6. **Chức năng 6 — Nạp thêm tiền:** Bổ sung số dư khi còn ít tiền hoặc khi số dư về `0 VNĐ` (lúc này CN 1–3 tự động khóa đặt cược).
7. **Chức năng 0 — Thoát & Tổng kết:** Hiển thị vốn ban đầu, tổng nạp thêm, tổng vốn, số dư cuối, lãi/lỗ và thống kê ván thắng/thua.

---

## 3. Cấu trúc Thư mục Dự án

```text
DoAn_XoSoBingo_Nhom8/
├── pytest.ini                         # Cấu hình pythonpath = src cho pytest
├── README.md                          # Giới thiệu đồ án và hướng dẫn chạy
├── .gitignore                         # Bỏ qua file cache/tạm
├── src/
│   ├── game_logic.py                  # Logic quay số, CN1, CN2, CN3, nạp tiền, tổng kết
│   ├── utils.py                       # Kiểm tra nhập liệu, định dạng tiền, lịch sử
│   └── main.py                        # Menu Console và luồng chạy chương trình chính
├── tests/
│   ├── test_bingo.py                  # 20 test case kiểm thử tự động bằng pytest
│   ├── test_report.txt                # Kết quả chạy thực tế pytest -v (20/20 PASSED)
│   └── demo_session.txt               # Nhật ký chạy thử thực tế các chức năng
├── diagrams/
│   ├── flowchart_all.drawio           # File nguồn lưu đồ mở trực tiếp trên app.diagrams.net
│   ├── flow_main.png                  # Lưu đồ chương trình chính (300 DPI)
│   ├── flow_cn1.png                   # Lưu đồ Chức năng 1 (300 DPI)
│   ├── flow_cn2.png                   # Lưu đồ Chức năng 2 (300 DPI)
│   └── flow_cn3.png                   # Lưu đồ Chức năng 3 (300 DPI)
├── images/                            # Ảnh chụp code, demo, pytest, bảng phân công, tiến độ
└── docs/
    ├── PhanCongCongViec_Nhom8.xlsx    # Kế hoạch & phân công 3 sheet liên kết công thức
    ├── BaoCao_DoAn_XoSoBingo_Nhom8.docx # Báo cáo đồ án chuẩn A4 (5 chương + Phụ lục)
    ├── Slide_BaoCao_XoSoBingo_Nhom8.pptx # Slide báo cáo 19 trang trên mẫu gốc
    ├── KichBan_QuayVideo_Demo.md      # Kịch bản quay video phân vai 5 thành viên
    └── BoCauHoi_OnTap_VanDap.md       # Bộ câu hỏi ôn tập vấn đáp theo từng thành viên
```

---

## 4. Hướng dẫn Chạy Chương trình & Kiểm thử

### Yêu cầu môi trường
- Python `3.10+` và thư viện `pytest` (`pip install pytest`).

### Chạy trò chơi Xổ số Bingo
```bash
python src/main.py
```

### Chạy bộ kiểm thử tự động (20/20 test case)
```bash
pytest -v
```
