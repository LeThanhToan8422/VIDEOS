# Nhánh `histories` — quy trình làm một video "Một Phút Sử Việt"

Kênh: **Một Phút Sử Việt** · loạt "Các trận đánh lịch sử Việt Nam" · mỗi trận **một video reel 9:16 hoàn chỉnh, tổng < 3 phút** (intro + thân + outro), không cắt shorts.
Đọc kèm `docs/VIDEO_PLAYBOOK.md` (mục "Nhánh histories" trong nhật ký) và `CLAUDE.md` (luật Kaggle). **Sau mỗi trận: cập nhật bảng "Các trận đã làm" bên dưới + nhật ký playbook.**

## 1. Các trận đã làm (KHÔNG làm lại; muốn làm lại phải được người dùng yêu cầu rõ)

| # | Trận | Năm | Hai phe (người dẫn) | Mã tập | Video | Độ dài | Trạng thái |
|---|------|-----|---------------------|--------|-------|--------|-----------|
| 01 | Bạch Đằng 1288 (kháng chiến Nguyên Mông lần 3) | 1288 | Trần Hưng Đạo `hungdao` · Ô Mã Nhi `omanhi` | `episodes/bd1288/` | `output/bd1288/bach_dang_1288.mp4` | 2:49 | xong, đã push |
| 02 | Bạch Đằng 938 (Ngô Quyền đánh Nam Hán) | 938 | Ngô Quyền `ngoquyen` · Hoằng Tháo `hoangthao` | `episodes/bd938/` | `output/bd938/ngo_quyen_bach_dang_938.mp4` | 2:41 | xong, đã push |
| 03 | Như Nguyệt 1077 (kháng chiến chống Tống) | 1077 | Lý Thường Kiệt `lythuongkiet` · Quách Quỳ `quachquy` | `episodes/nn1077/` | `output/nn1077/nhu_nguyet_1077.mp4` | ~2:47 | xong, đã push |
| 04 | Chi Lăng – Xương Giang (khởi nghĩa Lam Sơn) | 1427 | Lê Lợi `leloi` · Liễu Thăng `lieuthang` | `episodes/clxg1427/` | `output/clxg1427/chi_lang_xuong_giang_1427.mp4` | 2:17 | xong, đã push |
| 05 | Chương Dương – Hàm Tử (kháng chiến Nguyên Mông lần 2) | 1285 | Trần Quang Khải `quangkhai` · Toa Đô `toado` | `episodes/cdht1285/` | `output/cdht1285/chuong_duong_ham_tu_1285.mp4` | 2:05 | xong, đã push |

Lưu ý tránh trùng: hai trận trên đều là Bạch Đằng nhưng khác năm/phe — **không** làm "Bạch Đằng" lần thứ ba (981 Lê Hoàn là trận khác, nếu muốn làm phải xác nhận với người dùng). Chương Dương/Hàm Tử (1285) thuộc cuộc kháng chiến Nguyên Mông nhưng là trận riêng, chưa làm.
Gợi ý trận tiếp (CHƯA làm, mọi dữ kiện phải kiểm tra lại): Rạch Gầm – Xoài Mút 1785, Ngọc Hồi – Đống Đa 1789, khởi nghĩa Hai Bà Trưng 40–43.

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
