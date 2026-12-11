# Đăng video kênh Một Phút Sử Việt (YouTube)

Công cụ: `studio/tools/publish.py` (chỉ YouTube, chỉ kênh Một Phút Sử Việt). Hàng đợi: `publish/queue_histories.json`. Khóa: `.secrets/publish.json` (git bỏ qua, **không bao giờ** in ra hay commit).

## Quy tắc
- **Không đăng khi chưa cho người dùng xem** video, ảnh bìa, tiêu đề, mô tả, thẻ. `--go` chỉ chạy khi người dùng yêu cầu.
- Chạy thử trước (`run` không có `--go` chỉ liệt kê). `--go` kiểm tên kênh của token phải là "Một Phút Sử Việt", sai là dừng.
- Khai báo nội dung AI (`containsSyntheticMedia`) luôn bật; không đặt "dành cho trẻ em"; danh mục 27 (Giáo dục), ngôn ngữ `vi`.
- Tiêu đề ≤ 100 ký tự, dạng "TÊN TRẬN NĂM: câu móc | Lịch Sử Việt Nam"; thẻ gồm tên trận, tướng hai bên, "Một Phút Sử Việt", từ khóa lịch sử Việt Nam. Không nhắc kênh trong lời video (đã có intro/outro).
- Mốc/tên trong mô tả phải khớp `episodes/<ep>/sources.md`.
- Hạn mức YouTube: 100 lượt tải/ngày cho mỗi dự án Google Cloud.
- **Ảnh bìa phải đặt SAU KHI YouTube xử lý xong video.** Đặt ngay lúc vừa tải lên (video dọc/Shorts) thì sau khi xử lý xong YouTube đè bằng một khung hình tự động, nên trên kênh thấy khung hình thay vì ảnh bìa (xảy ra ở trận 06–14 ngày 11/12/2026). `publish.py` giờ chờ `processingStatus = succeeded` rồi mới đặt (`wait_processed`), và đặt ảnh bìa sau cùng cho cả lô. Sau khi đăng luôn mở danh sách Shorts trên kênh để xem đúng ảnh bìa; sai thì chạy `thumbs --ep <ep> --force`.
- Tập đã đăng ngoài hàng đợi (ví dụ trận 01, 02) không đặt được ảnh bìa bằng công cụ; tìm video theo tiêu đề trên kênh rồi gọi `set_thumb`.
- Lỗi 429 khi tải lên = chạm giới hạn lượt tải của YouTube; đợi rồi chạy lại `run --go` (không tải trùng), đừng gọi dồn dập.

## Quy trình một trận
```bash
python -X utf8 studio/tools/publish.py add ep06_hbt40 --title "..." --desc-file mo_ta.txt --tags "a,b,c" --at 2026-12-12T20:00:00+07:00
python -X utf8 studio/tools/publish.py run --ep ep06_hbt40            # chạy thử, kiểm ảnh bìa: có
python -X utf8 studio/tools/publish.py run --ep ep06_hbt40 --go       # gửi thật (sau khi người dùng duyệt)
python -X utf8 studio/tools/publish.py thumbs --ep ep06_hbt40 --force # đặt lại ảnh bìa cho video đã tải
python -X utf8 studio/tools/publish.py status
```
- Video lấy từ `output/<ep>/*.mp4`, ảnh bìa dọc `output/<ep>/thumbnail_v.jpg` (xem `docs/VIDEO_PLAYBOOK.md` mục 5.1).
- Video tải lên ở chế độ riêng tư kèm giờ hẹn (`publish_at`); giờ đã qua thì công khai ở mốc 15 phút gần nhất.
- Tải bị ngắt giữa chừng: chạy lại, công cụ tìm video cùng tiêu đề trên kênh để không tải trùng.
- Token hết hạn: `publish.py auth` rồi chọn đúng kênh.
