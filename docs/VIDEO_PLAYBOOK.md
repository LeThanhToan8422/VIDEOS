# VIDEO PLAYBOOK — Cách làm video SAU ĐỒNG TIỀN (pipeline 2D)

> Tài liệu sống. **Trước khi làm video mới: đọc hết. Sau mỗi video: cập nhật mục 9 (Nhật ký) và sửa mục nào đã cải tiến.**
> Cấu trúc thư mục và các lệnh nhanh: xem `README.md`. **Mọi lệnh chạy từ gốc repo.**

Kênh **SAU ĐỒNG TIỀN** ("Hiểu về tiền. Hiểu về cuộc sống."), series **NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ**. Phong cách: phim tài liệu kể chuyện tiếng Việt, **đồ họa động 2D vẽ bằng SVG** (sơ đồ, thẻ chữ, số đếm, biểu tượng) + hai nhân vật dẫn dắt vẽ bằng code + giọng kể + phụ đề từng cụm từ. Chỉ làm video dọc 9:16 (1080x1920, 30fps).
Mỗi tập gồm: **1 video dài** (10–13 phút, cho YouTube/Facebook) + **nhiều short** cắt từ các phần (cho Shorts/Reels/TikTok).

---

## 0. Quy trình một tập (checklist)

1. **Kịch bản** → `episodes/<ep>/script.md` (người dùng cung cấp; chia thành các PHẦN có tiêu đề). Giữ nguyên lời văn, chỉ bỏ rác trích dẫn web (vd "Ngân hàng Anh+1").
2. **Chia nhịp** → `python episodes/<ep>/build_beats.py` ra `beats.json` (mỗi nhịp = một câu đọc, kèm bản `tts` đã chuẩn hóa số/viết tắt).
3. **Giọng** → `bash studio/tools/kaggle_run.sh <ep>` (mục 1), ra `build/<ep>/wavs/b001.wav…`.
4. **Timeline** → `python studio/tools/timeline_ep.py <ep>` ra `build/<ep>/timeline.json` + `voice.wav` (mục 3).
5. **Thiết kế cảnh** → viết `episodes/<ep>/plan.js` (mục 4). Cần nhân vật mới thì thêm vào `studio/characters/cast.js` (mục 2) — **nhân vật phải hợp câu chuyện**.
6. **Xem khung tĩnh trước**: `node studio/tools/render_ep.mjs <ep> still 5,60,120,…` → `build/<ep>/stills/`. Chỉ render toàn bộ khi ảnh tĩnh đã đẹp và đã được duyệt.
7. **Render toàn bộ**: `node studio/tools/render_ep.mjs <ep> frames 3` (mục 5). Chạy nền; bị ngắt thì chạy lại đúng lệnh đó, khung đã có sẽ được bỏ qua.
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

## 2. Nhân vật — `studio/characters/`

Nhân vật **vẽ bằng code SVG** (người dùng đã chọn hướng này, không dùng ảnh AI). Hệ thống dạng dữ liệu, dùng lại cho mọi tập.

### 2.1 Quy tắc: nhân vật phải hợp câu chuyện
Không dùng lại dàn nhân vật của chủ đề khác, không tạo nhân vật tùy ý. Trước mỗi tập tự hỏi "ai thật sự xuất hiện trong câu chuyện này?" rồi thêm mục `cast` phù hợp (nghề, trang phục, màu, đạo cụ) kèm nhãn vai trên màn hình.
- ep02 (ngân hàng): `borrower` (áo cam, dây đeo, người vay mua nhà → nhãn "NGƯỜI VAY") và `banker` (vest xanh navy, cà vạt vàng, kính → nhãn "NGÂN HÀNG"). Lần đầu từng dùng nhầm nhân vật máy bay, đã thay trước khi render.
- `cast.js` còn các nhân vật cũ (`engineer`, `passenger`, `boss`, `captain`) của video thử máy bay; không dùng cho series tiền tệ.

### 2.2 Phong cách
Thân hình quả trứng, đầu tròn trắng to chồng lên thân (không cổ), chân tay que đen, tay trắng tròn, **nét mực vẽ tay hơi rung** (`feTurbulence` + `feDisplacementMap`, đổi seed mỗi 1/8 giây), đổ bóng cel bên phải, nhiều chi tiết trang phục. Thiết kế gốc, không sao chép nhân vật cụ thể của kênh khác.

### 2.3 File
- `cast.js` — mỗi nhân vật là một khai báo: `name, hat {type,color}, hair, glasses, mustache, outfit {type,coat,accent}, body {width,belly}, leg`. **Thêm nhân vật = thêm một mục**, không cần viết code vẽ.
- `rig.js` — `drawCharacter(def, state)`. Mũ: `hardhat, flatcap, bowler, captain, tophat, none`. Trang phục: `workcoat, suspenders, vest, uniform`. Muốn kiểu mới thì thêm vào `HATS` / hàm `outfit()`.
- `expressions.js` — 14 biểu cảm: `neutral, happy, laugh, sad, angry, shock, suspicious, smug, tired, worried, confused, determined, scared, proud`.
- Tư thế (`POSES`): `idle, point, shrug, up, shock, clip, thumb, window, hips, crossed, wave, facepalm, think, cheer, handshake, sit, run, slump`. Vật cầm tay (`prop`): `clipboard, cane, newspaper`.
- `drawCharacter(CAST.x, { t, expr, pose, facing (-1..1, xoay 3/4), talk (0..1), prop, walk, flip, view:'head'|'full' })`.

### 2.4 Cách engine dùng nhân vật (`studio/engine/engine.js`)
Hai **người dẫn** cố định ở dải dưới màn hình: trái = `borrower`, phải = `banker`, quay nhẹ vào nhau (`facing ±0.45`), có nhãn vai phía trên. Biểu cảm/tư thế đổi theo `mood` của từng đoạn (bảng `MOODS`/`POSE` trong engine):
`neutral, think, shock, happy, worried, serious, tired` (mỗi mood cho một cặp biểu cảm trái/phải). Đoạn nào đặt `hosts: false` thì ẩn cả hai.

### 2.5 Hạn chế đã biết
Chu kỳ đi/chạy còn cứng; chưa squash/stretch mạnh; nhân vật ngồi bị cắt chân; chưa nhép miệng; chưa có nhân vật nữ, trẻ em, người già.

---

## 3. Dòng thời gian và phụ đề — `studio/tools/timeline_ep.py`

Đầu vào: `beats.json` + `build/<ep>/wavs/`. Đầu ra: `build/<ep>/timeline.json` và `voice.wav`.
- Cắt khoảng lặng đầu/cuối từng wav (ngưỡng biên độ 300), rồi xếp nối tiếp: mở đầu `LEAD = 0.5s`; khoảng nghỉ **0.2s** giữa các nhịp, **0.6s** khi hết đoạn văn (`para_end`); thêm 1.2s cuối. Tổng thời lượng theo giọng, không cố định (ep02: 791s = 13,2 phút, 195 nhịp).
- `timeline.json`: `beats[{id,part,start,end,speech_end}]`, `parts[{part,title,start}]` (tiêu đề rút gọn ≤ 30 ký tự cho nhãn PHẦN), `chunks[{s,e,text}]` (phụ đề).
- **Phụ đề**: nhóm 2–3 từ một cụm, chia thời gian trong cửa sổ đọc theo **số ký tự** (không có mốc từng từ thật) nên có thể lệch nhẹ; hiệu ứng "nảy" khi xuất hiện. Hiển thị ở y=1245 (chữ trắng viền đen dày, Segoe UI Black 96px).
- Nếu chưa có wav thật, script ước lượng 0.34s/từ để dựng thử.
- Cải tiến cần làm: dùng Whisper trên Kaggle để có mốc từng từ chính xác.

---

## 4. Đồ họa — `studio/engine/` và `episodes/<ep>/plan.js`

### 4.1 Cách engine hoạt động
`ep.html?ep=<ep>` nạp `engine.js`, đọc `timeline.json` và `plan.js`, rồi cung cấp **`window.renderAt(t)`** — hàm tất định: với thời điểm `t` giây nó vẽ lại toàn bộ khung hình (không phụ thuộc đồng hồ thật). Nhờ đó có thể render song song và chạy tiếp được. Các lớp: nền (`#bg`) → cảnh (`#scene`) → nhân vật (`#chars`) → HUD (`#hud`) → phụ đề (`#cap`).
- **Nền**: gradient xanh navy + ký hiệu tiền (₫ $ % + =) trôi chậm + vòm tối ở dải dưới.
- **HUD**: logo kênh + "TẬP NN" + tên series, thanh tiến độ vàng, nhãn "PHẦN k · tiêu đề", và thẻ `tag` màu san hô (vd "GIỚI HẠN 2") ở góc phải.
- Mỗi đoạn vào cảnh bằng trượt lên + mờ hiện 0.4s, mờ nhẹ 0.2s cuối. Cả video mờ đầu 0.3s / cuối 0.7s.

### 4.2 `plan.js` — kế hoạch cảnh
Xuất `BRAND = { name, epNo, series }` và `PLAN = [ S(from, to, 'tênCảnh', params, opts), … ]`:
- `from`/`to` = id nhịp đầu/cuối của đoạn (một đoạn có thể phủ nhiều nhịp). Các đoạn phải phủ liên tục toàn bộ nhịp.
- `params` mô tả nội dung cảnh. Mọi khóa `at` / `…At` là **id nhịp tuyệt đối**; hàm `S()` tự đổi sang chỉ số tương đối → phần tử hiện đúng lúc người dẫn đọc nhịp đó.
- `opts`: `mood` (biểu cảm người dẫn), `tag` (thẻ góc phải), `hosts: false` (ẩn người dẫn).
- Mỗi cảnh nhận `ctx = { t, lt, d, u, n, step, at(i) }` (thời gian tuyệt đối, trong đoạn, độ dài đoạn, tiến độ 0→1, số nhịp, nhịp hiện tại, thời gian kể từ khi nhịp i bắt đầu).

### 4.3 Thư viện cảnh (`studio/engine/scenes.js`)
| Cảnh | Dùng để | Tham số chính |
|---|---|---|
| `hall` | Sảnh/quầy ngân hàng: màn hình, số dư, công dụng | `items[{at,type:'screen'\|'balance'\|'uses',…}]`, `sign`, `stamp` |
| `qbig` | Câu hỏi lớn, nhấn mạnh | `icon, col, qmarks, glow, lines[{at,text,size,fill}]` |
| `card` | Thẻ tiêu đề + gạch đầu dòng | `kicker, title, max, size, accent, bullets[{at,text,icon,col}]` |
| `compare` | Hai cột so sánh, dấu giữa | `left/right{at,icon,title,sub,accent}`, `mid, midAt, foot, footAt` |
| `tacct` | Bảng chữ T (kế toán) | `title, rows[{at,side,text,amt,col,sign}], total, eq` |
| `flow` | Sơ đồ nút + mũi tên + đồng xu chạy | `nodes[{id,x,y,icon,label,at,col}], edges[{from,to,coins,dash,…}], badge` |
| `acct` | Thẻ tài khoản đổi số dư | `cards[{at,x,y,icon,title,b0,b1,changeAt}], links` |
| `bars` | Cột số liệu | `bars[{label,v0,v1,changeAt,col}], max` |
| `gauge` | Đồng hồ kim | `v0, v1, moveAt, dur, label, sub` |
| `shield` | Lá chắn/giới hạn | `hitAt, capAt` |
| `balloon` | Bóng bay phồng rồi vỡ | `text, popAt, foot` |
| `crowd` | Đám đông | `text` |
| `list5` | Danh sách 5 mục, nhấn mạnh mục đang nói | `items[{at,icon,text,col}], active` |
| `title` | Tên kênh/tập | `name, ep, series, epAt, tag` |
| `cta` | Kêu gọi theo dõi + tập sau | `likeAt, subAt, bellAt, next, nextAt` |

Thư viện vẽ (`lib.js`): bảng màu `C` (navy/vàng/mint/san hô/xanh/tím…), `T` (chữ), `P` (đoạn chữ tự xuống dòng), `R` (hình chữ nhật), `G` (nhóm biến đổi), `arrow`, `ic(name,…)` với 20 biểu tượng (`bank, house, coin, bag, shield, lock, card, phone, doc, factory, balloon, person, check, cross, q, gov, globe, scale, seed`), và hàm easing (`eo3, eio, eob`), `prog`, `fmt/fmtD` (số kiểu Việt). **Muốn cảnh/biểu tượng mới: thêm vào `scenes.js` / `ICON`** để mọi tập dùng chung.

### 4.4 Nguyên tắc thiết kế cảnh (rút từ ep02)
- Một ý một cảnh; chữ ngắn, `max` ký tự mỗi dòng để tự xuống dòng; mỗi phần tử hiện đúng nhịp nó được nhắc đến (`at`).
- Phụ đề ở y≈1245 nên **phần cảnh phải nằm phía trên** (cảnh được dời xuống 230px dưới HUD); người dẫn ở dải dưới.
- Lỗi trong một cảnh không làm hỏng cả video: engine in dòng đỏ tên cảnh + lỗi vào khung (và console) — luôn xem ảnh tĩnh trước.
- Còn thiếu so với video mẫu: chuyển cảnh điện ảnh, camera di chuyển, chiều sâu; nếu cần nâng cấp thì thêm lớp chuyển động/parallax vào engine.

---

## 5. Render và ghép — `studio/tools/render_ep.mjs`

- `node studio/tools/render_ep.mjs <ep> still 5,60,120` → `build/<ep>/stills/t<giây>.png`.
- `node studio/tools/render_ep.mjs <ep> frames <số worker> [từGiây] [đếnGiây]` → `build/<ep>/frames/f%06d.jpg` (JPEG chất lượng 92). Mở N cửa sổ Chrome headless, mỗi cửa sổ gọi `renderAt(t)` rồi chụp màn hình. Khung đã tồn tại thì bỏ qua → **chạy tiếp được sau khi bị ngắt**.
- Tốc độ tham khảo: ~5,8 khung/giây với 3 worker (ep02: 23.742 khung ≈ 70 phút).
- **Không chạy hai bản render cùng lúc**: cổng HTTP 8140 (đổi bằng biến `PORT`) sẽ báo `EADDRINUSE`. Kiểm tra `tasklist | grep node` trước. Sau khi bị ngắt đột ngột, kiểm tra khung cuối không bị cụt (file < 2 KB).
- Ghép: `ffmpeg -framerate 30 -i build/<ep>/frames/f%06d.jpg -i build/<ep>/voice.wav -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart output/<ep>/sau_dong_tien_<ep>.mp4`. ffmpeg lấy từ `imageio_ffmpeg.get_ffmpeg_exe()`.
- Kiểm tra cuối: `ffmpeg -i … -af volumedetect -f null -` (ep02: trung bình −20 dB, đỉnh 0 dB), độ dài khớp `timeline.json`, xem vài khung, nghe đối chiếu phụ đề.
- Đổi giọng/timeline ⇒ thời lượng đổi ⇒ **phải render lại toàn bộ** (xóa `build/<ep>/frames/`).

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

### Video thử — "Vì sao cửa sổ máy bay hình tròn" (vụ Comet 1954), 45 s (pipeline 3D cũ)
Làm bằng cảnh 3D Three.js + nhân vật SVG + giọng VieNeu; **mã nguồn 3D đã xóa** (xem git history, commit `aebb40d`). Chỉ giữ lại hệ nhân vật. Bài học mang sang: nhân vật dạng dữ liệu, VieNeu "Hải Đăng" trên Kaggle, chia giai đoạn để duyệt. Render 3D quá chậm cho video dài (~35 khung/phút) nên chủ đề tài chính chuyển sang đồ họa 2D.

### Tập 02 — "Ngân hàng có thể cho vay nhiều tiền hơn số tiền đang có không?" (13 phút 11 giây)
- Kịch bản do người dùng cung cấp (8 phần, 195 nhịp, ~3.300 từ); giọng VieNeu "Hải Đăng" trên Kaggle (key 1); 2D SVG với 15 loại cảnh, hai người dẫn `borrower`/`banker`.
- Render 23.742 khung (~70 phút, 3 worker), bị ngắt giữa chừng và chạy tiếp được nhờ cơ chế bỏ qua khung đã có. Ghép: `output/ep02/sau_dong_tien_ep02.mp4` (171 MB).
- 8 shorts có thẻ mở/cuối nối tiếp nhau → `output/ep02/shorts/`.
- Đã thêm intro 5 s + outro 16 s của kênh vào video dài (813 s tổng; xem mục 5.1) và đổi thẻ short sang phong cách thương hiệu.
- Đã sắp xếp lại source (engine / characters / tools tách khỏi dữ liệu từng tập; build/ và output/ theo tập).
- **Bài học**: (1) đừng chạy hai render cùng lúc (trùng cổng); (2) kiểm tra khung cuối sau khi bị ngắt; (3) `drawtext` nhiều dòng không đáng tin → vẽ từng dòng; (4) nhân vật phải hợp chủ đề (đã sửa trước khi render); (5) shorts cần liên kết đầu/cuối.
- **Việc làm tốt hơn ở tập 03**: giọng riêng cho nhân vật + nhép miệng; mốc từng từ bằng Whisper để phụ đề khớp tuyệt đối; nhạc nền/âm thanh hiệu ứng; chuyển động camera/parallax và chuyển cảnh; giọng đọc cho thẻ nối của shorts; kiểm tra tự động khung cuối và độ dài trước khi ghép.

### Tập 03 — "Điều gì xảy ra nếu hàng triệu người đồng loạt rút tiền khỏi ngân hàng?" (Bank Run, 15 phút 18 giây + intro/outro = 15:39)
- Kịch bản người dùng gửi (10 phần, 219 nhịp). `episodes/ep03/build_beats.py` tự tách nhịp + đổi số/thuật ngữ sang chữ đọc (SVB, Bank Run, số hiệu luật...) và sinh `voice/run.py`. Giọng Hải Đăng trên Kaggle.
- Cặp người dẫn riêng qua `BRAND.hosts` trong plan.js (`depositor` NGƯỜI GỬI TIỀN + `banker`). Cảnh mới: `phone` (tin nhắn + bộ đếm), `runbar` (thanh tiền gửi bị rút x%), `timeline` (mốc thời gian, mỗi mục ≤ ~72 ký tự); thẻ tài khoản có `unit:'usd'|'ty'`.
- Render 27.531 khung; ghép `output/ep03/sau_dong_tien_ep03.mp4`; 9 shorts (mỗi phần một short, short cuối gồm cả CTA) → `output/ep03/shorts/`. `make_shorts.py ep03` cắt từ video **raw** (khớp timeline, không chứa intro kênh).
- **Bài học**: (1) Kaggle key 1 xếp hàng QUEUED qua 3 vòng × 80 lần; key 2 lên RUNNING ở lần thử ~45 → khi key mặc định nghẽn, hỏi người dùng cho dùng key kia (không tự đổi). (2) Chạy `kaggle_run.sh` bằng `run_in_background` thuần, đừng `nohup … &` (thoát ngay sau lần thử đầu). (3) Render chậm (2,7 fps) khi RAM trống < 1 GB vì Chrome/VS Code/Zalo; đóng bớt → 5,3 fps. Kiểm tra RAM trước khi render. (4) Shorts cắt từ video đã gắn intro sẽ lệch 5 s so với timeline → cắt từ raw. (5) Bật `bash -x` làm lộ khóa Kaggle — không dùng.

### Loạt làm hàng loạt qua đêm (Series 02 hoàn tất + Series 03 "KINH TẾ VIỆT NAM", ep04 → ep15)
Thứ tự làm (thư mục `epNN` = thứ tự sản xuất, KHÔNG trùng số video trong `Series.md`): ep04 = video 16 (tiền mặt), ep05 = video 15 (lãi suất), ep06 = video 17 (lãi suất thực/lạm phát), ep07 = video 14 (NHTW quyền lực), ep08 = video 18 (thẻ tín dụng), ep09 = video 19 (SWIFT), ep10 = video 20 (nếu không có ngân hàng, hết Series 02); Series 03: ep11 = video 21 (giá nhà), ep12 = 22 (VN kiếm tiền từ đâu), ep13 = 23 (FDI), ep14 = 24 (quản lý đồng tiền), ep15 = 25 (nợ công).
- **Quy trình song song bằng agent**: (1) agent viết kịch bản + `sources.md` (≥2 nguồn/số liệu, ghi năm; bỏ/ghi "theo một số ước tính" khi nguồn lệch) + `build_beats.py` → `beats.json`; (2) lead đẩy giọng lên Kaggle **key 3** (`KEY_IDX=2`), mỗi lần MỘT job, chuỗi tự động `build/voice_chain.sh`; (3) agent viết `plan.js`; (4) sau khi có `timeline.json`, agent QA: render still mỗi nhịp (`end-0.4 s`), ghép contact sheet 6x3 bằng PIL, đối chiếu lời thoại, sửa `plan.js` rồi render lại still đổi; (5) render đầy đủ — **chạy tới 4 render song song** (CPU ~12 luồng chỉ dùng ~16% khi 1 render; RAM mới là giới hạn, ~0,6 GB trống khi 4 render, đừng mở thêm; mỗi render một `PORT` riêng 8160+); (6) `build/finish.sh epNN` chờ "frames done" rồi ghép + `brand.py attach`; (7) `make_shorts.py` đọc `episodes/<ep>/shorts.json` (series, tag, next, 9 tiêu đề theo phần).
- **Lỗi bố cục gặp nhiều nhất (đưa vào kiểm tra trước khi render)**: kicker > ~24 ký tự bị cắt; badge của `flow` > ~24 ký tự bị cắt; nhãn cạnh `flow` > ~12 ký tự đè nút; mục `list5`/bullet `card` > ~28 ký tự xuống dòng đè viền (giữ ≤ 24); nhãn `mid` của `compare` > 6 ký tự (dùng 'vs' hoặc đưa vào foot); `acct` luôn in dấu '+' (đừng dùng cho giá/nợ); `bars` làm tròn triệu (không dùng cho số lẻ/phần trăm); `qbig` cần `max` ~15–26 để ngắt dòng đều, tránh từ cuối đứng một mình; đoạn đầu cảnh nên có nội dung ngay nhịp đầu (tránh khung trống).
- Kiểm tra sau ghép: độ dài = thoại + 21 s (intro/outro), `volumedetect` mean ≈ −20 dB, max ≈ 0 dB, xem vài khung từ mp4 cuối.
- Số liệu Series 03 chỉ dùng khi có ≥2 nguồn và kèm năm; ep15 còn một điểm nguồn yếu (Nghị quyết 26/2026/QH16 chỉ đọc đủ ở một trang) → kiểm tra lại Công báo trước khi đăng.

*(Tập tiếp theo: thêm mục mới ở đây — ghi những gì làm được, bài học, và đánh dấu việc đã xong ở danh sách trên.)*

### Bài học đêm hàng loạt (bổ sung): đĩa đầy làm hỏng frame
- Khi ổ D: đầy (ENOSPC), render chết và để lại frame 0 byte / cụt. Render resume chỉ kiểm `existsSync` nên bỏ qua frame hỏng → ffmpeg dừng ở frame lỗi đầu tiên, video ngắn hơn timeline (ep09 656s thay vì 707s). Đã sửa `render_ep.mjs` (bỏ qua chỉ khi file > 3000 byte), nhưng vẫn phải xóa frame không kết thúc bằng FFD9 trước khi resume.
- LUÔN kiểm tra sau mux: `độ dài raw ≈ timeline.total` (chênh > 1s là lỗi), rồi mới cắt shorts.
- Mỗi thư mục frames ≈ 3–4 GB: dùng `build/post.sh epNN` (cắt shorts rồi xóa frames) để đĩa không đầy; không chạy quá 4–5 render song song (RAM ~15 GB).
- Tải output Kaggle cũng có thể hỏng vì đầy đĩa (ep20 thiếu wav → timeline ước lượng `real=false`): kiểm `real=True` trước khi render. Chủ kernel là tài khoản của key đã push (xem log kaggle_run), không phải owner trong kernel-metadata.

### Series 04 KINH TẾ THẾ GIỚI (ep21–ep30 = video 31–40) — làm trọn trong một phiên
- Quy trình: 10 agent song song (nghiên cứu + script + sources + build_beats + shorts.json + plan.js) → `build/voice_chain3.sh` đẩy Kaggle key 3 từng tập → agent QA still theo từng beat khi có timeline → agent tạo `build/epNN_qa.done` → `build/launcher.sh` (tối đa 5 render, cách nhau 90 s) chạy `go2.sh` (render, dọn frame hỏng FFD9, mux, kiểm độ dài raw ≈ timeline, shorts, xóa frames).
- Đếm slot render phải đếm tiến trình `node` có `render_ep` ... ` frames ` (đếm `node.exe` chung bị nhiễu bởi node khác nên kẹt ở 2 render).
- LUÔN kiểm `episodes/epNN/shorts.json` tồn tại trước khi cắt shorts: thiếu file thì make_shorts rơi về nhánh ep02 cắt sai (ep29 lần này: phải xóa shorts và cắt lại).
- QA chỉ một ảnh mỗi cảnh (ep29) là chưa đủ: vẫn nên xem từng beat. Lỗi lặp lại ở mọi tập: qbig orphan (nâng `max` 28–40), compare sub/title chạm mép (title ≤11), nhãn cạnh flow dọc đè nhãn nút (bỏ), ô 'Tập tiếp theo' ≤~30 ký tự.
- Tập dài 10–12 phút (ep24 12:02). Kết quả: 10 video, mean −19.9 dB, 9 shorts mỗi tập.

### Đăng bài (publish)
Sau khi xong video + shorts: `python -X utf8 studio/tools/publish.py meta <ep>` rồi `plan`/`run` (xem docs/PUBLISHING.md). Mô tả/chương/hashtag sinh tự động từ script + shorts.json; lịch mặc định 1 video dài/4 ngày + 3 shorts/ngày. Chỉ `run --go` khi người dùng bảo. Quy tắc đăng YouTube (giờ công khai = hiện tại+~15', không ngắt lệnh, bật khai báo AI, ảnh bìa từng short): xem mục "Quy tắc đăng YouTube" trong docs/PUBLISHING.md.
