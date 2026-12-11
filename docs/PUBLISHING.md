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


# Đăng TikTok (qua Buffer) — `studio/tools/publish_tiktok.py`

TikTok không cấp khóa API dễ dàng, nên đi đường **Buffer** (gói free có API). Kênh TikTok `motphutsuvietnam` đã nối sẵn trong Buffer.

## Luồng
video `output/<ep>/*.mp4` → **GitHub Release** `tiktok-media` của repo (phải **public**, Buffer chỉ nhận link video công khai) → Buffer `createPost` (GraphQL `https://api.buffer.com`) → TikTok tự đăng đúng giờ.

## Khóa (git bỏ qua, không dán vào chat)
- `.secrets/buffer.json` `{"token": "..."}` — tạo ở Buffer → Settings → API (hiện một lần).
- `.secrets/github.json` `{"token": "ghp_..."}` — token classic quyền `repo`.
- Sau đợt đăng nên thu hồi/tạo lại cả hai token.

## Lệnh (chạy từ gốc repo; mặc định CHẠY THỬ, chỉ `--go` khi người dùng bảo đăng)
```
python -X utf8 studio/tools/publish_tiktok.py status
python -X utf8 studio/tools/publish_tiktok.py run --every 15 [--ep epNN_x] [--limit 10]        # thử
python -X utf8 studio/tools/publish_tiktok.py run --every 15 --go                               # gửi thật
python -X utf8 studio/tools/publish_tiktok.py fix --every 15 --go                               # đặt lại giờ cho bài đã xếp lịch
```
- Caption lấy từ `build/tiktok/<ep>.txt` (dòng đầu = tiêu đề). Tập nào chưa có caption thì bị bỏ qua.
- Trạng thái ghi ở `publish/tiktok_state.json`.

## Quy tắc đã chốt
1. **Ngày giờ đăng: luôn là hôm nay và mốc gần nhất.** `--start` mặc định = bây giờ + 10 phút, làm tròn lên mốc 15 phút. `--every N` = các video cách nhau N phút (đã dùng 15). Không hẹn sang ngày khác nếu người dùng không bảo. (`--per-day 2` = 12:00/20:00 chỉ dùng khi được yêu cầu.)
2. **Ảnh bìa:** TikTok qua API KHÔNG nhận ảnh bìa riêng (Buffer từ chối `thumbnailUrl`), chỉ chọn được khung hình bằng `thumbnailOffset`. Cách làm: tool ghép `output/<ep>/thumbnail_v.jpg` làm 0,2 s đầu video (bản `build/tiktok_video/<ep>.mp4`, video YouTube không đổi) rồi đặt `thumbnailOffset=100` ms. Người xem thấy bìa lóe 0,2 s ở đầu.
3. Bật nhãn nội dung AI (`isAiGenerated`) cho mọi bài.
4. Gói Buffer free: tối đa **10 bài chờ** mỗi kênh → `--limit 10`, đợi đăng xong mới xếp lô sau. API: ~100 request/24 h.
5. **Giữ release `tiktok-media`** đến khi bài cuối đăng xong (Buffer tải video lúc đăng). Video bản TikTok tên `<ep>_tt.mp4`.
6. Kênh sai là dừng (tool kiểm tên `motphutsuvietnam`). Không đăng khi người dùng chưa xem video/ảnh bìa/caption.
