# Nhánh `histories` — quy trình làm một video "Một Phút Sử Việt"

Kênh: **Một Phút Sử Việt** · loạt "Các trận đánh lịch sử Việt Nam" · mỗi trận **một video reel 9:16 hoàn chỉnh, tổng < 3 phút** (intro + thân + outro), không cắt shorts.
Đọc kèm `docs/VIDEO_PLAYBOOK.md` (mục "Nhánh histories" trong nhật ký) và `CLAUDE.md` (luật Kaggle). **Sau mỗi trận: cập nhật bảng "Các trận đã làm" bên dưới + nhật ký playbook.**

## 1. Các trận đã làm (KHÔNG làm lại; muốn làm lại phải được người dùng yêu cầu rõ)

| # | Trận | Năm | Hai phe (người dẫn) | Mã tập | Video | Độ dài | Trạng thái |
|---|------|-----|---------------------|--------|-------|--------|-----------|
| 01 | Bạch Đằng 1288 (kháng chiến Nguyên Mông lần 3) | 1288 | Trần Hưng Đạo `hungdao` · Ô Mã Nhi `omanhi` | `episodes/ep01_bd1288/` | `output/ep01_bd1288/ep01_bach_dang_1288.mp4` | 2:49 | xong, đã push |
| 02 | Bạch Đằng 938 (Ngô Quyền đánh Nam Hán) | 938 | Ngô Quyền `ngoquyen` · Hoằng Tháo `hoangthao` | `episodes/ep02_bd938/` | `output/ep02_bd938/ep02_ngo_quyen_bach_dang_938.mp4` | 2:41 | xong, đã push |
| 03 | Như Nguyệt 1077 (kháng chiến chống Tống) | 1077 | Lý Thường Kiệt `lythuongkiet` · Quách Quỳ `quachquy` | `episodes/ep03_nn1077/` | `output/ep03_nn1077/ep03_nhu_nguyet_1077.mp4` | ~2:47 | xong, đã push |
| 04 | Chi Lăng – Xương Giang (khởi nghĩa Lam Sơn) | 1427 | Lê Lợi `leloi` · Liễu Thăng `lieuthang` | `episodes/ep04_clxg1427/` | `output/ep04_clxg1427/ep04_chi_lang_xuong_giang_1427.mp4` | 2:17 | xong, đã push |
| 05 | Chương Dương – Hàm Tử (kháng chiến Nguyên Mông lần 2) | 1285 | Trần Quang Khải `quangkhai` · Toa Đô `toado` | `episodes/ep05_cdht1285/` | `output/ep05_cdht1285/ep05_chuong_duong_ham_tu_1285.mp4` | 2:05 | xong, đã push |
| 06 | Khởi nghĩa Hai Bà Trưng (Mê Linh – Lãng Bạc) | 40–43 | Trưng Trắc · Mã Viện | `episodes/ep06_hbt40/` | `output/ep06_hbt40/ep06_hai_ba_trung_40.mp4` | 2:02 | xong, đã đăng (https://youtu.be/fiUOxUG9VV4) |
| 07 | Lê Hoàn đại phá quân Tống (Bạch Đằng – Chi Lăng) | 981 | Lê Hoàn · Hầu Nhân Bảo | `episodes/ep07_lh981/` | `output/ep07_lh981/ep07_le_hoan_981.mp4` | 2:07 | xong, đã đăng (https://youtu.be/2Y6mK-A0XRo) |
| 08 | Lý Thường Kiệt tiến công Ung Châu | 1075–1076 | Lý Thường Kiệt · Tô Giám | `episodes/ep08_uc1075/` | `output/ep08_uc1075/ep08_ung_chau_1075.mp4` | 2:03 | xong, đã đăng (https://youtu.be/Wpu5JlptQ4Q) |
| 09 | Đông Bộ Đầu (kháng chiến Nguyên Mông lần 1) | 1258 | Trần Thái Tông · Ngột Lương Hợp Thai | `episodes/ep09_dbd1258/` | `output/ep09_dbd1258/ep09_dong_bo_dau_1258.mp4` | 2:10 | xong, đã đăng (https://youtu.be/bbLOMxiww84) |
| 10 | Bô Cô (Hậu Trần) | 1408 | Giản Định Đế · Mộc Thạnh | `episodes/ep10_bc1408/` | `output/ep10_bc1408/ep10_bo_co_1408.mp4` | 2:01 | xong, đã đăng (https://youtu.be/aRipRZZ_hjs) |
| 11 | Tốt Động – Chúc Động (khởi nghĩa Lam Sơn) | 1426 | Lê Lợi · Vương Thông | `episodes/ep11_tdcd1426/` | `output/ep11_tdcd1426/ep11_tot_dong_chuc_dong_1426.mp4` | 2:07 | xong, đã đăng (https://youtu.be/JPAkYhj7EgA) |
| 12 | Rạch Gầm – Xoài Mút | 1785 | Nguyễn Huệ · quân Xiêm (Chiêu Tăng) | `episodes/ep12_rgxm1785/` | `output/ep12_rgxm1785/ep12_rach_gam_xoai_mut_1785.mp4` | 2:04 | xong, đã đăng (https://youtu.be/f4jep4GQX3E) |
| 13 | Ngọc Hồi – Đống Đa | 1789 | Quang Trung · Tôn Sĩ Nghị | `episodes/ep13_nhdd1789/` | `output/ep13_nhdd1789/ep13_ngoc_hoi_dong_da_1789.mp4` | 2:06 | xong, đã đăng (https://youtu.be/-qFHrPlnzqE) |
| 14 | Cầu Giấy lần thứ nhất | 1873 | Hoàng Tá Viêm · Francis Garnier | `episodes/ep14_cg1873/` | `output/ep14_cg1873/ep14_cau_giay_1873.mp4` | 2:08 | xong, đã đăng (https://youtu.be/ftew8CrCyTg) |
| 15 | Điện Biên Phủ | 1954 | Võ Nguyên Giáp · Christian de Castries | `episodes/ep15_dbp1954/` | `output/ep15_dbp1954/ep15_dien_bien_phu_1954.mp4` | 2:06 | xong, đã đăng (https://youtu.be/Paf_zfRkvO4) |
| 16 | Vân Đồn | 1288 | Trần Khánh Dư · Trương Văn Hổ | `episodes/ep16_vd1288/` | `output/ep16_vd1288/ep16_van_don_1288.mp4` | 2:08 | xong, đã đăng (https://youtu.be/os5ixGgjO4M), cảnh 3D low-poly |

Lưu ý tránh trùng: hai trận trên đều là Bạch Đằng nhưng khác năm/phe — **không** làm "Bạch Đằng" lần thứ ba (981 Lê Hoàn là trận khác, nếu muốn làm phải xác nhận với người dùng). Chương Dương/Hàm Tử (1285) thuộc cuộc kháng chiến Nguyên Mông nhưng là trận riêng, chưa làm.
## 1b. LỘ TRÌNH SERIES "Các trận đánh lịch sử Việt Nam" (làm theo THỨ TỰ này)

**Tập 06–15 đã làm xong (xem mục 1).** Khi người dùng nói "làm tập tiếp" thì lấy trận kế tiếp trong danh sách dự phòng (hỏi người dùng chọn). Mỗi trận vẫn phải qua quy trình ở mục 2 (kiểm chứng ≥2 nguồn uy tín, không bịa số liệu); năm/tên ở đây chỉ là gợi ý **phải kiểm tra lại** khi làm. Làm xong thì chuyển dòng sang bảng mục 1 và đánh dấu ✅ ở đây.

Thứ tự theo "mùa": mùa 1 (tập 01–05) đã xong (Nguyên Mông, Tống, Nam Hán, Minh). Mùa 2 đi từ thời Bắc thuộc đến Lý, Trần; mùa 3 từ Hồ, Lê đến Tây Sơn; mùa 4 là thời cận–hiện đại.

| Tập | Trận | Năm | Hai phe (người dẫn gợi ý) | Ghi chú / điểm cần kiểm chứng kỹ |
|-----|------|-----|---------------------------|----------------------------------|
| 06 | Khởi nghĩa Hai Bà Trưng (Mê Linh – Lãng Bạc) | 40–43 | Trưng Trắc · Mã Viện | Năm khởi nghĩa 40 và thất bại 43 (sử cũ vs. sử hiện đại); nơi cuối cùng (Cấm Khê / Lãng Bạc) và cái chết của hai Bà còn tranh cãi → "tương truyền". Cần hình ảnh nữ tướng mới (cast), voi trận. |
| 07 | Lê Hoàn đại phá quân Tống (Bạch Đằng – Chi Lăng) | 981 | Lê Hoàn · Hầu Nhân Bảo | Chi tiết hai trận (Bạch Đằng 981, Chi Lăng 981) nguồn lệch nhau; trùng địa danh với tập 02/04 → phải nhấn "khác năm, khác phe, khác tướng"; hỏi người dùng nếu muốn đổi tên. |
| 08 | Lý Thường Kiệt tiến công Ung Châu (đánh trước chặn giặc) | 1075–1076 | Lý Thường Kiệt · Tô Giám | Tiền đề của tập 03; tránh lặp lại nội dung (tập 03 đã nói ngắn gọn). Ngày tháng: đối chiếu lịch âm/dương. |
| 09 | Đông Bộ Đầu (kháng chiến Nguyên Mông lần 1) | 1258 | Trần Thái Tông · Ngột Lương Hợp Thai | Ngày 29/1/1258 hay lịch âm; quân số bỏ; "đầu thần chưa rơi xuống đất" là lời Trần Thủ Độ — chỉ đơn nguồn trước, kiểm tra. |
| 10 | Bô Cô (Hậu Trần) | 1408 | Trần Quý Khoáng · Trương Phụ | Chọn trận có đủ nguồn; người dẫn: Trần Quý Khoáng (Trùng Quang) / Giản Định Đế (khác nhau theo trận). Phải phân biệt hai trận Bô Cô – Đông Bộ Đầu cùng thời kỳ. |
| 11 | Tốt Động – Chúc Động (khởi nghĩa Lam Sơn) | 1426 | Lê Lợi · Vương Thông | Tiền đề của tập 04; ngày/tháng (cuối 1426) lệch giữa nguồn → chỉ nói "cuối năm". |
| 12 | Rạch Gầm – Xoài Mút | 1785 | Nguyễn Huệ · Xiêm | Năm 1785; số quân Xiêm bỏ; tránh nói quá về "5 vạn". |
| 13 | Ngọc Hồi – Đống Đa | 1789 | Quang Trung (Nguyễn Huệ) · Tôn Sĩ Nghị | Ngày giáp Tết Kỷ Dậu (âm lịch) → đối chiếu dương lịch; lời hiệu triệu và lời Hoàng Lê nhất thống chí là nguồn thứ cấp. |
| 14 | Trận Cầu Giấy (Hà Nội) | 1873 | Nguyễn Tri Phương / Hoàng Tá Viêm · Francis Garnier | Ngày 21/12/1873; nguồn tiếng Pháp và tiếng Việt cần đối chiếu. |
| 15 | Điện Biên Phủ | 1954 | Võ Nguyên Giáp · Christian de Castries | Nhiều giai đoạn (13/3–7/5/1954); chỉ nêu mốc chắc chắn; số liệu quân bỏ; trận lớn → có thể cần video nhịp nhiều hơn (nhưng vẫn < 3 phút). |

Ứng viên dự phòng (đưa vào bảng khi người dùng muốn): Bà Triệu (248), Lý Nam Đế – Triệu Quang Phục (thế kỷ 6), Phùng Hưng (791), Dương Đình Nghệ – giành quyền tự chủ (931), Vạn Kiếp (1285–1288) — **không** trùng nội dung tập 01/05, Đông Bộ Đầu → đã có tập 09.

## 2. Các bước (theo thứ tự)

1. **Chọn trận**: đối chiếu bảng trên. Người dùng thường gửi sẵn kịch bản + storyboard 8 cảnh; "cải thiện hoặc làm theo ý bạn" nghĩa là được tự sửa kịch bản.
2. **Kiểm chứng lịch sử (bắt buộc, luôn luôn đúng mốc)**: người dùng nhấn mạnh "không được phép sai các mốc lịch sử". Kể cả khi kịch bản do người dùng gửi, vẫn phải kiểm lại từng năm/tên/địa danh/diễn biến trước khi viết lời đọc.
   - **Nguồn uy tín**: ưu tiên sử liệu gốc và công trình sử học (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử/Nguyên sử qua bản dịch/nghiên cứu), Wikipedia có chú thích dẫn nguồn, báo/tạp chí của cơ quan nhà nước hoặc viện nghiên cứu (Viện Sử học, tạp chí chuyên ngành, báo Nhân Dân, Quân đội nhân dân…). Không dựa vào blog/mạng xã hội/video không dẫn nguồn.
   - **Đối chiếu ít nhất 2 nguồn độc lập** cho mỗi mốc ngày/năm và sự kiện chính; dùng WebSearch rồi đọc trang gốc (agent `web-fetch`) khi cần ngày chính xác. Không tin bản tóm tắt tự động: đọc văn bản gốc.
   - Mốc nào chỉ có 1 nguồn hoặc các nguồn lệch nhau (quân số, thương vong, ngày chính xác, tác giả...) thì **bỏ hoặc nói chung/"tương truyền"**, không chọn bừa. Đổi lịch âm/dương phải kiểm lại.
   - **Lưu nguồn**: ghi các nguồn đã dùng và những điểm đã sửa/bỏ vào mục "Mốc đã kiểm" của nhật ký playbook (hoặc `episodes/<id>/sources.md`). Khi báo cáo cho người dùng, nêu rõ mốc nào đã đối chiếu, mốc nào bỏ vì nguồn bất đồng.
   - Không dùng tên/khái niệm thời sau cho thời trước (938 không gọi "Đại Việt").
   - Không dùng tên thời sau cho thời trước (938 không gọi "Đại Việt" → "quân ta"/"quân của Ngô Quyền").
   - Chi tiết các nguồn bất đồng (ai bắt tướng địch, số quân...) thì **bỏ hoặc nói chung**, không chọn bừa.
   - Ghi những điểm đã sửa trong nhật ký playbook.
3. **Kịch bản** `episodes/<id>/script.md`: 5 phần (Mở đầu · Bối cảnh · Kế hoạch · Diễn biến · Kết quả & dấu ấn), ~40–45 nhịp, thân ≈ 2:25–2:35 (intro 5,2 s + outro 9 s + thân phải < 3:00). **Không nói tên kênh trong thân** (intro/outro lo); kết bằng câu chốt của trận. `build_beats.py` (copy từ tập gần nhất) tách nhịp, đổi số/năm sang chữ đọc, sinh `beats.json` + `voice/run.py`.
4. **Nhân vật**: hai người dẫn = hai phe của trận, vẽ bằng code (`studio/characters/cast.js`, mũ trong `HATS` ở `rig.js`, áo `outfit()`); không dùng ảnh AI, không dùng lại nhân vật của trận khác. Biểu cảm đổi theo diễn biến qua `mood`.
5. **Cảnh** `episodes/<id>/plan.js`: dùng lại `studio/engine/scenes_war.js` + `war.js` (armada, warmap, banner, triple, titlecard, march, village, naval, ambush, stakes, river, date, result, invasions, victory, lessons, endcard, hero, events, coloa, endcard2, intro/outro). Cần cảnh mới thì thêm vào đó, đừng tạo engine riêng. Mô hình `river` (mực triều `lv` + giai đoạn `ph`) dùng cho trận thủy chiến; cao trào dùng `cam {shake, pulse}`. Nhãn bọc `<!--UI-->…<!--/UI-->` để không bị zoom. Duyệt ảnh tĩnh (`render_ep.mjs <ep> still t1,t2,…`) trước khi render đầy đủ; nhớ ảnh tĩnh trước khi có giọng chỉ là giờ ước lượng.
6. **Giọng**: VieNeu "Hải Đăng" trên Kaggle (`bash studio/tools/kaggle_run.sh <ep>`, luật trong CLAUDE.md: QUEUED → xóa + đẩy lại; một key/job; không tự đổi key — key 1 hay nghẽn, hỏi người dùng rồi dùng `KEY_IDX=2`). Sửa một câu: job nhỏ chỉ gồm câu đó rồi thay file wav. `timeline_ep.py <ep>` sau khi có wav.
7. **Âm thanh**: `episodes/<id>/sfx.json` (cue theo id nhịp) → `python -X utf8 studio/tools/sfx_ep.py <ep>`; lấy bản của trận gần nhất làm mẫu (nền, biển, trống, tù và, va chạm, lửa, boom kết).
8. **Render**: Node 22 (`C:/Users/as/AppData/Local/nvm/v22.22.2/node.exe studio/tools/render_ep.mjs <ep> frames 4`, ~4 khung/s, ~20 phút). Đổi độ dài, tên kênh hay `BRAND` ⇒ phải render lại **toàn bộ** (thanh tiến trình theo tổng thời lượng). Khung đã có thì bỏ qua (xóa `build/<ep>/frames` khi cần làm lại).
9. **Ghép**: mux thân (voice 1.0 + sfx 0.55, `amix normalize=0`, `alimiter 0.95`, crf 18) → `python -X utf8 studio/tools/attach_hist.py <ep> <thân.mp4> output/<ep>/<tên>.mp4` (intro + thân + outro). Kiểm tra độ dài < 3:00 và `volumedetect` (max ≈ -0.3 dB).
10. **Kết thúc**: cập nhật bảng ở mục 1, nhật ký playbook (bài học mới), README nếu có công cụ mới. **Chỉ commit/push khi người dùng bảo**, trên nhánh `histories`. Video mp4 và `build/` không commit.

## 3. Nhận diện kênh (đã cố định)
- Tên: **MỘT PHÚT SỬ VIỆT** (`BRAND.name`), nhãn `TRẬN NN`, series "CÁC TRẬN ĐÁNH LỊCH SỬ VIỆT NAM", theme `history`, màu nhấn `#c8312b`.
- Ảnh gốc của người dùng: `studio/assets/brand/` (huy hiệu trống đồng + kiếm, banner, bản nền đỏ). Intro `episodes/hintro`, outro `episodes/houtro` (giọng `episodes/hbrand`) đã làm xong — **dùng lại**, không làm lại; chỉ ghép bằng `attach_hist.py`.

## 4. Lỗi hay gặp
- Node mặc định 16 không chạy được render → dùng Node 22.
- Cổng 8140 bận khi render song song → đặt `PORT=81xx` khác nhau.
- Nhãn bị cắt khi zoom camera → bọc `UI`.
- Logo trộn `screen` lộ viền vuông nếu thiếu mặt nạ tròn; ảnh phải nằm trong `BRAND.assets` để được tải trước (không thì khung đầu trắng).
- Lời đọc thay đổi mà quên chạy lại timeline/sfx → lệch âm thanh với hình.

## Đăng mạng xã hội (MANDATORY)

- **Mọi bài đăng, ở mọi nền tảng (YouTube, Facebook, TikTok, ...), PHẢI có thumbnail/ảnh bìa** (`output/<ep>/thumbnail_v.jpg`); thumbnail là một phần thu hút người xem. Không đăng video thiếu thumbnail.
- Buffer API không nhận ảnh bìa riêng cho Facebook và TikTok (`thumbnailUrl` bị từ chối; `thumbnailOffset` chỉ hỗ trợ Instagram/TikTok/Pinterest). Cách làm: chèn `thumbnail_v.jpg` làm 0,2 s đầu video (`publish_tiktok.bake`). `publish_facebook.py` (Reels lên fanpage Một Phút Sử Việt) dùng cách này và dừng nếu thiếu ảnh bìa.
- Gói Buffer free: tối đa 10 bài chờ mỗi kênh.
