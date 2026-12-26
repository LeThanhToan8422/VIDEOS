# VIDEOS project rules

## Kaggle jobs (MANDATORY)

Heavy image/video/TTS rendering runs on Kaggle GPU. Keys are in `.secrets/kaggle_keys.json` (git-ignored; never print them in full or send them anywhere except Kaggle). Authenticate with `KAGGLE_API_TOKEN=<key>`.

**Every time a job is pushed to Kaggle, you MUST follow this rule:**

1. After `kaggle kernels push`, check `kaggle kernels status <owner>/<slug>` within seconds (about 8s max), never wait a minute.
2. If the status is `QUEUED`, it will not start. Do not wait. Cancel it right away with `kaggle kernels delete <owner>/<slug> -y` (the CLI has no separate cancel command), then push it again.
3. Repeat until the status is `RUNNING`. Only then wait for completion (`COMPLETE`) and download the output with `kaggle kernels output`.
4. Run only one retry loop at a time. Parallel loops hit the "Maximum batch GPU session count of 2" error. Stop old loops before starting a new one.
5. Use ONE key per job (default: key 1; the user may ask for another with `KEY_IDX=1`, key 2 = minhaydoi). Do NOT rotate between keys on your own when a job queues; just delete and re-push on the same key.

Ready-made script: `studio/tools/kaggle_run.sh` (usage: `bash studio/tools/kaggle_run.sh ep02`) (push, check, delete and re-push while QUEUED, then wait for COMPLETE).

## Video studio

**Before making any video, read `docs/VIDEO_PLAYBOOK.md` (how we do voice, characters, scenes, render, shorts). After every video, update its Journal (section 9) and improve the sections that changed, so each video is better than the last.**

- Layout (see README.md): the ONLY style is 2D chibi (pycairo) in `studio/` (engine + `series/sdt/`), vertical 1080x1920 30fps. Per-episode data in `episodes/<ep>/` (script, beats, `voice/` Kaggle job), generated files only in `build/` and `output/`. Pipeline: Kaggle voice -> `studio/tools/timeline_ep.py` -> render script modelled on `studio/series/sdt/pilot_clip.py` (frames piped to ffmpeg) -> `make_shorts.py`. Run every command from the repo root.
- **The old SVG + headless-Chrome style (white stick characters, `render_ep.mjs`, `plan.js`, `studio/engine`, `studio/characters`) was deleted on 2026-12-22 at the user's request. NEVER recreate it or follow it.** Style reference: `D:\Projects\VIDEOS_2D_3D`.
- Characters are code-drawn chibi (pycairo, `studio/series/sdt/characters.py`), not AI images, and must fit each video's story. Review stills with the user before full renders.

## Cổng duyệt hình 9/10 và quy tắc render (MANDATORY, thêm 23/12/2026)

- **Đọc `docs/REVIEW_RUBRIC.md` trước khi dựng/duyệt hình** (tham khảo `D:\Projects\VIDEOS_2D_3D\series\tay_du_ky\docs\DESIGN_RULES.md`, bỏ phần hài/khổ ngang). Claude đóng 2 vai: người thiết kế + người review KHÓ TÍNH. **Mọi hạng mục >= 9/10 mới được render dài hay báo "đạt"; dưới 9 là KHÔNG ĐẠT.** Phải nhìn ảnh thật ở 3 mức (toàn khung, crop 100%, nhân vật + thẻ + phụ đề ở kích thước video, mỗi PHẦN ít nhất 1 khung), ghi điểm thật vào `episodes/<ep>/REVIEW_LOG.md` và báo người dùng. Điểm của người dùng là quyết định cuối.
- **Thẻ số liệu** (`studio/series/sdt/cards.py`): số khớp kịch bản và `sources.md`, mục "CHƯA kiểm" phải ghi "khoảng/ước tính" trên thẻ; không che mặt/phụ đề; nền thẻ đặc + scrim tối phía sau.
- **Render** (`studio/series/sdt/render_ep.py`, đọc `episodes/<ep>/direction.py`): máy chỉ có ~15 GB RAM, KHÔNG chạy song song với render khác (từng sập `ArrayMemoryError`). Mặc định `WORKERS=3`, render theo đoạn 300 khung chạy lại được. Chỉ tắt tiến trình do chính mình khởi động. Trước khi treo máy, thử 1 khung ở MỌI phần. Đổi hình/giọng thì phải render lại cả phần đã xong.
- Không có Node trong dự án này (không cần `.nvmrc`).


## Diễn theo lời (MANDATORY, thêm 26/12/2026)

- **Đọc `docs/STORY_STYLE_RULES.md` trước khi dựng hình.** Nhân vật diễn đúng nội dung từng câu (hành động, bối cảnh, vật thật), KHÔNG đứng đọc thoại như người dẫn chương trình. Nhân vật dùng `studio/series/sdt/rig2.py`. Áp dụng cho mọi video mới và làm lại Sau Đồng Tiền từ ep31.
