# BỘ CÂU HỎI ÔN TẬP VẤN ĐÁP (KHỚP 100% MÃ NGUỒN MỚI)

- **Đề tài 10:** Xây dựng chương trình trò chơi xổ số Bingo bằng ngôn ngữ Python
- **Nhóm thực hiện:** Nhóm 8 — Lớp 26CT112 — Khoa CNTT, Trường Đại học Lạc Hồng
- **Biên soạn:** Nguyễn Trần Anh Tú (phối hợp Nguyễn Hoài Ân & Huỳnh Đỗ Tiến Đạt)
- **Cập nhật theo mã nguồn mới ngày:** 19/12/2026

---

## PHẦN A: BẢNG TRA CỨU NHANH TẤT CẢ THẺ `# [VẤN ĐÁP]` (HỌC THUỘC TRƯỚC KHI VÀO PHÒNG THI)

Tất cả các vị trí giảng viên hay yêu cầu **“Em mở code sửa trực tiếp giúp thầy…”** đều đã được gắn thẻ `# [VẤN ĐÁP]` trong file **`src/game_logic.py`**:

| STT | Câu hỏi sửa nhanh tại chỗ của thầy | File & Số dòng chính xác | Cách sửa trực tiếp (chỉ mất 5 giây) |
| :---: | :--- | :--- | :--- |
| 1 | Đổi số lượng số quay mỗi lượt (ví dụ từ **3 số** sang **4 số** hoặc **5 số**) | `src/game_logic.py` **Dòng 14** (`SO_LUONG_SO_QUAY = 3`) và **Dòng 54** (`for _ in range(SO_LUONG_SO_QUAY):`) | Chỉ cần sửa `SO_LUONG_SO_QUAY = 4` ở dòng 14. Lưu ý nhắc thầy cập nhật lại mốc tổng CN3 nếu đổi sang 4 số (tổng tối đa thành `36`). |
| 2 | Đổi tỷ lệ thưởng **CN1** (ví dụ từ thưởng **x2** thành thưởng **x3**) | `src/game_logic.py` **Dòng 29** (`HE_SO_LAI_CN1 = 1`) và **Dòng 105** (`tien_thay_doi = tien_cuoc * HE_SO_LAI_CN1`) | Thưởng x2 nghĩa là giữ lại tiền cược + lãi 1 lần cược (`HE_SO_LAI_CN1 = 1`). Nếu đổi sang thưởng **x3** thì sửa dòng 29 thành `HE_SO_LAI_CN1 = 2`. |
| 3 | Tại sao **CN2** dùng `>= 2` mà không dùng `== 2`? Đổi thưởng CN2 sang **x4** thế nào? | `src/game_logic.py` **Dòng 21** (`SO_LAN_TRUNG_TOI_THIEU_CN2 = 2`), **Dòng 31** (`HE_SO_LAI_CN2 = 2`), **Dòng 146** & **Dòng 150** | Dùng `>= 2` để tính luôn trường hợp đặc biệt cả **3 số giống nhau** như `[5, 5, 5]` (nếu dùng `== 2` thì quay ra `[5, 5, 5]` lại bị xử thua!). Đổi sang thưởng **x4** thì sửa `HE_SO_LAI_CN2 = 3` ở dòng 31. |
| 4 | Đổi ranh giới cửa **Xỉu / Hòa / Tài** (ví dụ Xỉu `0–10`, Hòa `11–17`, Tài `18–27`) | `src/game_logic.py` **Dòng 24** (`NGUONG_XIU_MAX = 8`), **Dòng 26** (`NGUONG_HOA_MAX = 18`), **Dòng 184** & **187** trong hàm `phan_loai_tong()` | Sửa `NGUONG_XIU_MAX = 10` (dòng 24) và `NGUONG_HOA_MAX = 17` (dòng 26). Hàm `phan_loai_tong()` ở dòng 177 sẽ tự động áp dụng ngay! |
| 5 | Đổi tỷ lệ thưởng **CN3** từ **+50%** sang **+80%** hoặc **+100%** | `src/game_logic.py` **Dòng 33** (`TY_LE_THUONG_CN3 = 0.5`) và **Dòng 224** (`int(tien_cuoc * TY_LE_THUONG_CN3)`) | Sửa `TY_LE_THUONG_CN3 = 0.8` (cho +80%) hoặc `1.0` (cho +100%) ở dòng 33. Dùng `int(...)` để tiền thưởng luôn là số nguyên VNĐ. |

---

## PHẦN B: CÂU HỎI VẤN ĐÁP PHÂN THEO 5 THÀNH VIÊN

### 1. Câu hỏi cho Nguyễn Hoài Ân *(Lập trình chính `src/game_logic.py`, `src/main.py` & Quản trị GitHub)*

1. **Hỏi:** *Tại sao hàm `quay_so(ket_qua_mau=None)` (dòng 36 `src/game_logic.py`) lại có tham số `ket_qua_mau=None`?*
   - **Trả lời:** Khi chơi bình thường (`main.py`), chương trình gọi `quay_so()` không truyền tham số nên `ket_qua_mau` là `None`, hàm sẽ dùng vòng lặp `for` + `random.randint(0, 9)` để quay ngẫu nhiên 3 số. Còn khi viết test tự động (`tests/test_bingo.py`), ta truyền bộ số cố định như `[5, 5, 5]` hay `[2, 3, 3]` để kiểm tra chắc chắn các tình huống thắng, thua và giá trị biên mà không phụ thuộc vào may rủi.
2. **Hỏi:** *Tại sao ở CN1 đề bài nói “thưởng nhân đôi tiền cược” nhưng dòng 105–107 chỉ cộng `+tien_cuoc` vào `so_du`?*
   - **Trả lời:** Vì lúc đặt cược chương trình **chưa trừ trước** `tien_cuoc` khỏi `so_du`. Nếu người chơi có `100,000` và cược `20,000`: đặt cược ra bàn `20,000` (còn `80,000`), thắng thưởng nhân đôi là nhận về `40,000` → tổng lại có `80,000 + 40,000 = 120,000`, tức là tăng đúng `+20,000` (`+1 * tien_cuoc`). Tương tự, CN2 thưởng nhân 3 là nhận về `3 * tien_cuoc`, nên số dư ròng tăng `+2 * tien_cuoc`.
3. **Hỏi:** *Chương trình xử lý ra sao nếu người chơi thua hết sạch tiền về `0 VNĐ`?*
   - **Trả lời:** Trong `src/main.py`, hàm `kiem_tra_het_tien(so_du)` (dòng 40) được gọi ngay đầu các nhánh `lua_chon == 1`, `2`, `3` (dòng 115, 146, 177). Nếu `so_du <= 0`, hàm in cảnh báo và trả về `True` để thực hiện `continue` quay lại menu, chặn không cho đặt cược và gợi ý chọn `6` (Nạp thêm tiền) hoặc `0` (Thoát).
4. **Hỏi:** *Tại sao `src/main.py` và `tests/test_bingo.py` chỉ cần viết `import game_logic` và `import utils` mà không cần `sys.path.insert`?*
   - **Trả lời:** Khi chạy `python src/main.py`, Python tự động thêm thư mục `src/` vào đường dẫn tìm module nên import trực tiếp được. Còn khi chạy `pytest -v`, file `pytest.ini` ở thư mục gốc có cấu hình 2 dòng `[pytest]` và `pythonpath = src` giúp `pytest` tự tìm module trong thư mục `src/`.
5. **Hỏi:** *Tại sao cuối `src/main.py` (dòng 245) có câu lệnh `if __name__ == "__main__": chay_chuong_trinh()`?*
   - **Trả lời:** Để đảm bảo hàm `chay_chuong_trinh()` chỉ tự động chạy khi người dùng mở trực tiếp file `src/main.py`, tránh việc chạy ngoài ý muốn nếu file khác import hàm từ `main.py`.

---

### 2. Câu hỏi cho Huỳnh Đỗ Tiến Đạt *(Lập trình `src/utils.py` & Kiểm thử `tests/test_bingo.py`)*

1. **Hỏi:** *Nếu người dùng nhập chữ `"abc"` hoặc bấm Enter bỏ trống khi nhập tiền, hàm nào xử lý và xử lý ra sao?*
   - **Trả lời:** Hàm `nhap_so_nguyen_duong(thong_bao)` (dòng 47 `src/utils.py`) dùng vòng lặp `while True` kết hợp `try / except ValueError`. Khi `int(chuoi_nhap)` gặp chữ hoặc chuỗi rỗng, Python nhảy vào `except ValueError`, in thông báo lỗi thân thiện và dùng `continue` cho nhập lại thay vì làm sập chương trình.
2. **Hỏi:** *Hàm `dinh_dang_tien(so_tien)` (dòng 11 `src/utils.py`) hoạt động thế nào để hiển thị `100,000 VNĐ`?*
   - **Trả lời:** Sử dụng f-string `f"{so_tien:,} VNĐ"` — ký hiệu `:,` tự động chèn dấu phẩy ngăn cách hàng nghìn cho số nguyên, sau đó ghép thêm đơn vị `VNĐ`.
3. **Hỏi:** *Lịch sử chơi được lưu bằng cấu trúc dữ liệu gì? Vì sao không dùng danh sách chuỗi đơn thuần?*
   - **Trả lời:** Lưu bằng `list` chứa các `dict` (tạo từ hàm `tao_ban_ghi_lich_su` ở dòng 157 `src/utils.py`), mỗi `dict` có các khóa rõ nghĩa như `"che_do"`, `"thang"`, `"tien_thay_doi"`, `"so_du_sau"`. Nhờ lưu bằng `dict`, hàm `hien_thi_lich_su` (dòng 178) và `tinh_tong_ket` (dòng 267 `src/game_logic.py`) dễ dàng truy xuất `van["thang"]` để đếm chính xác số ván thắng/thua.
4. **Hỏi:** *Em đã kiểm thử những giá trị biên và ngoại lệ quan trọng nào trong 20 test case (`tests/test_bingo.py`)?*
   - **Trả lời:**
     - **Giá trị biên:** All-in thua về đúng `0` (`test_05`, dòng 66); 3 số giống nhau `[5, 5, 5]` ở CN2 (`test_07`, dòng 93); đủ 6 mốc biên tổng `0, 8` (`test_09`), `9, 18` (`test_10`), `19, 27` (`test_11`).
     - **Ngoại lệ (`ValueError`):** Cược `0` và âm (`test_13`), cược vượt số dư (`test_14`), chọn số `-1` và `10` (`test_15`), truyền cửa sai `"chan"` (`test_16`), nạp tiền `0` và âm (`test_18`). Tất cả đều kiểm tra bằng `try / except ValueError` thuần túy và đạt **20/20 PASSED**.

---

### 3. Câu hỏi cho Trần Thị Như Mai *(Thiết kế Giao diện, Lưu đồ `diagrams/` & Chương 3)*

1. **Hỏi:** *Giải thích ý nghĩa 4 loại hình khối em sử dụng trong các lưu đồ Draw.io (`diagrams/flowchart_all.drawio`)?*
   - **Trả lời:** Hình **Oval** biểu diễn điểm Bắt đầu/Kết thúc; **Hình bình hành** biểu diễn thao tác Nhập/Xuất dữ liệu (nhập số, in kết quả); **Hình chữ nhật** biểu diễn bước xử lý tính toán (quay số, cộng/trừ tiền); **Hình thoi** biểu diễn nhánh điều kiện rẽ Đúng/Sai (`so_du <= 0?`, `so_lan >= 2?`, `tong <= 8?`).
2. **Hỏi:** *Trong lưu đồ CN3 (`diagrams/flow_cn3.png`), vì sao nhánh kiểm tra `tong <= 18?` không cần viết lại điều kiện `tong >= 9`?*
   - **Trả lời:** Vì trước đó nhánh `tong <= 8?` đã đi theo nhánh **Sai** (tức là chắc chắn `tong > 8`, hay `tong >= 9` đối với số nguyên). Do đó câu lệnh `elif tong_ba_so <= 18:` (dòng 187 `src/game_logic.py`) tự động bao phủ chính xác đoạn `[9, 18]`.
3. **Hỏi:** *Tại sao nhóm lại tách mã nguồn thành 3 file (`game_logic.py`, `utils.py`, `main.py`) thay vì gộp hết vào 1 file?*
   - **Trả lời:** Tách 3 file giúp: (1) dễ chia việc song song giữa các thành viên mà không bị xung đột code trên GitHub; (2) tách riêng logic tính toán ra khỏi lệnh `input()`/`print()` nên `pytest` có thể kiểm thử tự động 20 test case ngay lập tức; (3) dễ tìm và sửa lỗi khi bảo trì.

---

### 4. Câu hỏi cho Nguyễn Ngọc Trà My *(Nhóm trưởng — Kế hoạch Excel, Khảo sát, Chương 1–2 & Tổng hợp Word)*

1. **Hỏi:** *Nhóm phân công công việc và theo dõi tiến độ như thế nào để tránh tình trạng làm dồn hay trễ hạn?*
   - **Trả lời:** Nhóm lập file `docs/PhanCongCongViec_Nhom8.xlsx` gồm 3 sheet liên kết công thức (`COUNTIF`, `COUNTIFS`, `AVERAGEIF`, `AVERAGE`), chia 15 công việc cụ thể qua 5 giai đoạn từ 01/12/2026 đến 19/12/2026, giao đúng thế mạnh từng người và gán mỗi thành viên 1 nhánh GitHub riêng không trùng tệp.
2. **Hỏi:** *Em trình bày nhanh công thức tính thưởng (1), (2), (3) trong Chương 3 báo cáo Word?*
   - **Trả lời:**
     - **(1) CN1:** Thắng thì `S_mới = S_cũ + C`; thua thì `S_mới = S_cũ - C`.
     - **(2) CN2:** Đếm `count >= 2` thì `S_mới = S_cũ + 2*C`; ngược lại `S_mới = S_cũ - C`.
     - **(3) CN3:** Đúng cửa Xỉu (`0–8`), Hòa (`9–18`) hoặc Tài (`19–27`) thì `S_mới = S_cũ + int(0.5*C)`; sai cửa thì `S_mới = S_cũ - C`.
3. **Hỏi:** *Khi người chơi nạp thêm tiền trong lúc đang chơi, công thức tính Lãi/Lỗ lúc thoát (CN0) có bị sai không?*
   - **Trả lời:** Không bị sai! Chương trình lưu riêng `von_ban_dau` và cộng dồn mọi lần nạp vào `tong_nap_them`. Khi thoát, hàm `tinh_tong_ket` (dòng 267 `src/game_logic.py`) tính `tong_von = von_ban_dau + tong_nap_them` rồi lấy `lai_lo = so_du_cuoi - tong_von`, nên lãi/lỗ phản ánh chính xác tuyệt đối số tiền thực tế thắng hoặc thua.

---

### 5. Câu hỏi cho Nguyễn Trần Anh Tú *(Slide 19 trang, Video Demo, Chương 5 & GitHub)*

1. **Hỏi:** *Quy trình đẩy bài và ghép code (Merge) của 5 thành viên trên GitHub ngày 19/12/2026 diễn ra thế nào?*
   - **Trả lời:** Bạn Nguyễn Hoài Ân (quản trị kho `DoAn_XoSoBingo_Nhom8`) đẩy khung dự án lên nhánh `main` trước kèm các tệp `.gitkeep` để tạo sẵn thư mục. Sau đó 4 thành viên còn lại upload đúng phần việc của mình lên 4 nhánh riêng (`feature/diagrams`, `feature/utils-test`, `docs/report`, `docs/slide-video`) và mở Pull Request về `main` để Nguyễn Hoài Ân kiểm tra và duyệt Merge, đảm bảo 0 xung đột file.
2. **Hỏi:** *Hạn chế lớn nhất hiện tại của chương trình là gì và nếu có thêm thời gian nhóm sẽ cải tiến điều gì trước tiên?*
   - **Trả lời:** Hiện tại dữ liệu lịch sử chỉ lưu trong RAM (tắt chương trình là mất) và giao diện là Console. Ưu tiên cải tiến đầu tiên là lưu số dư và lịch sử ra tệp CSV/JSON để người chơi mở lại vẫn giữ được tài khoản cũ, sau đó nâng cấp lên giao diện đồ họa Tkinter.

---

## PHẦN C: MẸO TRẢ LỜI VẤN ĐÁP ĐẠT ĐIỂM TỐI ĐA (CLO1 – CK7, CK8, CK9)
1. **Khi thầy hỏi “Chạy thử cho thầy xem”:** Luôn chủ động thử **1 trường hợp nhập sai** (nhập chữ hoặc cược vượt số dư) trước khi nhập đúng để chứng minh chương trình có xử lý ngoại lệ tốt.
2. **Khi thầy yêu cầu sửa code trực tiếp:** Nhớ ngay bảng Phần A — mở `src/game_logic.py` dòng **13–33**, sửa đúng hằng số `# [VẤN ĐÁP]`, giải thích gọn lý do rồi chạy lại `python src/main.py` cho thầy thấy kết quả thay đổi ngay lập tức.
3. **Khi thầy hỏi về kiểm thử:** Chạy `pytest -v` ngay trên Terminal VS Code để thầy thấy trực tiếp **20/20 PASSED** trong chưa tới 0.1 giây.
