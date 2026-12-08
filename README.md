# VIDEOS

Studio tạo video ngắn dạng kể chuyện: cảnh 3D low-poly (Three.js) + nhân vật que vẽ bằng code (SVG), giọng đọc TTS và phụ đề từng cụm từ. Xuất video dọc 1080x1920.

## Cấu trúc
- `studio/characters/` — hệ thống nhân vật (dàn nhân vật, biểu cảm, tư thế, xoay 3/4)
- `studio/main.js`, `studio/scene.html` — cảnh 3D, hậu kỳ, lớp nhân vật và phụ đề
- `studio/render.mjs` — render từng khung hình bằng Chrome headless, đẩy vào ffmpeg
- `studio/timeline_hd.py`, `studio/tts.py` — giọng đọc và dòng thời gian
- `studio/kaggle_tts/`, `studio/kaggle_run.sh` — chạy TTS VieNeu (giọng Hải Đăng) trên GPU Kaggle
- `CLAUDE.md` — quy tắc làm việc (gồm quy tắc đẩy job lên Kaggle)

Key Kaggle nằm trong `.secrets/` (không commit).
