# VIDEOS — SAU ĐỒNG TIỀN

Series NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ (video dọc 9:16, 1080x1920, 30fps).

> **Nhánh `histories`**: hướng nội dung khác — **các trận đánh lịch sử Việt Nam**, mỗi trận một video reel hoàn chỉnh dưới 3 phút (cùng pipeline và kiểu nhân vật vẽ bằng code). Tập đầu: `episodes/bd1288/` (Bạch Đằng 1288). Cảnh chiến trận ở `studio/engine/scenes_war.js` + `war.js`, âm thanh tổng hợp bằng `studio/tools/sfx_ep.py`. Quy trình + danh sách trận đã làm: `docs/HISTORIES_RULES.md`; nhật ký trong `docs/VIDEO_PLAYBOOK.md`. Đã có: Bạch Đằng 1288 (`bd1288`), Bạch Đằng 938 (`bd938`), Như Nguyệt 1077 (`nn1077`); intro/outro kênh: `hintro`/`houtro`, ghép bằng `studio/tools/attach_hist.py`.

## Cấu trúc thư mục

```
VIDEOS/
├── CLAUDE.md                 quy tắc dự án (Kaggle, quy trình video)
├── docs/VIDEO_PLAYBOOK.md    sổ tay làm video + nhật ký từng tập
├── brand/                    nhận diện kênh dùng chung: loi.json (lời intro/outro), voice/ (job Kaggle giọng Hải Đăng)
├── episodes/                 DỮ LIỆU TỪNG TẬP (mỗi tập một thư mục)
│   └── ep02/
│       ├── script.md         kịch bản gốc
│       ├── build_beats.py    script.md -> beats.json (chia nhịp, chuẩn hóa số cho TTS)
│       ├── beats.json        các nhịp (mỗi nhịp = một câu đọc)
│       ├── plan.js           kế hoạch cảnh/nhân vật theo nhịp của tập này
│       └── voice/            job Kaggle sinh giọng (run.py + kernel-metadata.json)
├── studio/                   CODE DÙNG CHUNG cho mọi tập
│   ├── engine/               engine đồ họa 2D SVG (engine.js, scenes.js, lib.js, ep.html)
│   ├── characters/           nhân vật vẽ bằng code (cast.js, rig.js, expressions.js)
│   └── tools/                công cụ dòng lệnh
│       ├── kaggle_run.sh     đẩy job giọng lên Kaggle, tự xử lý QUEUED, tải wav về
│       ├── timeline_ep.py    wav + beats -> timeline.json, phụ đề, voice.wav
│       ├── render_ep.mjs     render khung hình song song (Chrome headless)
│       ├── brand.py          intro 5s + outro 16s của kênh (xu vàng ₫, nút ĐĂNG KÝ) và thẻ mở/cuối cho shorts
│       ├── make_shorts.py    cắt shorts từ video dài, thêm thẻ mở/cuối nối tập
│       └── sfx_ep.py         (nhánh histories) trống trận, tù và, sóng, lửa, nhạc nền dâng cao -> build/<ep>/sfx.wav
├── build/<ep>/               (git bỏ qua) file trung gian: wavs/, timeline.json, voice.wav, frames/, stills/, shorts/
├── output/<ep>/              (git bỏ qua) thành phẩm: video dài .mp4 và shorts/
└── .secrets/                 (git bỏ qua) khóa Kaggle
```

Quy ước: **mọi lệnh chạy từ gốc repo**; dữ liệu riêng của tập nằm trong `episodes/<ep>/`, code dùng chung trong `studio/`, file sinh ra chỉ nằm trong `build/` và `output/`.

## Quy trình một tập (ví dụ ep02)

```bash
python episodes/ep02/build_beats.py                      # 1. kịch bản -> beats.json
bash   studio/tools/kaggle_run.sh ep02                   # 2. giọng trên Kaggle -> build/ep02/wavs/
python studio/tools/timeline_ep.py ep02                  # 3. timeline + voice.wav
node   studio/tools/render_ep.mjs ep02 still 5,60,120    # 4. xem khung tĩnh trước
node   studio/tools/render_ep.mjs ep02 frames 3          # 5. render toàn bộ (chạy tiếp được nếu bị ngắt)
ffmpeg -framerate 30 -i build/ep02/frames/f%06d.jpg -i build/ep02/voice.wav   -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest output/ep02/sau_dong_tien_ep02.mp4   # 6. ghép
python -X utf8 studio/tools/make_shorts.py ep02          # 7. shorts -> output/ep02/shorts/
```

Tập mới: thêm `episodes/epNN/` (script, beats, plan.js, voice/), nhân vật mới vào `studio/characters/cast.js`.
