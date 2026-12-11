# Bàn giao công việc (2026-12-11) — đọc file này đầu tiên khi mở phiên mới

## 1. SAU ĐỒNG TIỀN (nhánh master, kênh YouTube SAU ĐỒNG TIỀN)
- Đã đăng YouTube: ep04–ep12 đủ (1 video dài + 9 short mỗi tập, có ảnh bìa riêng). Còn ep13–ep30 chưa đăng.
- Đăng tiếp: `python -X utf8 studio/tools/publish.py run --platform youtube --ep epNN --go` (từng tập; không ngắt giữa chừng; script `build/push_all.sh` đẩy lần lượt ep05→ep30 và dừng khi lỗi — sửa vòng lặp để bắt đầu từ ep13). Quy tắc đăng: docs/PUBLISHING.md mục "Quy tắc đăng YouTube".
- Hạn mức YouTube: 100 lượt tải/ngày (xem Google Cloud), từng gặp 429 tạm thời.
- Facebook: chờ người dùng gỡ chặn thiết bị mới của Facebook rồi lấy page_id/page_token. TikTok: app developers.tiktok.com đang chờ duyệt; chỉ đẩy vào hộp nháp.
- Cần kiểm nguồn trước khi đăng (xem episodes/epNN/sources.md): ep15, 17, 19, 20, 24, 27, 28.
