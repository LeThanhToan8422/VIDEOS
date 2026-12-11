# VIDEOS — MỘT PHÚT SỬ VIỆT (nhánh `histories`)

Kênh **Một Phút Sử Việt**, loạt "Các trận đánh lịch sử Việt Nam": mỗi trận một video reel 9:16 hoàn chỉnh (1080x1920, 30fps), tổng (intro + thân + outro) dưới 3 phút, không cắt shorts. Hoạt họa 2D SVG, nhân vật vẽ bằng code.

> Mỗi nhánh là một kênh riêng. Kênh SAU ĐỒNG TIỀN nằm ở nhánh `master`; nhánh này **không** chứa mã hay dữ liệu của kênh đó.

## Đọc trước khi làm
- `docs/HISTORIES_RULES.md` — quy trình, nhận diện kênh, quy tắc kiểm chứng sử liệu, **danh sách trận đã làm**.
- `docs/VIDEO_PLAYBOOK.md` — cách làm giọng, nhân vật, cảnh, render, ảnh bìa + nhật ký từng trận.
- `Series.md` — lộ trình các trận.

## Cấu trúc thư mục

```
VIDEOS/
├── CLAUDE.md                 quy tắc dự án (Kaggle, quy trình trận đánh)
├── Series.md                 lộ trình series
├── docs/                     HISTORIES_RULES.md, VIDEO_PLAYBOOK.md, PUBLISHING.md ...
├── episodes/                 DỮ LIỆU TỪNG TRẬN (mỗi trận một thư mục, mã như ep06_hbt40, ep07_lh981 ...)
│   ├── <ep>/script.md        kịch bản
│   ├── <ep>/sources.md       nguồn đã kiểm, mốc bị bỏ/bất đồng
│   ├── <ep>/build_beats.py   script.md -> beats.json (+ job giọng voice/)
│   ├── <ep>/plan.js          kế hoạch cảnh/nhân vật theo nhịp
│   └── hintro/ houtro/ hbrand/   intro, outro và giọng nhận diện kênh (đã dựng sẵn)
├── studio/                   CODE DÙNG CHUNG
│   ├── engine/               engine 2D SVG (engine.js, scenes_war.js, war.js, lib.js, ep.html, thumb_h.html)
│   ├── characters/           nhân vật vẽ bằng code (cast.js, rig.js, expressions.js)
│   ├── assets/brand/         logo, banner của kênh
│   └── tools/                kaggle_run.sh, voice_run.py (mẫu job giọng), timeline_ep.py, sfx_ep.py,
│                             render_ep.mjs, attach_hist.py (gắn intro/outro), make_thumbs*.mjs
├── build/<ep>/               (git bỏ qua) wavs, timeline.json, frames ...
├── output/<ep>/              (git bỏ qua) video .mp4 và ảnh bìa
└── .secrets/                 (git bỏ qua) khóa Kaggle và đăng bài
```

Quy ước: **mọi lệnh chạy từ gốc repo**; dữ liệu riêng của trận nằm trong `episodes/<ep>/`, code dùng chung trong `studio/`, file sinh ra chỉ nằm trong `build/` và `output/`.

## Quy trình một trận (ví dụ ep06_hbt40)

```bash
python episodes/ep06_hbt40/build_beats.py        # (chạy trong episodes/ep06_hbt40) script -> beats.json + voice/run.py
bash   studio/tools/kaggle_run.sh ep06_hbt40     # giọng trên Kaggle -> build/ep06_hbt40/wavs/
python studio/tools/timeline_ep.py ep06_hbt40    # timeline + voice.wav
node   studio/tools/render_ep.mjs ep06_hbt40 still 5,60,120   # xem khung tĩnh trước
bash   build/go_h.sh ep06_hbt40 8181 ep06_hai_ba_trung_40.mp4      # render + ghép giọng + intro/outro + kiểm độ dài
```

Chi tiết từng bước và quy tắc: `docs/HISTORIES_RULES.md`.
