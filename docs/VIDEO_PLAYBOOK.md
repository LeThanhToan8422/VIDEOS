# VIDEO PLAYBOOK — Cách làm video SAU ĐỒNG TIỀN (pipeline chibi 2D)

> Tài liệu sống. **Trước khi làm video mới: đọc hết. Sau mỗi video: cập nhật mục 9 (Nhật ký) và sửa mục nào đã cải tiến.**
> Cấu trúc thư mục và các lệnh nhanh: xem `README.md`. **Mọi lệnh chạy từ gốc repo.**

Kênh **SAU ĐỒNG TIỀN** ("Hiểu về tiền. Hiểu về cuộc sống."), series **NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ**. Phong cách: phim tài liệu kể chuyện tiếng Việt, **hoạt hình chibi 2D vẽ bằng code (pycairo, mục 2)** với nhân vật hợp câu chuyện, nền nhiều lớp có ánh sáng + giọng kể + phụ đề từng cụm từ. Chỉ làm video dọc 9:16 (1080x1920, 30fps).
Mỗi tập gồm: **1 video dài** (10–13 phút, cho YouTube/Facebook) + **nhiều short** cắt từ các phần (cho Shorts/Reels/TikTok).

---

## 0. Quy trình một tập (checklist)

1. **Kịch bản** → `episodes/<ep>/script.md` (người dùng cung cấp; chia thành các PHẦN có tiêu đề). Giữ nguyên lời văn, chỉ bỏ rác trích dẫn web (vd "Ngân hàng Anh+1").
2. **Chia nhịp** → `python episodes/<ep>/build_beats.py` ra `beats.json` (mỗi nhịp = một câu đọc, kèm bản `tts` đã chuẩn hóa số/viết tắt).
3. **Giọng** → `bash studio/tools/kaggle_run.sh <ep>` (mục 1), ra `build/<ep>/wavs/b001.wav…`.
4. **Timeline** → `python studio/tools/timeline_ep.py <ep>` ra `build/<ep>/timeline.json` + `voice.wav` (mục 3).
5. **Thiết kế cảnh** → nền/nhân vật/ánh sáng trong `studio/series/sdt/` (mục 2, 4–5). Nhân vật **phải hợp câu chuyện**.
6. **Xem khung tĩnh trước** và duyệt với người dùng; chỉ render dài khi ảnh đã đẹp.
7. **Render toàn bộ** theo mục 4–5 (chạy nền).
8. **Ghép tiếng** bằng ffmpeg (mục 5) → `output/<ep>/sau_dong_tien_<ep>_raw.mp4`, rồi **thêm intro/outro kênh** (mục 5.1) → `sau_dong_tien_<ep>.mp4`. Kiểm tra độ dài, âm lượng, vài khung hình.
9. **Shorts**: `python -X utf8 studio/tools/make_shorts.py <ep>` → `output/<ep>/shorts/` (mục 6).
10. **Cập nhật tài liệu này (mục 9)**, commit; chỉ push khi người dùng yêu cầu.

Quy tắc làm việc với người dùng: chia giai đoạn, đưa ảnh trước/sau để duyệt từng giai đoạn; không đổi hướng lớn (vd chuyển sang ảnh AI) khi chưa được yêu cầu; nhân vật phải hợp nội dung (mục 2.1).

---

## 1. Giọng (TTS)

### 1.1 Người kể chuyện — VieNeu-TTS giọng "Hải Đăng"
- Mô hình mã nguồn mở `vieneu` (pip), 48 kHz, giọng nam miền Bắc đọc tin/kể chuyện (có 25 giọng cài sẵn: `Vieneu().list_preset_voices()`).
- Chạy trên **GPU Kaggle**: `episodes/<ep>/voice/run.py` (+ `kernel-metadata.json`, id dạng `minchill/sdt-<ep>-voice`). `run.py` **nhúng cứng** mảng `LINES` lấy từ trường `tts` của `beats.json` — **đổi kịch bản thì phải sinh lại `LINES`**. Mỗi nhịp một file `b{id:03d}.wav`.
- Hạn chế: VieNeu **không trả mốc thời gian từng từ**.

### 1.2 Quy tắc Kaggle (bắt buộc, chi tiết trong `CLAUDE.md`)
- Sau `kaggle kernels push`, kiểm tra trạng thái trong ~8 giây. `QUEUED` = sẽ không chạy → `kaggle kernels delete <owner>/<slug> -y` rồi đẩy lại, lặp tới khi `RUNNING`, sau đó chờ `COMPLETE`.
- Mặc định dùng key 1; **chỉ đổi key khi người dùng yêu cầu** (`KEY_IDX=1 bash studio/tools/kaggle_run.sh …`; key 2 = tài khoản `minhaydoi`, key 3 = `lthkimchung`). Mỗi lúc thường chỉ một vòng lặp (tối đa 2 phiên GPU, quá sẽ lỗi "Maximum batch GPU session count of 2"); người dùng có thể yêu cầu chạy 2 job song song, cái nào `RUNNING`/`COMPLETE` trước thì dùng rồi hủy cái còn lại.
- `bash studio/tools/kaggle_run.sh <ep>` làm trọn quy trình trên và tải wav về `build/<ep>/wavs/`. Khóa ở `.secrets/kaggle_keys.json` (không bao giờ in ra hay commit).

### 1.3 Chưa làm
- Giọng riêng cho từng nhân vật (mỗi nhân vật một giọng VieNeu) và nhép miệng theo biên độ âm thanh (rig đã có tham số `talk` 0–1 nhưng chưa nối với âm thanh).
- Giọng đọc cho thẻ mở/cuối của shorts (hiện chỉ có chữ).
- Nhạc nền và hiệu ứng âm thanh (hiện chỉ có giọng đọc).

---

## 2. Nhân vật, nền, ánh sáng — `studio/` (PHONG CÁCH DUY NHẤT)

**Phong cách cũ (SVG + Chrome, nhân vật que trắng) đã bị xóa khỏi repo (22/12/2026) theo yêu cầu người dùng. Tuyệt đối không dựng lại hay làm theo kiểu đó.** Muốn xem lại thì dùng git history, nhưng không đưa vào video mới.

Phong cách mới lấy từ `D:\Projects\VIDEOS_2D_3D` (series Tây Du Ký 4.0): hoạt hình **chibi 2D pycairo**, viền mực, tô cel có bóng + điểm sáng + rim light, **nền nhiều lớp** (far/mid/ground/props/fg) có parallax, ánh sáng theo từng cảnh, bloom + grain + vignette, khớp miệng (viseme) theo chữ Việt + chớp mắt, phụ đề từng từ (từ đang đọc tô hồng). Khổ **dọc 9:16 1080x1920, 30 fps** (engine đọc `SDT_W`/`SDT_H`).
- Engine dùng chung: `studio/engine/` (`chibi.py` bộ vẽ + mặt, `bg.py` công cụ nền + Layers, `stage.py` ghép lớp + camera + ánh sáng, `anim.py` khớp miệng, `dialogue.py`, `acting.py`).
- Series: `studio/series/sdt/` — `characters.py` (nhân vật), `lighting.py` (preset ánh sáng, tên = tên cảnh), `backgrounds/scenes.py` (nền mỗi cảnh, chạy để xuất lớp PNG), `pilot_clip.py` (mẫu dựng một đoạn: giọng + khớp miệng + camera + phụ đề -> mp4).
- Khung tạm ở `build/2d/sdt/`, video thử ở `output/_test/`.
- **Nhân vật phải hợp câu chuyện** (vd ep30: anh Nam chủ quán cà phê Đà Nẵng). Không dùng lại dàn nhân vật chủ đề khác.
- Quy trình duyệt: nhìn ảnh thật ở 3 mức (toàn khung, cận, ghép nhân vật vào cảnh), tự chấm khó tính, báo điểm thật; duyệt từng giai đoạn với người dùng trước khi render dài.
- Mẹo kỹ thuật: camera `focus` phải nằm trong `clampf` (nếu không sẽ lộ viền ngoài lớp vẽ); `brow=(nâng, góc)` với góc > 0 là GIẬN; màu hex phải đủ 6 ký tự; ~10 s/khung hình 1080x1920 trên 1 lõi, dùng `cv2.setNumThreads(1)` + Pool.
- Chưa làm: cảnh sơ đồ/số liệu (biểu đồ, thẻ chữ) theo phong cách mới, nhiều nhân vật + tư thế, cảnh theo từng PHẦN của tập, chuyển cảnh.

## 3. Dòng thời gian và phụ đề — `studio/tools/timeline_ep.py`

Đầu vào: `beats.json` + `build/<ep>/wavs/`. Đầu ra: `build/<ep>/timeline.json` và `voice.wav`.
- Cắt khoảng lặng đầu/cuối từng wav (ngưỡng biên độ 300), rồi xếp nối tiếp: mở đầu `LEAD = 0.5s`; khoảng nghỉ **0.2s** giữa các nhịp, **0.6s** khi hết đoạn văn (`para_end`); thêm 1.2s cuối. Tổng thời lượng theo giọng, không cố định (ep02: 791s = 13,2 phút, 195 nhịp).
- `timeline.json`: `beats[{id,part,start,end,speech_end}]`, `parts[{part,title,start}]` (tiêu đề rút gọn ≤ 30 ký tự cho nhãn PHẦN), `chunks[{s,e,text}]` (phụ đề).
- **Phụ đề**: nhóm 2–3 từ một cụm, chia thời gian trong cửa sổ đọc theo **số ký tự** (không có mốc từng từ thật) nên có thể lệch nhẹ; hiệu ứng "nảy" khi xuất hiện. Hiển thị ở y=1245 (chữ trắng viền đen dày, Segoe UI Black 96px).
- Nếu chưa có wav thật, script ước lượng 0.34s/từ để dựng thử.
- Cải tiến cần làm: dùng Whisper trên Kaggle để có mốc từng từ chính xác.

---

## 4–5. Dựng cảnh, render và ghép (phong cách chibi)

- Mỗi tập: viết nền các cảnh trong `studio/series/sdt/backgrounds/scenes.py`, nhân vật trong `characters.py`, ánh sáng trong `lighting.py`; script dựng theo mẫu `pilot_clip.py` (đọc `beats.json` + `build/<ep>/timeline.json`, tính thời gian từng từ, khớp miệng, camera, phụ đề, pipe khung hình vào ffmpeg).
- Xem ảnh tĩnh trước (`pilot_still.py` hoặc `pilot_clip.py <giây>`), duyệt rồi mới render cả đoạn.
- Render song song bằng `multiprocessing.Pool` (số lõi − 1), ghi thẳng vào ffmpeg (libx264 crf 18, aac). Không chạy 2 bản render cùng lúc.
- Đổi giọng/timeline ⇒ thời lượng đổi ⇒ phải render lại.
- Kiểm tra cuối: độ dài khớp `timeline.json`, `volumedetect`, xem vài khung, nghe đối chiếu phụ đề. Sau đó thêm intro/outro (5.1) và cắt shorts (mục 6).

### 5.1 Intro / outro của kênh — `studio/tools/brand.py`
Nhận diện cố định của kênh SAU ĐỒNG TIỀN, **chỉ dùng cho kênh này**, chuyển từ dự án VIDEO-ANIMATION (nơi nó được dựng bằng Python + PIL/numpy, không cần Chrome): **intro 5 s** (xu vàng khắc ₫ rơi, lật, chạm "ting" → tên kênh vàng kim loại + khẩu hiệu "Hiểu câu chuyện phía sau mỗi đồng tiền") và **outro 16 s** (xu xoay, "Cảm ơn bạn đã xem", nút ĐĂNG KÝ bấm → ĐÃ ĐĂNG KÝ, chuông rung).
- Lời ở `brand/loi.json`; giọng **Hải Đăng** (cùng giọng video) sinh bằng `bash studio/tools/kaggle_run.sh brand/voice` → `build/brand/wavs/`. Tiếng xu tự tổng hợp bằng numpy.
- Quy trình (chỉ làm lại khi đổi lời/hình): `brand.py voice` (cắt khoảng lặng, ra `intro.wav/outro.wav/coin.wav`) → `brand.py still` (xem khung mẫu) → `brand.py build` (ra `build/brand/intro.mp4, outro.mp4`, 1080x1920, 30 fps) → `brand.py attach <raw.mp4> <ra.mp4>` (mã hoá lại để khớp định dạng; video thêm 21 s).
- Hoạt hình thiết kế ở 24 khung/giây, xuất 30 bằng cách lấy mẫu khung phân số (không giật).
- Thẻ mở/cuối của shorts (mục 6) dùng cùng phong cách (`brand.short_cards`). Short **không** gắn intro/outro dài.

---

## 6. Shorts — `studio/tools/make_shorts.py`

- Cắt từ video dài theo **các PHẦN** (ranh giới nhịp), đoạn quá dài (>~150 s) thì tách đôi ở ranh giới ý. ep02: 8 short (88–140 s), phần 5 tách thành hai. Danh sách ở mảng `SHORTS` đầu file.
- **Mỗi short phải liên kết với các short khác ở đầu và cuối (yêu cầu của người dùng)**:
  - Thẻ mở đầu 3 s: "SAU ĐỒNG TIỀN · TẬP N · PHẦN k/M", tên phần này, và "Trước đó: <tên phần trước>" (short đầu ghi "Mở đầu tập N").
  - Thẻ cuối 3 s: "PHẦN k/M · HẾT" + "Tiếp theo: <tên phần sau>"; short cuối dẫn sang tập kế (ep02 → ep03: "Điều gì xảy ra nếu hàng triệu người đồng loạt rút tiền khỏi ngân hàng?").
- Thẻ dựng bằng `brand.short_cards` (cùng nhận diện với intro/outro: xu vàng xoay, tia sáng, bụi vàng, chữ vàng kim loại, chấm tiến độ phần; thẻ mở 4 s, thẻ cuối 5 s, tiếng xu). **Bài học:** bản đầu dùng `drawtext` trên nền navy trơn trông nghèo nàn và `line_spacing` làm vỡ bố cục — đã bỏ.
- Thêm tập mới: sửa `SHORTS`, tên tập, câu dẫn sang tập sau trong script.
- Nâng cấp mong muốn: đọc thành tiếng câu nối; cắt short ngắn hơn (<60 s) nếu người dùng muốn.

---

## 7. Công cụ và môi trường
Node (`puppeteer-core`, Chrome cài sẵn ở `C:/Program Files/Google/Chrome`), Python (`kaggle`, `imageio-ffmpeg`), Windows/PowerShell/Git Bash. Phông Segoe UI Black có sẵn trên Windows (cần cho cả engine và thẻ shorts).

## 8. Git
Repo: https://github.com/LeThanhToan8422/VIDEOS (nhánh `master`). Không commit: `.secrets/`, `node_modules/`, `build/`, `output/`, `reference/`, `*.mp4 *.wav *.mp3`. Chỉ commit/push khi người dùng yêu cầu.

---

## 9. Nhật ký các tập

> Các tập ep02–ep30 bên dưới được làm bằng PHONG CÁCH CŨ (SVG + Chrome) đã xóa; chi tiết `plan.js`/`render_ep.mjs` chỉ còn là lịch sử, KHÔNG làm theo. Tập mới theo mục 2 và 4–5.

### Ep02–ep30 (làm bằng phong cách SVG cũ, đã xóa)
Video dài + shorts của ep02–ep30 đã render và nằm trong `output/` để đăng bài; dữ liệu mỗi tập (`script.md`, `beats.json`, `voice/`, `publish.json`, `shorts.json`) vẫn dùng được cho phong cách mới. Chi tiết kỹ thuật kiểu cũ đã bị xóa khỏi tài liệu.

### 22/12/2026 — Chuyển sang phong cách chibi 2D (clip thử ep30 phần 1, 16,6 s)
- Cảnh: quán "Cà phê Nam" ở Đà Nẵng, nhân vật anh Nam. Giọng dùng lại `build/ep30/` (Hải Đăng). Dựng bằng `studio/series/sdt/pilot_clip.py`, ra `output/_test/sdt_pilot_cafe.mp4`.
- Bài học: brow góc > 0 là giận; chữ hex phải đủ 6 ký tự; focus camera phải qua `clampf`; nhân vật quá to che biển hiệu (R≈160 ở cảnh rộng); render ~10 s/khung trên 1 lõi nên phải chạy Pool và tắt đa luồng cv2 trong worker.

### 23/12/2026 — Viết kịch bản Series 05 (ep31–ep40, video 41–50), chưa dựng
- Quy trình: tra cứu WebSearch -> viết `script.md` (10 PHẦN, 2.200–2.700 chữ nói, nhân vật giả định mỗi tập) -> tự duyệt khó tính (soát số, giảm suy diễn, cắt lặp giữa các tập) -> `sources.md` ghi rõ nguồn mạnh/yếu và mục CHƯA kiểm.
- Bài học: (1) phải tra giá/tỷ giá HIỆN TẠI trước khi viết: bối cảnh năm 2026 đã đổi (vàng đỉnh ~5.600 USD tháng 1 rồi ~3.600 USD tháng 12; SJC ~190 -> ~134 triệu; USD +8%; Bitcoin −65% từ đỉnh) nên phải viết lại tập 41; (2) Nghị định 24/2012 đã bị Nghị định 232/2025 bãi bỏ độc quyền, đừng viết theo kiến thức cũ; (3) kết quả tìm kiếm hay lệch số giữa các nguồn: chỉ dùng khi ≥2 nguồn khớp hoặc ghi "khoảng"; (4) tránh lặp giữa tập (ep33 nói kỹ chênh lệch SJC, ep31 chỉ nhắc).
- Việc còn lại trước khi dựng: kiểm các mục "CHƯA kiểm" trong từng `sources.md`; cập nhật số liệu giá nếu dựng sau vài tuần; rồi `build_beats.py` (sao từ ep30, thêm từ TTS: SJC, ETF, LBMA, ICE, DXY, SDR, Bitcoin...), Kaggle giọng, timeline, dựng theo phong cách chibi 2D.

### 23/12/2026 — ep31 (video 41) dựng theo phong cách chibi 2D
- Mới: nhân vật `ba_lan` (characters.py), cảnh `home` + `goldshop` (backgrounds/scenes_gold.py, sinh bằng `python -X utf8 studio/series/sdt/backgrounds/scenes_gold.py`), thẻ số liệu `cards.py` (stat/bars/drop/list), renderer chung `render_ep.py` đọc `episodes/<ep>/direction.py` (PART = cảnh/zoom/nét mặt theo phần, CARDS = thẻ theo khoảng beat).
- Render theo từng PHẦN ra `build/<ep>/parts/pNN.mp4` (chạy lại được), `RFPS=15` rồi ffmpeg nhân lên 30 fps; ~0,6 khung/s trên 12 lõi ⇒ video 11 phút ≈ 4–5 giờ. Gộp: `render_ep.py <ep> concat` (cần `PYTHONPATH=episodes/<ep>:studio/series/sdt`). Xem thử: `render_ep.py <ep> still <giây>...`.
- Rubric duyệt hình: `docs/REVIEW_RUBRIC.md` (cổng 9/10, tham khảo VIDEOS_2D_3D); nhật ký chấm từng tập ở `episodes/<ep>/REVIEW_LOG.md`. Bà Lan có tay riêng (`lan_arms`), 5 cảnh (home, home_night, goldshop, street, street_dusk), biểu cảm theo nội dung câu (`direction.mood`). Render hết RAM khi chạy song song với render khác: dùng `WORKERS` (mặc định 3), render theo đoạn 300 khung chạy lại được.
- Lỗi gặp: thẻ nền trong suốt làm chữ bảng giá lộ xuyên ⇒ nền thẻ đặc (alpha 252).

### 25/12/2026 — dựng ep32–ep40, render theo hàng chờ
- **Giọng và hình đều chạy được ở máy.** TTS: `python -X utf8 studio/tools/tts_local.py <ep>...` (VieNeu "Hải Đăng" trên CPU, nhanh hơn thời gian thực, bỏ qua wav đã có, tự chạy timeline). Kaggle là tùy chọn.
- **Hàng chờ render:** ghi mỗi tập một dòng vào `build/render_queue.txt`, chạy `bash studio/tools/render_queue.sh`; chỉ render khi timeline là `real`, lần lượt từng tập.
- Dựng tập mới: `chars_epNN.py` + `backgrounds/scenes_epNN.py` + `direction.py` dùng `series/sdt/ep_common.py`. Trong khi có render đang chạy, chỉ thêm file mới, không sửa phá file dùng chung.
- Nhiều nhân vật trong một khung: một hàm nhân vật vẽ cả nhóm, `direction.mood` chọn ai xuất hiện/ai nói (xem ep39, ep40).
- Lỗi cần soát: glyph Arial thiếu (囍, ↗, ①, ⇄, ₿) ra ô vuông; tay hai nhân vật chạm nhau khi dang rộng; hình minh họa không được khẳng định điều nguồn không nói (ep40 từng vẽ Bitcoin "tăng" năm 2025).
- Điểm tự chấm ~8 (dưới cổng 9); người dùng cho vào hàng chờ ở mức này.

### 26/12/2026 — ep31 xong
- `output/ep31/sau_dong_tien_ep31.mp4`: 1080x1920, 30 fps, 11:14. Render 9.797 khung mất khoảng 3,5 giờ (WORKERS=2, một phần thời gian chạy cùng TTS).

### Đăng bài (publish)
Sau khi xong video + shorts: `python -X utf8 studio/tools/publish.py meta <ep>` rồi `plan`/`run` (xem docs/PUBLISHING.md). Mô tả/chương/hashtag sinh tự động từ script + shorts.json; lịch mặc định 1 video dài/4 ngày + 3 shorts/ngày. Chỉ `run --go` khi người dùng bảo. Quy tắc đăng YouTube (giờ công khai = hiện tại+~15', không ngắt lệnh, bật khai báo AI, ảnh bìa từng short): xem mục "Quy tắc đăng YouTube" trong docs/PUBLISHING.md.

### 26/12/2026 — làm lại từ ep31 theo "diễn theo lời"
- ep31: `output/ep31/sau_dong_tien_ep31_dien.mp4` (11:14) + 5 short 118–169 s.
- Bài học: đã quên short khi làm lại; người dùng nhắc. Quy tắc nằm ở `docs/STORY_STYLE_RULES.md`: mỗi tập = 1 video full + short ≤ 3 phút, không cắt vụn.


### 26/12/2026 — ep31–ep40 xong bản "diễn theo lời" (full + short)
- Full 9:18–11:14, mỗi tập 4–5 short, mọi short ≤ 3 phút. Render ở máy (WORKERS=3) khoảng 30–45 phút/tập kể cả gắn intro/outro và cắt short.
- Đăng bài: ep31–37 đã vào hàng đợi và đẩy lên `master`. Ảnh bìa tạo bằng `studio/tools/make_thumbs.py` (chibi, thêm dòng cho tập mới trong `EPS`).
- Bài học dựng cảnh: thông tin đặt trên y≈1000, người dẫn nhỏ ở đáy; duyệt khung tĩnh TOÀN BỘ tập trước khi render; tránh ký tự Arial không có (✓ ฿ ▮).
- Bài học âm thanh: `sfx` chỉ có pop ding thump click scratch coins fall rise shutter. Tên lạ làm render lỗi ở bước cuối (khung hình vẫn giữ, chạy lại là xong); duyệt khung tĩnh không bắt được lỗi này.
- Bài học đăng bài: `Series.md` có ký hiệu cạnh số video; short ghép nhiều phần thì chương YouTube lấy theo `groups`.
- Tự chấm khoảng 8/10, chưa đạt 9: nhiều cảnh vẫn là thẻ chữ + người dẫn; biểu đồ minh họa chưa đối chiếu `sources.md`; chưa xem chuyển động, chưa nghe tiếng.
