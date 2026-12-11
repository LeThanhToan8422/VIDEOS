# Bàn giao công việc (2026-12-11) — đọc file này đầu tiên khi mở phiên mới

## 1. SAU ĐỒNG TIỀN (nhánh master, kênh YouTube SAU ĐỒNG TIỀN)
- Đã đăng YouTube: ep04–ep12 đủ (1 video dài + 9 short mỗi tập, có ảnh bìa riêng). Còn ep13–ep30 chưa đăng.
- Đăng tiếp: `python -X utf8 studio/tools/publish.py run --platform youtube --ep epNN --go` (từng tập; không ngắt giữa chừng; script `build/push_all.sh` đẩy lần lượt ep05→ep30 và dừng khi lỗi — sửa vòng lặp để bắt đầu từ ep13). Quy tắc đăng: docs/PUBLISHING.md mục "Quy tắc đăng YouTube".
- Hạn mức YouTube: 100 lượt tải/ngày (xem Google Cloud), từng gặp 429 tạm thời.
- Facebook: chờ người dùng gỡ chặn thiết bị mới của Facebook rồi lấy page_id/page_token. TikTok: app developers.tiktok.com đang chờ duyệt; chỉ đẩy vào hộp nháp.
- Cần kiểm nguồn trước khi đăng (xem episodes/epNN/sources.md): ep15, 17, 19, 20, 24, 27, 28.

## 2. MỘT PHÚT SỬ VIỆT (nhánh histories)
- Làm việc trong worktree `D:\Projects\VIDEOS_hist` (nhánh histories); KHÔNG chuyển nhánh ở thư mục chính (master có file chưa commit). `.secrets` và `studio/node_modules` (junction) đã có trong worktree.
- Kênh YouTube Một Phút Sử Việt: token riêng (`PUBLISH_CHANNEL=histories`, mục youtube_histories trong .secrets/publish.json). Đã đăng 5 trận 01–05 (có ảnh bìa dọc, bật khai báo AI). Hàng đợi: publish/queue_histories.json.
- Tập 06–15 (xem `D:\Projects\VIDEOS_hist\Series.md`): nội dung xong (script, sources, beats, plan, cast, cảnh mới, sfx). Mã tập: hbt40, lh981, uc1075, dbd1258, bc1408, tdcd1426, rgxm1785, nhdd1789, cg1873, dbp1954.
- Giọng Kaggle: đã xong tất cả trừ nhdd1789 (đang chạy tại thời điểm bàn giao; nếu chưa có `build/nhdd1789/wavs/durations.json` thì `KEY_IDX=2 bash studio/tools/kaggle_run.sh nhdd1789`). Kaggle chạy được 2 job cùng lúc (key 3 = KEY_IDX=2).
- Render: `bash build/go_h.sh <ep> <PORT> <tên>.mp4` (timeline → sfx → render 4 worker → ghép giọng → intro/outro → kiểm độ dài <180 s). Bộ điều phối `bash build/orch.sh` tự chạy tối đa 3 render cùng lúc cho tập nào có giọng (dấu `build/go_<ep>.started`; xóa dấu nếu cần chạy lại tập). Video xong: `output/<ep>/<tên>.mp4` (tên trong orch.sh). Nếu phiên cũ chết giữa chừng: xóa dấu `go_<ep>.started` của tập chưa có mp4 rồi chạy lại orch.sh; render tự bỏ qua khung đã có (khung <3KB bị xóa và render lại).
- Việc còn lại: (1) chờ/kiểm render + độ dài, xem vài khung mỗi tập; (2) làm ảnh bìa (`node studio/tools/make_thumbs_h.mjs <mã tập>`; thêm dòng vào bảng T trong `VIDEOS_hist/studio/engine/thumb_h.html`) — chưa có cho 06–15; (3) viết tiêu đề/mô tả/thẻ vào publish/queue_histories.json như 3 trận trước, rồi cho người dùng xem trước khi đăng; (4) cập nhật bảng trận trong docs/HISTORIES_RULES.md, Series.md, nhật ký docs/VIDEO_PLAYBOOK.md (bài học: dùng worktree; điều phối 2 job Kaggle; Trương Phụ không có ở Bô Cô; Nguyễn Tri Phương không chỉ huy Cầu Giấy; ...); (5) chưa commit gì.
- Mốc bỏ/nguồn bất đồng của từng trận: episodes/<mã>/sources.md.
