# VIDEO PLAYBOOK — Cách làm video của chúng ta

> Tài liệu sống. **Mỗi lần làm xong một video: cập nhật mục 8 (Nhật ký) và sửa bất kỳ mục nào đã cải tiến.**
> Mục tiêu: video sau luôn tốt hơn video trước. Đọc toàn bộ tài liệu này trước khi bắt đầu video mới.

> **Cấu trúc thư mục hiện tại (pipeline 2D, từ tập 2): xem `README.md`.** Các mục 1.3, 2.4–2.5, 3, 4.2–4.4 và 7 bên dưới mô tả pipeline 3D của video 1 (đã xóa khỏi code, xem git history); đường dẫn `studio/main.js`, `render.mjs`, `kaggle_tts/` trong đó không còn tồn tại. Đường dẫn đúng nay: `studio/engine/`, `studio/characters/`, `studio/tools/`, `episodes/<ep>/`, `build/<ep>/`, `output/<ep>/`.

Video mẫu tham chiếu: short "đường ray 1880" (xem `reference/`, không commit). Phong cách: cảnh 3D điện ảnh + nhân vật 2D kiểu que (thân trứng, đầu to, nét mực vẽ tay) + giọng kể chuyện + phụ đề từng cụm từ. Video dọc 1080x1920, 30fps, 45–65 giây.

---

## 0. Quy trình một video (checklist)

1. **Kịch bản** → `studio/script.json` (khoảng 9 câu, mỗi câu = 1 cảnh). Kể chuyện có móc câu mở đầu, có bước ngoặt, có câu chốt.
2. **Giọng** → đẩy `studio/kaggle_tts/run.py` lên Kaggle (mục 1), tải 9 file `l{i}.wav` về `studio/build/kaggle_out/`.
3. **Timeline** → `python timeline_hd.py` sinh `build/timeline.json` + `build/voice.wav`.
4. **Thiết kế cảnh** → mảng `SHOTS` trong `studio/main.js` (mỗi câu một shot: bối cảnh 3D, camera, hiệu ứng), và mảng `CHARS` (ai xuất hiện, biểu cảm, tư thế).
5. **Kiểm tra ảnh tĩnh trước**: `PORT=8130 node render.mjs still 3,8,13,...` rồi ghép ảnh xem. Chỉ render cả video khi ảnh tĩnh đã đẹp.
6. **Render toàn bộ**: `node render.mjs build/silent_vN.mp4` (chạy nền, khoảng 30 phút cho 45 giây trên RTX 3050).
7. **Ghép tiếng**: ffmpeg trộn `silent_vN.mp4` + `build/voice.wav` → `output/`.
8. **Kiểm tra cuối**: xem vài khung hình, nghe đối chiếu phụ đề với giọng, độ dài.
9. **Cập nhật tài liệu này (mục 8)**, commit.

Quy tắc làm việc với người dùng: **chia giai đoạn, đưa ảnh trước/sau để duyệt từng giai đoạn** (đừng render cả video khi chưa duyệt). Không thay đổi hướng lớn (đổi sang ảnh AI, v.v.) nếu người dùng không yêu cầu.

---

## 1. Giọng (TTS)

### 1.1 Giọng dẫn chương trình / người kể chuyện — **VieNeu-TTS giọng "Hải Đăng"** (đang dùng)
- Mô hình: VieNeu-TTS v3 Turbo (mã nguồn mở, `pip install vieneu`), 48 kHz. "Hải Đăng" là giọng cài sẵn (mặc định), nam, Bắc, đọc tin tức/kể chuyện. Có 25 giọng cài sẵn, xem `Vieneu().list_preset_voices()`.
- Chạy trên **GPU Kaggle** (người dùng chọn): file `studio/kaggle_tts/run.py` cài `vieneu`, đọc từng câu `v.infer(text, voice="Hải Đăng")`, lưu `l{i}.wav` + `durations.json`. Tốc độ rất nhanh (RTF ~0.23 khi đã nóng máy).
- Muốn đổi kịch bản: sửa mảng `LINES` trong `run.py` từ `script.json` (hiện đang nhúng cứng trong file, sinh lại bằng một đoạn Python nhỏ).
- **Quy tắc Kaggle bắt buộc** (chi tiết trong `CLAUDE.md`): kiểm tra trạng thái trong vài giây; nếu `QUEUED` thì `kaggle kernels delete <owner>/<slug> -y` rồi đẩy lại ngay, lặp tới khi `RUNNING`. **Chỉ dùng MỘT key (key 1)**, không đổi key. Mỗi lúc chỉ một vòng lặp chạy. Script có sẵn: `studio/kaggle_run.sh`.
- Tải kết quả: `PYTHONIOENCODING=utf-8 kaggle kernels output minchill/vieneu-haidang-tts -p studio/build/kaggle_out` (đặt `KAGGLE_API_TOKEN` = key từ `.secrets/kaggle_keys.json`).
- Hạn chế: VieNeu **không trả mốc thời gian từng từ**.

### 1.2 Giọng nhân vật chính / nhân vật phụ — **CHƯA làm, cần người dùng chốt**
Kế hoạch: mỗi nhân vật trong `characters/cast.js` có một giọng VieNeu riêng (25 giọng cài sẵn: nam/nữ, Bắc/Trung/Nam) để phân biệt với người dẫn chuyện. Cần người dùng chọn cặp nhân vật ↔ giọng. Khi có thoại nhân vật: sinh wav riêng, rig đã hỗ trợ tham số `talk` (0–1) để nhép miệng; cần nối `talk` với đường biên độ âm thanh (chưa làm).

### 1.3 Giọng dự phòng — edge-tts
`studio/tts.py`, giọng `vi-VN-NamMinhNeural`. Có mốc từng từ (`WordBoundary`) nhưng **hay lỗi ngẫu nhiên `NoAudioReceived`**: phải thử lại nhiều lần (`tts9.py` tách câu dài thành hai câu rồi nối). Dùng khi Kaggle hết lượt.

### 1.4 Dòng thời gian và phụ đề — `studio/timeline_hd.py`
- Cắt khoảng lặng đầu/cuối mỗi câu (năng lượng âm thanh), chia thời gian cho từng từ theo độ dài chữ (có thêm trọng số cho dấu `,` `:` `.`).
- Mỗi câu: đệm đầu 0.3s (câu 1) hoặc 0.12s, đệm cuối 0.4s. Độ dài shot = thời lượng câu + đệm. Tổng video theo giọng, không cố định.
- Phụ đề: nhóm 2 từ một cụm, hiện đúng lúc nói, có hiệu ứng "nảy" khi xuất hiện.
- Trộn `voice.wav` bằng ffmpeg `adelay` + `amix`.
- **Cải tiến cần làm**: phụ đề đang chia theo tỷ lệ chữ nên lệch nhẹ; dùng Whisper trên Kaggle để lấy mốc từng từ chính xác.

---

## 2. Vẽ nhân vật — `studio/characters/`

Nhân vật **vẽ bằng code SVG** (không dùng ảnh AI; người dùng đã chọn hướng này). Hệ thống dạng dữ liệu, tái sử dụng cho mọi video.

### 2.1 Phong cách (bám video mẫu)
Thân hình **quả trứng**, đầu tròn trắng **to và chồng lên thân (không cổ)**, chân tay que đen mảnh, tay trắng tròn, **nét mực vẽ tay hơi rung** (bộ lọc SVG `feTurbulence` + `feDisplacementMap`, đổi seed mỗi 1/8 giây tạo hiệu ứng "boiling line"), đổ bóng cel ở bên phải đầu và thân, bóng mũ đổ lên trán, nhiều chi tiết trang phục (khuy, huy hiệu, túi, dây đeo). Thân nhún nhẹ theo nhịp thở (squash/stretch ~1%).
**Nguyên tắc:** bám phong cách video mẫu nhưng **thiết kế nhân vật gốc**, không sao chép nguyên nhân vật cụ thể của kênh khác.

### 2.2 File
- `cast.js` — dàn nhân vật. Mỗi nhân vật là một khai báo: `hat {type,color}`, `hair`, `glasses`, `mustache`, `outfit {type,coat,accent}`, `body {width,belly}`. **Thêm nhân vật = thêm một mục**, không cần viết code vẽ. Hiện có: `engineer`, `passenger`, `boss`, `captain`.
- `rig.js` — `drawCharacter(def, state)`. Mũ có: `hardhat, flatcap, bowler, captain, tophat, none`. Trang phục: `workcoat, suspenders, vest, uniform`. Muốn kiểu mũ/trang phục mới thì thêm vào `HATS` / `outfit()`.
- `expressions.js` — 14 biểu cảm: `neutral, happy, laugh, sad, angry, shock, suspicious, smug, tired, worried, confused, determined, scared, proud` (kèm mồ hôi, nước mắt, má hồng, khói giận, dấu hỏi, bọng mắt). Thêm biểu cảm = thêm mục vào `EXPRESSIONS`.
- Tư thế (`POSES` trong `rig.js`): `idle, point, shrug, up, shock, clip, thumb, window, hips, crossed, wave, facepalm, think, cheer, handshake, sit, run, slump`. Vật cầm tay (`prop`): `clipboard, cane, newspaper`.

### 2.3 Tham số trạng thái
`drawCharacter(CAST.x, { t, expr, pose, facing (-1..1, xoay 3/4), talk (0..1), prop, walk (0..1 chu kỳ đi), flip, view:'head'|'full' })`.
- **Xoay 3/4** (`facing`): mặt dịch về phía quay, mắt xa thu hẹp, có sống mũi, mũ nghiêng và dịch, thân hẹp lại, bàn chân hướng theo.
- `flip: true` lật nhân vật để hai người quay mặt vào nhau (ví dụ bắt tay).

### 2.4 Đặt nhân vật vào video (`CHARS` trong `main.js`)
Mỗi câu một mảng `{ cast, x, scale, expr, pose, prop, facing, flip, delay }`. Nhân vật là lớp DOM đè lên cảnh 3D, trượt vào từ dưới 0.45 giây, trượt ra 0.3 giây cuối shot.
- Hộp mỗi nhân vật 820x1000 px, viewBox 400x800 nên 1 đơn vị ≈ 1.25px × `scale`.
- **Bắt tay:** hai nhân vật `x = ±250×scale` (đã chạy tốt ở `scale 1.2`, `x = ±300`), một người `flip: true`.
- Phụ đề đặt ở `top: 760px`; nhân vật hạ xuống 120px để đầu không che phụ đề.

### 2.5 Kiểm tra chất lượng
`node gallery.mjs expr pose face move` → ảnh trong `studio/build/gallery/` (lưới biểu cảm, tư thế, xoay mặt, chuyển động). Xem ảnh trước khi dùng nhân vật/biểu cảm mới.

### 2.6 Hạn chế đã biết / việc cần làm
Chu kỳ đi/chạy còn cứng; chưa có squash/stretch mạnh khi hành động; nhân vật ngồi bị cắt chân ở mép dưới; chưa có bóng đổ thật xuống sàn 3D và chưa ăn màu ánh sáng của cảnh; chưa nhép miệng theo giọng; chưa có nhân vật nữ và nhân vật trẻ em/người già.

---

## 3. Vẽ bối cảnh — `studio/main.js`

Bối cảnh là **cảnh 3D low-poly tự dựng bằng Three.js** (không có model ngoài). Tất cả "bộ cảnh" (set) nằm trong cùng một scene, đặt cách nhau theo trục x (sky x=0, panelSq 100, panelRd 140, hangar 200, tank 300, cabin 400) và chỉ hiện set đang dùng bằng `show('tên')`.

### 3.1 Cách dựng
- Hình khối: primitive (box, cylinder, sphere, cone, extrude) với `flatShading: true`. Máy bay dựng từ các khối (`buildPlane`), tấm vỏ có lỗ cửa sổ dựng bằng `ExtrudeGeometry` có lỗ (`wallWithHole`: vuông hoặc tròn).
- **Chất liệu có họa tiết** tự sinh bằng canvas (`BASE`: metal, concrete, corrugated, wood, fabric) + `bumpMap`. **Bài học:** hạt nhiễu quá thô trông như cát, nên điểm hạt chỉ 1px, mật độ thấp, tile nhỏ (`repeat` ~0.5 cho tấm kim loại); `bumpMap` trên tấm lớn gây sọc răng cưa nên chỉ dùng cho sàn/tường.
- **Ánh sáng:** `HemisphereLight` + một `DirectionalLight` đổ bóng; hàm `light(origin, offset, ambient, sunIntensity, shadowSize)` đặt đèn theo từng set mỗi shot. Nền và sương mù (`fog`) đổi theo shot (`skyFog`, `noFog`).
- **Bầu trời:** vòm cầu tô gradient bằng vertex color + mây (nhóm icosahedron) trôi + mặt trời bằng sprite phát sáng. Bên ngoài cửa sổ là mặt phẳng xanh + mây tròn nhỏ (màu cố tình đậm vì tone mapping làm sáng).
- Chi tiết tạo không khí: tia sáng xuyên cửa nhà xưởng (mặt phẳng cộng sáng), bụi trôi quanh camera (`updateDust`), bong bóng trong bể nước, đồng hồ áp suất (SVG đè lên).

### 3.2 Hậu kỳ (tạo cảm giác điện ảnh)
Chuỗi `EffectComposer`: RenderPass → **GTAO** (bóng khe/AO) → **Bloom** (ngưỡng 0.97, độ mạnh ~0.25–0.28; mạnh hơn sẽ làm cửa sổ cháy trắng) → **Bokeh DOF** (tiêu cự = khoảng cách camera→điểm nhìn, khẩu độ theo set) → OutputPass (ACES tone mapping) → **shader chỉnh màu** (bão hòa 1.18, tương phản 1.08, tông lạnh ở vùng tối/ấm ở vùng sáng, tối góc, hạt phim).

### 3.3 Bài học / lỗi hay gặp
- `MeshBasicMaterial` vẫn bị tone mapping làm sáng → chọn màu đậm hơn mong muốn.
- Lớp phủ đỏ (`redV`) và bloom dễ dùng quá tay làm ảnh bạc màu; giữ nhẹ.
- `PCFSoftShadowMap` đã bị Three.js bỏ (cảnh báo, tự dùng PCF).

### 3.4 So với video mẫu
Video mẫu là render 3D cao cấp (hang đá, đầu tàu, nhà ga). Của ta còn thua ở độ chi tiết mô hình. Hướng nâng cấp: thêm chi tiết bối cảnh (dụng cụ, giàn giáo, đèn treo), mây dày hơn, hiệu ứng khói/tia lửa, texture chi tiết hơn, bóng đổ nhân vật xuống sàn.

---

## 4. Hiệu ứng, chuyển động, camera

### 4.1 Cấu trúc shot
`SHOTS[i](lt, d, u, t)` — một hàm cho mỗi câu thoại: `lt` = giây trong câu, `d` = độ dài câu, `u = lt/d` (0→1), `t` = thời gian tuyệt đối. Trong hàm: `show(set)`, `light(...)`, hoạt hình vật thể, đặt camera bằng `lookAt(px,py,pz, lx,ly,lz, fov, roll)`.
- Hàm làm mượt: `sm(u)` (smoothstep) để nội suy `lerp(a, b, sm(u))`.

### 4.2 Camera (các chuyển động đã dùng)
- **Quay vòng** quanh vật thể (cảnh máy bay: góc `a` thay đổi, bán kính thu nhỏ).
- **Đẩy vào (push-in / dolly)**: lùi gần dần tới cửa sổ vuông, hành khách.
- **Trượt/lia** trong nhà xưởng; **zoom cận** vào góc cửa sổ nơi vết nứt.
- **Rung camera** (`shake(t, biên độ)`) tăng khi máy bay vỡ và khi vết nứt xuất hiện.
- Cảnh cuối chuyển từ cận cảnh sang cảnh rộng bằng cách đổi set giữa shot và nháy sáng.

### 4.3 Hiệu ứng
- **Nháy chuyển cảnh**: nháy trắng 0.12s ở đầu mỗi câu (`cut`); nháy trắng/đỏ khi sự cố (`flashV`, `redV`).
- **Tia ứng suất**: các vệt đỏ tỏa ra từ góc cửa sổ vuông, nhấp nháy; cửa sổ tròn thì vòng xanh lá đều (ý nghĩa: lực dồn một điểm vs dàn đều). Hàm `setStress(set, mức, t, kind)`.
- **Vết nứt** mọc dần theo tiến độ `setCrack(set, p)` (đoạn nứt có phát sáng đỏ phía sau).
- **Mảnh vỡ** bay ra khi thân máy bay nứt; đuôi khói máy bay rơi.
- **Chữ trên màn hình:** tiêu đề lớn ("1954"), bộ đếm ("2.753 lần") đếm tăng theo `sm(u)`, đồng hồ áp suất kim dao động.
- **Phụ đề:** chữ trắng viền đen dày, font Segoe UI Black, hiệu ứng nảy khi xuất hiện.
- **Mờ dần** đầu/cuối video (0.25s / 0.6s).

### 4.4 Render
- `studio/render.mjs`: mở `scene.html` trong Chrome headless, gọi `window.renderAt(t)` cho từng khung (xác định, không phụ thuộc thời gian thực), chụp JPEG chất lượng 93, truyền qua ống vào ffmpeg (libx264, crf 17, 30fps). Chế độ ảnh tĩnh: `node render.mjs still 3.9,11,...` (ra `build/stills/`).
- Biến môi trường `PORT` để chạy song song ảnh tĩnh khi đang render video (mặc định 8123).
- Tốc độ tham khảo: khoảng 45 khung/phút trên RTX 3050 Laptop (≈ 30 phút cho 45 giây).
- ffmpeg lấy từ gói Python `imageio-ffmpeg` (đường dẫn trong `render.mjs`).
- Khi đổi giọng/timeline, **thời lượng từng shot đổi nên phải render lại toàn bộ**.

---

## 5. Công cụ và môi trường
Node + `three`, `puppeteer-core` + Chrome cài sẵn; Python: `edge-tts`, `kaggle` CLI, `numpy`, `imageio-ffmpeg`, `yt-dlp` (tải video mẫu). Windows/PowerShell/Git Bash. Key Kaggle: `.secrets/kaggle_keys.json` (git-ignored, không bao giờ commit hay in ra).

## 6. Git
Repo: https://github.com/LeThanhToan8422/VIDEOS (nhánh `master`), định danh LeThanhToan8422. Không commit: `.secrets/`, `node_modules/`, `build/`, `output/`, `reference/` và file media. Chỉ commit/push khi người dùng yêu cầu.

## 7. Backlog cải tiến (ưu tiên)
1. Giọng nhân vật riêng (mục 1.2) + nhép miệng theo biên độ âm thanh.
2. Mốc từng từ chính xác bằng Whisper để phụ đề khớp tuyệt đối.
3. Bóng đổ nhân vật xuống sàn 3D, ăn màu ánh sáng cảnh.
4. Nhân vật đi lại thật trong cảnh, ngồi không bị cắt chân, squash/stretch.
5. Bối cảnh chi tiết hơn (mô hình, mây, khói, tia lửa), thư viện bối cảnh dùng lại.
6. Nhạc nền và hiệu ứng âm thanh (chưa có; hiện chỉ có giọng đọc).
7. Tách `main.js` thành module: thư viện set bối cảnh, thư viện hiệu ứng, camera presets.
8. Tạo kịch bản tự động từ chủ đề + mẫu cấu trúc kể chuyện.

## 8. Nhật ký các video
### Video 1 — "Vì sao cửa sổ máy bay hình tròn" (vụ Comet 1954), 45s
- Câu chuyện mới, cùng phong cách video mẫu; 9 câu/9 cảnh, tiếng Việt.
- Giọng: thử edge-tts (v1), chuyển sang VieNeu "Hải Đăng" trên Kaggle (v3, bản dùng).
- Đồ họa giai đoạn 1: hậu kỳ + chất liệu; giai đoạn 2: nhân vật (thân trứng, nét mực rung); giai đoạn 3: hệ thống nhân vật dạng dữ liệu (14 biểu cảm, xoay 3/4, nhiều nhân vật).
- Kết quả tốt: nhịp kể, hiệu ứng vết nứt/ứng suất, chuyển cảnh, nhân vật bắt tay.
- Cần làm tốt hơn ở video 2: xem mục 7, đặc biệt giọng nhân vật, phụ đề chính xác từng từ, bối cảnh chi tiết hơn, nhạc nền.

*(Video tiếp theo: thêm mục mới ở đây — ghi những gì làm được, bài học, và đánh dấu việc đã xong ở mục 7.)*

### Rule: characters must fit the story (user feedback, ep02)
Never reuse a cast from another topic or invent random characters. Before each video, ask "who would actually be in this story?" and add fitting cast entries (job, outfit, colours, props) plus a role label on screen.
- ep02 (banking): `borrower` (orange suspenders, house buyer) + `banker` (navy suit, gold tie, glasses), with "NGƯỜI VAY" / "NGÂN HÀNG" tags. The plane cast (passenger/boss) was wrongly reused first and replaced before the final render.

### Video 2 — "Sau Đồng Tiền" ep02 (banking), 9:16 long video
- Pipeline: Kaggle voice (45 beats) -> `timeline_ep.py` -> `node studio/tools/render_ep.mjs ep02 frames 3` -> ffmpeg mux -> `output/ep02/sau_dong_tien_ep02.mp4` (23.742 frames, ~13 min, ~5.8 fps with 3 workers).
- Lesson: the render script skips existing frames, so an interrupted render resumes by re-running. Do NOT start a second render while one runs (port 8140 EADDRINUSE); check `tasklist | grep node` first.
- Mux: `ffmpeg -framerate 30 -i frames/f%06d.jpg -i voice.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest`.
- Shorts: `python -X utf8 studio/tools/make_shorts.py ep02` cuts the finished long video by parts into 8 shorts (`output/ep02/shorts/`, 88–140s). Each has a 3s intro card ("Phần k/8", previous part title) and 3s outro card ("Tiếp theo: <next part>"; the last one points to ep3). Part 5 is split in two at beat 118. Cards are ffmpeg drawtext (one drawtext per line, centered; Segoe UI Black). Lesson: draw each wrapped line separately, `line_spacing` on multi-line drawtext breaks layout.
