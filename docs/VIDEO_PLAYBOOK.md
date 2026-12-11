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

### 5.2 Ảnh bìa dọc kênh Một Phút Sử Việt (nhánh `histories`) — `studio/engine/thumb_h.html`
Ảnh bìa 1080×1920 cho từng trận. Mục tiêu: nhìn một giây đã biết **năm nào, ai đánh ai, ai thắng**, nổi bật giữa feed.
- **Chạy**: từ repo **master** (script ghi vào `output/<ep>/` của master, đọc trang HTML trong worktree `../VIDEOS_hist`), bắt buộc **Node 22** (Node mặc định v16 lỗi `ReadableStream`): `PORT=8190 <node22> studio/tools/make_thumbs_h.mjs <mã tập>...` rồi chép `thumbnail_v.jpg` sang `output/<ep>/` của worktree. Mỗi tập thêm **một dòng** vào bảng `T` trong `thumb_h.html`: `year`, `lines` (3 dòng), `pal` (4 màu), `ground` (`spear`|`ship`), tùy chọn `hx`/`ex` (biểu cảm người hùng/kẻ địch).
- **Số trận lấy từ `BRAND.epNo` trong `plan.js`**, không gõ tay (đã từng ghi sai bc1408 là 08, thực tế là 10).
- **Bố cục (trên xuống dưới)**: pill tên kênh nhỏ → **năm khổng lồ** (~360px, vàng, viền đen dày; điểm nhìn số 1) → tên trận (trắng) → dòng giữa (màu nhấn của tập) → **câu móc** trắng trong hộp đỏ nghiêng → hai **gương mặt cận cảnh** (`view:'head'`) có tia chớp "VS" giữa → hai nhãn tên ở đáy. Nhãn "TRẬN xx" nghiêng ở góc trên trái, không đè lên mặt.
- **Nhân vật**: người hùng LỚN (~640px, bên trái, biểu cảm `angry`/`determined`), kẻ địch NHỎ hơn, hơi tối hơn, lật ngang, biểu cảm `scared`/`shock` để kể luôn kết quả. Viền trắng kiểu nhãn dán (nhiều `drop-shadow` trắng) + bóng đổ. Phải bọc SVG đầu trong khung `clip-path` (cắt đáy 9%) để không lòi thân/cổ.
- **Chữ**: tối đa 3 dòng, mỗi dòng tự co cho vừa 990px; stroke đen 24px (`paint-order:stroke`); câu móc ≤ 4 từ, dạng hành động ("TAN QUÂN MINH!"). Năm ngắn (như "40") vẫn để khổng lồ; không ghi tên kênh ngoài pill.
- **Màu và nền**: mỗi tập một bảng màu riêng theo bối cảnh (sông/biển = lam/xanh ngọc, rừng núi = xanh lá, kết thúc bi tráng = đỏ/cam); nền gradient tâm sáng + tia sáng + vầng sáng sau người hùng + lửa/tàn lửa + bóng quân (giáo hoặc thuyền) + vignette tối góc. Tương phản cao: chữ vàng/trắng trên nền tối.
- **Kiểm trước khi giao**: xem ảnh thật (và ghép 3 ảnh cạnh nhau để so); chữ khớp nội dung (đừng ghi "đuổi Tô Định" khi đối thủ vẽ là Mã Viện); tên/năm đúng theo `sources.md`; không có mặt/chữ bị cắt mép; đọc được khi thu nhỏ bằng ngón tay cái.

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


### Nhánh `histories` — Trận 01 "Bạch Đằng 1288" (2 phút 35 giây, 1 video reel, không có shorts/intro/outro)
- Hướng mới: **các trận đánh lịch sử Việt Nam**, mỗi trận một reel hoàn chỉnh < 3 phút. Người dùng đưa kịch bản + chỉ dẫn đạo diễn 8 cảnh; **mốc lịch sử không được sai** → kiểm chứng bằng nguồn web trước khi đọc. Đã sửa: Thăng Long chỉ bị chiếm (không "thất thủ"); thêm Thoát Hoan rút đường bộ / Ô Mã Nhi đường sông; "giả vờ thua chạy"; Vân Đồn "đầu năm 1288"; "lần thứ ba của **quân Nguyên Mông**" (1258 là Mông Cổ, trước khi có nhà Nguyên); không nêu tên người bắt Ô Mã Nhi (sử liệu khác nhau). Ngày 9/4/1288 = mồng 8 tháng 3 âm lịch.
- Hai người dẫn = hai phe: `hungdao` (mũ trụ lông đỏ, giáp) và `omanhi` (mũ lông Mông Cổ); `mood` mới (`plot, scheme, grim, hungry, doom, crash, lose`) cho biểu cảm Ô Mã Nhi đổi theo diễn biến. Hat mới `vhelm`, `mongol`; outfit `armor`.
- Engine: `BRAND.theme:'history'` (nền, HUD cờ đỏ), `opts.cam {z,x,y,shake}` (zoom/rung camera; nhãn bọc trong `<!--UI-->…<!--/UI-->` để không bị zoom), `ctx.st(i)`. Thư viện cảnh chiến trận: `studio/engine/scenes_war.js` + `war.js` (armada, warmap, banner, triple, titlecard, march, village, naval, ambush, stakes, **river** — mặt cắt sông dùng chung cho thủy triều/cọc/thuyền/tấn công, điều khiển bằng khóa `lv` (mực nước) và `ph` (giai đoạn) theo nhịp —, date, result, invasions, victory, lessons, endcard). Tham số `…Dl` / `dl` = trễ giây trong nhịp để hình khớp lời.
- Âm thanh: `studio/tools/sfx_ep.py <ep>` tổng hợp bằng numpy (trống, tù và, sóng, lửa, gõ cọc, nhạc nền) theo `episodes/<ep>/sfx.json` (mốc theo id nhịp) → `build/<ep>/sfx.wav`; ghép `amix` (giọng 1.0, sfx 0.55) + `alimiter`.
- **Bài học**: (1) Node mặc định (16) không chạy được `render_ep.mjs`; dùng Node 22 (`C:/Users/as/AppData/Local/nvm/v22.22.2/node.exe`). (2) Đổi 1 câu thoại ⇒ chỉ chạy lại job Kaggle cho câu đó (chỉnh `LINES` + `enumerate(LINES, <id>)`), nhưng thời lượng đổi ⇒ phải xóa và render lại các khung từ nhịp đó trở đi. (3) Key 1 và 2 nghẽn QUEUED >100 lần; key 3 (lthkimchung) lên RUNNING ngay — khi nghẽn, hỏi người dùng đổi key. (4) Nhãn chữ đặt y≈90 hoặc ≈930, tránh đè ghim bản đồ. (5) Chưa có nhép miệng/mốc từng từ; âm thanh chỉ là tổng hợp đơn giản, nên thay bằng nhạc thật nếu có.

### Nhánh `histories` — Trận 02 "Bạch Đằng 938" (2 phút 29 giây, id `bd938`)
- Kịch bản người dùng gửi (storyboard 8 cảnh), tôi chia 45 nhịp / 5 phần. **Mốc đã kiểm**: 937 Dương Đình Nghệ bị Kiều Công Tiễn giết; 938 Ngô Quyền ra Đại La diệt Tiễn, rồi đánh thủy quân Nam Hán (Hoằng Tháo) trên sông Bạch Đằng; 939 xưng vương, đóng đô Cổ Loa. Không dùng tên "Đại Việt" (sai thời) → "quân ta".
- Cặp người dẫn: `ngoquyen` (mũ vhelm, giáp tím) và `hoangthao` (mũ `hanhelm`, giáp đỏ, bụng to). Cảnh mới trong `scenes_war.js`: `hero`, `events` (thẻ năm), `coloa`, `endcard2`; `river` có `fleet:'han'` (thuyền buồm đỏ, cờ 漢), `warmap` có `points` tùy chỉnh.
- Render 4.469 khung (~20 phút, 4 worker, ~3,9 fps); ghép `output/bd938/ngo_quyen_bach_dang_938.mp4`. SFX: `episodes/bd938/sfx.json` sửa từ tập 1 theo id nhịp.
- **Bài học**: (1) Key 1 xếp hàng QUEUED 10+ lần, người dùng cho đổi key 3 (`KEY_IDX=2`) → RUNNING ngay lần đầu (kernel cũ trên key 1 phải xóa). (2) Ảnh tĩnh duyệt trước khi có giọng chỉ là ước lượng giờ; sau `timeline_ep.py` nên render lại vài ảnh với giờ thật.

### Nhánh `histories` — Intro/outro kênh "MỘT PHÚT SỬ VIỆT"
- Tên kênh đã chốt: **Một Phút Sử Việt** (thanh tiêu đề `BRAND.name`, câu kết). Ảnh nhận diện do người dùng cung cấp ở `studio/assets/brand/` (`logo.jpg` huy hiệu trống đồng + kiếm, `banner.jpg` ảnh nền, `logo_red.jpg`).
- Intro (5,2 s) và outro (9,0 s) là hai "tập" nhỏ `episodes/hintro`, `episodes/houtro` (1 nhịp, `BRAND.bare:true` = engine bỏ HUD/phụ đề/người dẫn, cảnh phủ kín 1080x1920). Cảnh `histintro`, `histoutro` trong `scenes_war.js` dùng ảnh thật: logo trộn `mix-blend-mode:screen` + mặt nạ tròn `#lm` (nếu không sẽ lộ viền vuông), nền banner trượt chậm (cắt ở y<1130 để không lộ chữ tiêu đề), tia sáng, tàn lửa, tia chớp + sóng xung kích, vệt sáng quét, nút ĐĂNG KÝ → ĐÃ ĐĂNG KÝ + chuông (`clickAt` đặt theo chunk "đăng ký" trong timeline).
- `BRAND.assets` = danh sách ảnh engine tải/giải mã trước khi `window.ready` (không có thì khung đầu tiên trắng). `render_ep.mjs` đã thêm mime jpg/png.
- Giọng: một job Kaggle `episodes/hbrand/voice` (2 câu); chép `b001.wav` → `build/hintro/wavs/b001.wav`, `b002.wav` → `build/houtro/wavs/b001.wav`, rồi `timeline_ep.py` + `sfx_ep.py` cho từng tập nhỏ.
- Ghép: `python -X utf8 studio/tools/attach_hist.py <ep> <body.mp4> <ra.mp4>` (intro + thân + outro). Thân = mux khung + voice + sfx như thường. Mỗi video lịch sử mới: render thân, ghép bằng lệnh này.
- **Không lặp lại intro/outro trong thân video**: bỏ câu "Đây là Một Phút Sử Việt" và dòng phụ ghi tên kênh ở thẻ kết (tập 2 chỉ còn thẻ "BẠCH ĐẰNG 938 · MỞ RA KỶ NGUYÊN ĐỘC LẬP"). Thân video kết bằng câu chốt của trận; tên kênh chỉ do intro/outro nói.
- **Bài học**: key 1 xếp hàng QUEUED cả 80 lần ở cả hai job → hỏi người dùng, key 3 chạy ngay. Đổi `BRAND.name` buộc render lại toàn bộ khung (~25 phút/tập).

### Nhánh `histories` — Trận 03 "Như Nguyệt 1077" (id `nn1077`)
- Trận trên sông (phòng tuyến), không phải thủy chiến: cảnh mới `nnline` (mặt cắt sông: bờ bắc = trại Tống cờ 宋, bờ nam = lũy đất + dậu tre + cờ LÝ, chông ngầm dưới sông; `ph` = bè dựng → vượt sông → đâm vào chông, đá bắn, đêm phản công bằng thuyền, trại cháy; `night` = đêm), `poem` (cuộn giấy hiện từng câu "Nam quốc sơn hà"). Nhân vật `lythuongkiet` (râu bạc, giáp xanh lục), `quachquy` (mũ `hanhelm`, giáp xanh dương). `march`/`date`/`titlecard` thêm tham số `side:'h'`, `fleet:'none'`, `ships:false` cho cảnh không có tàu.
- **Mốc đã kiểm (nhiều nguồn, Wikipedia vi/en + báo)**: 30/12/1075 hạ Khâm Châu, 2/1/1076 hạ Liêm Châu, Ung Châu thất thủ sau ~42 ngày (đầu 3/1076); Quách Quỳ làm chủ soái, Triệu Tiết phó; trận Như Nguyệt 18/1–28/2/1077; lũy đất + cọc tre nhiều tầng, chông ngầm; thủy binh Lý Kế Nguyên chặn thủy quân Tống ở cửa sông Bạch Đằng; Lý Thường Kiệt chủ động giảng hòa, Quách Quỳ rút quân. **Bỏ vì nguồn bất đồng**: quân số hai bên, tổn thất, ngày giảng hòa, tác giả bài thơ ("tương truyền", "thường được xem là" bản tuyên ngôn độc lập đầu tiên). Không bịa chi tiết (ngày Tống vượt Nam Quan, thương vong cụ thể).
- Độ dài: ~550 chữ ⇒ thân 2:33, + intro 5,2 s + outro 9 s ≈ 2:47. Quy tắc: thân ≤ ~560 chữ để tổng < 3:00.
- **Bài học**: (1) Key 1 xếp hàng QUEUED, hỏi người dùng rồi dùng key 3 → RUNNING ngay; vòng lặp `kaggle_run.sh` chạy nền KHÔNG dừng bằng `kill`/TaskStop: dùng PowerShell `Get-CimInstance Win32_Process` tìm `kaggle_run` rồi `Stop-Process`. (2) Dòng dài bị tràn chữ ở hero/endcard → rút ngắn chữ (tên hero ≤ ~16 ký tự, `l2` endcard ≤ ~26 ký tự). (3) Nới rộng bố cục sông (bờ cách nhau ~470 px) mới đọc được là "một dòng sông".

### Nhánh `histories` — Trận 04 "Chi Lăng – Xương Giang 1427" (id `clxg1427`)
- Làm: kịch bản 33 nhịp (~430 chữ, thân 2:03; cả video 2:17), cast `leloi`/`lieuthang`, cảnh mới `valley` (thung lũng đầm lầy: quân Minh đuổi mồi nhử → phục binh hai bên đổ xuống), `poem` nhận `title`/`size` để dùng cho đoạn trích Bình Ngô đại cáo. Giọng key 3. Danh sách nguồn: `episodes/clxg1427/sources.md`.
- **Mốc đã kiểm** (≥2 nguồn: vi/en Wikipedia, Minh thực lục, tapchiqptd, viettimes, hoatieu, Lao Động, baophapluat, nhandan): 1418 khởi nghĩa Lam Sơn; cuối 1426 thắng Tốt Động – Chúc Động, Vương Thông bị vây ở Đông Quan; Liễu Thăng (Quảng Tây – Lạng Sơn), Mộc Thạnh (Vân Nam); Trần Lựu giả thua, Lê Sát/Lưu Nhân Chú mai phục ở Chi Lăng; Liễu Thăng bị chém ngày 20/9 âm lịch 1427 ở Mã Yên (Bình Ngô đại cáo: "ngày hai mươi, trận Mã Yên"); Thôi Tụ, Hoàng Phúc bị bắt ở Xương Giang; hội thề Đông Quan 10/12/1427; Lê Lợi lên ngôi 1428. **Bỏ vì nguồn bất đồng**: quân số, tổn thất, ngày thành Xương Giang thất thủ/đại bại, ngày Mộc Thạnh rút, ngày Minh về nước, ngày lên ngôi chính xác (15 hay 16/4 âm lịch), en-wiki ghi 18/9 cho trận Mã Yên. Không dùng quốc hiệu "Đại Việt" cho năm 1427.
- Bài học: (1) ffmpeg không có trong PATH Bash: dùng `imageio_ffmpeg.get_ffmpeg_exe()`, khung là `f%06d.jpg`. (2) Bộ lọc Monitor cần khớp mọi trạng thái cuối (log của kaggle_run không in "COMPLETE" như đã giả định) — nên đọc log khi hết hạn. (3) Render ~9 khung/s với 4 worker, 3705 khung chưa tới 10 phút. (4) Kịch bản ngắn (430 chữ) cho video 2:17, vẫn đủ nội dung; có thể thêm chi tiết nếu có nguồn.

### Nhánh `histories` — Trận 05 "Chương Dương – Hàm Tử 1285" (id `cdht1285`)
- Làm: kịch bản 30 nhịp (~380 chữ, cả video 2:05), cast `quangkhai`/`toado`, cảnh mới `riverbattle` (hai đội thuyền trên sông Hồng: quân Trần phục kích từ lau sậy, thuyền Nguyên cháy và chìm; dùng cho cả Hàm Tử và Chương Dương). Giọng key 3. Nguồn và mục bỏ: `episodes/cdht1285/sources.md`.
- **Mốc đã kiểm**: cuối 1284 Thoát Hoan (Trấn Nam vương, KHÔNG phải "Thái tử") vào từ bắc, Toa Đô từ Chiêm Thành ra; đầu 1285 quân Nguyên vào Thăng Long trống; Hàm Tử (Trần Nhật Duật, Trần Quốc Toản, Nguyễn Khoái) rồi Chương Dương (Trần Quang Khải, theo kế Hưng Đạo Vương) mùa hè 1285; Toa Đô tử trận; Thăng Long được lấy lại; thơ "Chương Dương cướp giáo giặc…" chỉ nói "tương truyền". **Bỏ vì nguồn bất đồng**: mọi ngày cụ thể của Hàm Tử/Chương Dương/Tây Kết/Toa Đô chết (lệch hàng tháng giữa các nguồn), nơi Toa Đô chết, quân số (500.000), Diên Hồng, Lý Hằng, Trần Bình Trọng (đơn nguồn).
- Bài học: (1) Hai vòng lặp `kaggle_run` chạy song song (một vòng cũ còn sót) gây "Maximum batch GPU session count of 2": trước khi đẩy lại luôn dừng mọi vòng cũ VÀ xóa kernel cũ trên cả key 1. Kernel tập trước bị bỏ lại QUEUED trên key 1 cũng chiếm chỗ. (2) Đừng chạy `python - <<E` rỗng (mở REPL treo). (3) Tên người phải kiểm: Thoát Hoan là Trấn Nam vương. (4) Render bị ngắt (tắt máy) → chạy lại lệnh `frames`, nó tiếp tục từ khung còn thiếu. (5) Nhãn tiêu đề cuộn thơ ≤ ~22 ký tự. (6) **Khung hero phải đúng người mà lời đọc đang nhắc** (nhịp 4 đọc "Hưng Đạo Vương" mà hình là Trần Quang Khải — người dùng phát hiện, đã sửa): khi viết plan, đối chiếu từng cảnh hero/events với câu đọc cùng nhịp. (8) **Duyệt cả video bằng bảng ảnh một khung mỗi nhịp** (ghép từ `frames/`, xem cạnh lời đọc) trước khi giao: bắt được cờ sai phe (Nguyên phải dùng `side` mặc định cờ 元; nhà Minh `side:'h'` + `flagText:'明'`; nhà Tống 宋), cọc Bạch Đằng lọt vào thẻ tiêu đề/cảnh thắng của trận không có cọc (`stakes:false`), chữ tiêu đề tràn (`bigSize`), kicker `date` quá dài. (7) Không ghi đè được file mp4 đang mở trong IDE (Permission denied): ghi ra tên `_v2` rồi đổi tên.

### Nhánh `histories` — Ảnh bìa (2026-12-11, trận 06/07/10)
- Thiết kế lại ảnh bìa theo mục 5.2 (năm khổng lồ + hai mặt cận cảnh + VS + bảng màu riêng). Bản cũ (hai nhân vật toàn thân, đầu tách thân, nền phẳng, chữ nhỏ) kém nổi bật nên bỏ. Bài học: số trận phải lấy từ `plan.js`; chữ ảnh bìa phải khớp đối thủ được vẽ; script ảnh bìa chạy ở master bằng Node 22. Ảnh 06/07/10 đã làm; 08, 09, 11–15 làm sau khi render xong.

*(Tập tiếp theo: thêm mục mới ở đây — ghi những gì làm được, bài học, và đánh dấu việc đã xong ở danh sách trên.)*
