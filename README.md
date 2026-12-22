# VIDEOS — SAU ĐỒNG TIỀN

Series NGÂN HÀNG VÀ HỆ THỐNG TIỀN TỆ (video dọc 9:16, 1080x1920, 30fps).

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
│       └── voice/            job Kaggle sinh giọng (run.py + kernel-metadata.json)
├── studio/                   CODE DÙNG CHUNG: engine/ (chibi 2D pycairo), series/sdt/ (nhân vật, nền, ánh sáng, clip mẫu), tools/ (Kaggle, timeline, shorts, publish)
│   └── tools/                công cụ dòng lệnh (Actions chạy publish.py, media.py, publish_tiktok.py ở đây: đừng đổi đường dẫn)
│       ├── kaggle_run.sh     đẩy job giọng lên Kaggle, tự xử lý QUEUED, tải wav về
│       ├── timeline_ep.py    wav + beats -> timeline.json, phụ đề, voice.wav
│       ├── brand.py          intro 5s + outro 16s của kênh (xu vàng ₫, nút ĐĂNG KÝ) và thẻ mở/cuối cho shorts
│       └── make_shorts.py    cắt shorts từ video dài, thêm thẻ mở/cuối nối tập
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
python -X utf8 studio/series/sdt/pilot_clip.py 1.5 5   # 4. xem khung tĩnh (giây) trước
python -X utf8 studio/series/sdt/pilot_clip.py        # 5. render đoạn mẫu -> output/_test/ (mẫu để dựng cả tập)
python -X utf8 studio/tools/make_shorts.py ep02          # 7. shorts -> output/ep02/shorts/
```

Tập mới: thêm `episodes/epNN/` (script, beats, voice/), nhân vật/nền mới vào `studio/series/sdt/`.
