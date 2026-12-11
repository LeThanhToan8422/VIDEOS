# Series "CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM" — kênh MỘT PHÚT SỬ VIỆT

Mỗi trận = **một reel 9:16 hoàn chỉnh dưới 3 phút** (intro 5,2 s + thân + outro 9 s), không cắt shorts. Quy trình, luật kiểm chứng và bảng chi tiết các trận đã làm: `docs/HISTORIES_RULES.md`. File này chỉ là **danh sách và trạng thái** (cập nhật sau mỗi trận).

Luật chung: mốc/tên/địa danh phải đối chiếu ≥ 2 nguồn uy tín; đơn nguồn hoặc nguồn bất đồng thì bỏ hoặc ghi "tương truyền"; không dùng tên sau cho thời trước; không làm lại trận đã có trừ khi người dùng yêu cầu.

Trạng thái: ✅ xong và đã đăng · 🛠 đang làm · ⬜ chưa làm

## Mùa 1 — Nguyên Mông, Tống, Nam Hán, Minh (đã xong)

| # | Trận | Năm | Hai phe | Mã tập | Trạng thái |
|---|------|-----|---------|--------|-----------|
| 01 | Bạch Đằng 1288 | 1288 | Trần Hưng Đạo · Ô Mã Nhi | `ep01_bd1288` | ✅ |
| 02 | Bạch Đằng 938 | 938 | Ngô Quyền · Hoằng Tháo | `ep02_bd938` | ✅ |
| 03 | Như Nguyệt | 1077 | Lý Thường Kiệt · Quách Quỳ | `ep03_nn1077` | ✅ |
| 04 | Chi Lăng – Xương Giang | 1427 | Lê Lợi · Liễu Thăng | `ep04_clxg1427` | ✅ |
| 05 | Chương Dương – Hàm Tử | 1285 | Trần Quang Khải · Toa Đô | `ep05_cdht1285` | ✅ |

## Mùa 2 — từ thời Bắc thuộc đến Lý, Trần

| # | Trận | Năm | Hai phe | Mã tập | Trạng thái |
|---|------|-----|---------|--------|-----------|
| 06 | Khởi nghĩa Hai Bà Trưng (Mê Linh – Lãng Bạc) | 40–43 | Trưng Trắc · Mã Viện | `ep06_hbt40` | ✅ |
| 07 | Lê Hoàn đại phá quân Tống | 981 | Lê Hoàn · Hầu Nhân Bảo | `ep07_lh981` | ✅ |
| 08 | Lý Thường Kiệt tiến công Ung Châu | 1075–1076 | Lý Thường Kiệt · Tô Giám | `ep08_uc1075` | ✅ |
| 09 | Đông Bộ Đầu | 1258 | Trần Thái Tông · Ngột Lương Hợp Thai | `ep09_dbd1258` | ✅ |
| 10 | Bô Cô (Hậu Trần) | cuối 1408 | Giản Định Đế · Mộc Thạnh (Trương Phụ không có mặt ở trận này) | `ep10_bc1408` | ✅ |

## Mùa 3 — từ Lam Sơn đến Tây Sơn

| # | Trận | Năm | Hai phe | Mã tập | Trạng thái |
|---|------|-----|---------|--------|-----------|
| 11 | Tốt Động – Chúc Động | 1426 | Lê Lợi · Vương Thông | `ep11_tdcd1426` | ✅ |
| 12 | Rạch Gầm – Xoài Mút | 1785 | Nguyễn Huệ · quân Xiêm | `ep12_rgxm1785` | ✅ |
| 13 | Ngọc Hồi – Đống Đa | 1789 | Quang Trung · Tôn Sĩ Nghị | `ep13_nhdd1789` | ✅ |

## Mùa 4 — cận đại và hiện đại

| # | Trận | Năm | Hai phe | Mã tập | Trạng thái |
|---|------|-----|---------|--------|-----------|
| 14 | Trận Cầu Giấy (Hà Nội) | 1873 | Nguyễn Tri Phương / Hoàng Tá Viêm · Francis Garnier | `ep14_cg1873` | ✅ |
| 15 | Điện Biên Phủ | 1954 | Võ Nguyên Giáp · Christian de Castries | `ep15_dbp1954` | ✅ |
| 16 | Vân Đồn | 1288 | Trần Khánh Dư · Trương Văn Hổ | `ep16_vd1288` | ✅ (cảnh 3D low-poly) |

Chi tiết cần kiểm chứng kỹ của từng dòng (ngày âm/dương, quân số, tên tướng...) nằm ở mục 1b của `docs/HISTORIES_RULES.md`.

## Trận dự phòng (chỉ làm khi người dùng chọn; năm dưới đây là gợi ý, phải kiểm lại)

- Bà Triệu (khoảng 248)
- Lý Nam Đế – Triệu Quang Phục (thế kỷ 6)
- Phùng Hưng (791)
- Dương Đình Nghệ giành quyền tự chủ (931)
- Vạn Kiếp (1285–1288), không trùng nội dung tập 01 và 05
- Các cuộc kháng chiến sau 1954 (nếu muốn mở rộng mùa 4)

## Ghi chú vận hành

- Mỗi trận có mã tập riêng ở `episodes/<mã>/` (script, beats, plan, voice, sfx, sources); sản phẩm cuối ở `output/<mã>/`.
- Hai người dẫn = hai phe của trận, nhân vật vẽ bằng code trong `studio/characters/cast.js`.
- Đăng YouTube: xem `docs/PUBLISHING.md` (công cụ `studio/tools/publish.py` trên nhánh này, chỉ kênh Một Phút Sử Việt).
- Tiến độ: cả 16 tập đã xong và đã đăng lên kênh (11/12/2026). Tập 16 (Vân Đồn 1288) là tập đầu theo phong cách nhân vật 2D trong thế giới 3D low-poly.
