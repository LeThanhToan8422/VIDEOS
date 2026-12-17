# Đăng video lên YouTube / Facebook / TikTok

Công cụ: `studio/tools/publish.py` (chạy từ gốc repo, `python -X utf8 ...`). Khóa/token để trong `.secrets/publish.json` (git bỏ qua; mẫu ở `publish/publish.example.json`). Mật khẩu tài khoản không bao giờ đi qua công cụ.

## Quy trình một lô
1. `publish.py meta [epNN ...]` – tạo `episodes/<ep>/publish.json` cho video dài + từng short: tiêu đề (lấy từ `Series.md`), mô tả (đoạn mở đầu + **chương** theo mốc phần + nguồn tham khảo + miễn trừ "giả định/không phải lời khuyên đầu tư/giọng AI" + hashtag). **Đọc và sửa tay file này nếu muốn** (`--force` mới ghi đè).
2. `publish.py plan --start 2026-12-14 [--long-every 4 --shorts-per-day 3]` – xếp lịch vào `publish/queue.json` (mặc định: 1 video dài lúc 20:00 mỗi 4 ngày; shorts của tập đó đăng 3 lần/ngày lúc 12:00, 17:00, 21:00 trong những ngày sau; giờ Việt Nam). Chỉnh giờ trong `publish/config.json` (xem `DEFAULT_CONFIG` trong code).
3. `publish.py status` – xem trạng thái từng mục.
4. `publish.py run [--platform youtube] [--ep ep21] [--limit 3]` – **chạy thử**, chỉ in ra việc sẽ làm.
5. `publish.py run --go ...` – gửi thật. Luôn gửi dưới dạng **riêng tư + hẹn giờ** (YouTube, Facebook) hoặc **nháp** (TikTok). Tới giờ hẹn nền tảng tự công khai; muốn dừng thì xóa/đổi lịch trên Studio. Có thể chạy lại nhiều lần: mục nào đã `uploaded` thì bỏ qua, mục lỗi sẽ thử lại.

## Quy tắc đăng YouTube (đã rút kinh nghiệm, làm đúng thế này)
- **Giờ công khai:** không dùng lịch cũ. Khi tải lên, giờ hẹn = giờ hiện tại + ~10 phút, làm tròn lên mốc 15 phút (10:30 -> 10:45) để lên sóng ngay. Video đã tải mà muốn đổi giờ: `publish.py resched --ep epNN` (cần quyền `youtube` đầy đủ, đã cấp lại bằng `auth youtube`).
- **Thứ tự:** video dài đăng trước, short sau (mô tả short chứa link video dài). Theo thứ tự thư mục epNN.
- **Hạn mức:** ~6 lần tải/ngày, đặt lại ~15:00 giờ VN. Lỗi `quotaExceeded` = đợi sang ngày. `--limit N` để chặn số lượng.
- **KHÔNG ngắt lệnh `run --go` giữa chừng.** Ngắt lúc video đã lên mà hàng đợi chưa ghi sẽ tải trùng (đã xảy ra: 2 bản phần 9/9 của ep04, phải xóa 1). Code nay tự chống: trước khi tải kiểm tra kênh có video cùng tiêu đề chưa (nhận lại, không tải lại) và ghi `queue.json` ngay sau khi tải xong. Nếu vẫn nghi trùng: liệt kê kênh theo tiêu đề rồi xóa bản thừa.
- **Khai báo nội dung AI/tổng hợp: luôn BẬT** (`containsSyntheticMedia: true`; mọi video của kênh do AI/TTS làm). Mặc định trong code đã là True.
- **Thẻ & mô tả:** thẻ ≤ 45 ký tự/thẻ (từ khóa, không phải câu dài), gồm tên kênh, chủ đề series, từ khóa chung, cụm tiêu đề các phần. Sửa thẻ/mô tả cho video đã tải: sửa `publish.json` -> `meta --force` -> `plan` -> `fixmeta --ep epNN` (giữ nguyên chế độ hiển thị).
- **Ảnh bìa:** video dài `output/<ep>/thumbnail_v.jpg`; mỗi short `output/<ep>/shorts_thumbs/shortKK.jpg` (`make_thumbs.mjs --v|--short`). Tự gắn khi tải lên; gắn lại cho video đã tải: `publish.py thumbs --ep epNN`.
- Short/video thường do YouTube tự phân: dọc/vuông và <= 3 phút = Short; video dài của kênh dài hơn 3 phút nên là video thường.

## Kênh YouTube
- Nhánh `master` chỉ đăng cho kênh **SAU ĐỒNG TIỀN**; công cụ chặn đăng nhầm kênh (`run --go` kiểm tra tên kênh của token phải khớp `EXPECT` trong code, sai là dừng).
- Kênh Một Phút Sử Việt có nhánh riêng `histories`, không dùng chung mã với nhánh này.
- Hạn mức YouTube: 100 lượt tải/ngày cho mỗi dự án Google Cloud.

## Cấp khóa từng nền tảng (làm một lần)
### YouTube (dễ nhất)
1. console.cloud.google.com → tạo dự án → bật **YouTube Data API v3**.
2. Màn hình đồng ý OAuth: loại *External*, thêm email của bạn vào *Test users*. (Dự án chưa xác minh có thể bị YouTube khóa video ở chế độ riêng tư và có hạn mức thấp ~vài video/ngày; muốn đăng công khai ổn định cần gửi xác minh/duyệt API.)
3. Credentials → *OAuth client ID* loại **Desktop app** → ghi `client_id`, `client_secret` vào `.secrets/publish.json`.
4. `publish.py auth youtube` → trình duyệt mở, đăng nhập đúng kênh, cho phép → công cụ lưu `refresh_token`.
- Mặc định bật khai báo *nội dung tổng hợp/AI* (`synthetic_disclosure`) vì cả hình lẫn giọng đều do AI/code tạo; đổi trong `publish/config.json` nếu bạn thấy không cần.
- Mỗi lần tải lên tốn khoảng 1.600 đơn vị hạn mức/ngày (mặc định 10.000) → ~6 video/ngày.

### Facebook Page (video dài + Reels)
1. developers.facebook.com → tạo App (loại Business) → thêm quyền `pages_manage_posts`, `pages_read_engagement`, `pages_show_list` (quyền cho trang bạn quản trị dùng được ở chế độ Development; đăng cho người khác cần Meta duyệt).
2. Graph API Explorer → lấy *User token* → đổi sang *Page token dài hạn* → ghi `page_id`, `page_token`.
3. Facebook chỉ cho hẹn giờ từ 10 phút đến ~30 ngày sau: mục xa hơn sẽ báo "BỎ QUA" và được gửi ở lần `run --go` sau.

### TikTok (khó nhất)
1. developers.tiktok.com → tạo App → bật *Content Posting API* (scope `video.upload`). Ứng dụng chưa được TikTok duyệt chỉ dùng được cho tài khoản thử nghiệm.
2. Lấy `access_token` (OAuth) ghi vào `.secrets/publish.json` (token hết hạn nhanh: cần lấy lại/làm mới).
3. Công cụ chỉ đẩy short vào **hộp nháp** của TikTok. Bạn mở app, chọn nháp, dán caption từ `publish/tiktok_captions.md` rồi bấm đăng. Nếu thấy phiền, dùng công cụ hẹn giờ bên thứ ba (Buffer, Metricool, Publer...) cho riêng TikTok với các file trong `output/<ep>/shorts/`.

## Lưu ý
- Code tải lên YouTube/Facebook/TikTok được viết theo tài liệu API, **chưa thử với tài khoản thật** (chưa có khóa). Lần đầu hãy chạy `--go --limit 1 --ep <một tập>` và kiểm tra bài trên Studio trước khi chạy cả lô.
- Mô tả của short có `{long_url}`: được thay bằng link YouTube của video dài nếu video đó đã được tải lên trước.
- Đăng công khai là quyết định của người dùng: Claude chỉ chạy `run --go` khi được bảo.

# Đăng TikTok qua Buffer — `studio/tools/publish_tiktok.py`
Thay cho đường TikTok API trực tiếp (hộp nháp). Port từ nhánh `histories`, dùng chung repo GitHub `LeThanhToan8422/VIDEOS`.
- Luồng: short trong `publish/queue.json` -> GitHub Release `tiktok-media-sdt` (repo phải **public**; tag riêng, không đụng `tiktok-media` của histories) -> Buffer `createPost` -> TikTok tự đăng.
- Khóa (git bỏ qua): `.secrets/buffer.json` `{"token": "...", "channel_name": "<tên kênh TikTok trong Buffer>"}`, `.secrets/github.json` `{"token": "ghp_..."}` (quyền repo). Lệnh `channels` liệt kê tên kênh. Tool dừng nếu tên không khớp.
- Lệnh: `channels`, `status`, `run [--ep epNN] [--limit 10] [--every 15] [--go]`, `fix --go`. Mặc định chạy thử.
- Caption = trường `caption` của short (đã có hashtag). Ảnh bìa: chèn `output/<ep>/shorts_thumbs/shortKK.jpg` làm 0,2 s đầu video (bản `build/tiktok_video/`).
- Quy tắc như bản histories: mốc gần nhất từ bây giờ, cách nhau 15', nhãn AI bật, tối đa 10 bài chờ/kênh (gói free), giữ release đến khi đăng xong, chỉ `--go` khi người dùng bảo. `publish.py` không còn đẩy TikTok.

## Quy tắc lô Buffer (TikTok + Facebook) — user chốt 2026-12-11
1. **Mỗi lô = 1 tập, đủ 10 slot: 9 short + 1 video hoàn chỉnh của tập đó.** Đăng hết một tập rồi mới sang tập kế (`run` tự chỉ lấy tập đầu tiên còn bài chưa xếp; short trước, video dài cuối lô).
2. Đăng cả hai kênh Buffer: TikTok `sau.ng.tin` (`run --go`) và Facebook Page SAU ĐỒNG TIỀN (`run --platform facebook --go`). Facebook: short = Reel, video dài = post video thường.
3. Giờ: hôm nay, mốc 15' gần nhất từ bây giờ, nối liền cách nhau 15'. Không xếp bài của tập khác vào slot còn thừa (đã từng lỡ xếp ep05-s01, đã xóa bằng `deletePost`).
4. Caption video dài: tiêu đề + danh sách các phần (🔹) + miễn trừ + hashtag; ảnh bìa `thumbnail_v.jpg` chèn 0,2 s đầu.
5. **TikTok qua Buffer từ chối video > 10 phút** ("Video must be no longer than 10 minutes"). Video dài ep04 dài 12:00 nên không lên TikTok được; Facebook nhận bình thường. Với TikTok một lô chỉ có 9 short (trừ khi video dài <= 10').
6. **Chốt (user, 2026-12-11): TikTok không đăng bản đầy đủ**, chỉ 9 short mỗi tập; video đầy đủ chỉ đăng Facebook (+ YouTube). Không cần chuẩn bị bản rút gọn.
7. **Tự động lấp slot (user yêu cầu 2026-12-11):** `publish_tiktok.py watch [--interval 10] [--platforms tiktok facebook]` kiểm tra Buffer mỗi 10', kênh nào còn < 10 bài chờ thì đẩy video kế tiếp (thứ tự tập, short trước video dài; TikTok chỉ short), giờ nối liền sau bài hẹn muộn nhất, cách nhau 15'. Chỉ chạy khi phiên đang mở; dừng bằng cách tắt tiến trình. Lệnh chạy nền: `python -X utf8 studio/tools/publish_tiktok.py watch > build/watch.log`.
8. **TikTok chặn 15 video/ngày/kênh** (Buffer báo "daily posting limit", bài chuyển `error` lúc đến giờ). `watch` giữ ≤ 14 bài trong mọi cửa sổ 24 giờ (`tt_slots`) và tự dọn bài lỗi (`reconcile`: xóa bài error trên Buffer, bỏ trạng thái queued để đẩy lại). Facebook chưa thấy giới hạn tương tự.
9. Giới hạn TikTok 15 video/ngày được kiểm cả hai kiểu: lúc xếp lịch/sửa giờ Buffer đếm theo **ngày giờ VN** (`LimitReachedError`), lúc đăng TikTok đếm theo **ngày UTC**. `tt_slots` giữ ≤ 15 ở cả hai. `publish_tiktok.py resched --go` dời bài đang chờ về mốc gần nhất hợp lệ.
10. **Hạn mức Buffer API: 600 request/24 giờ (và 150/15')** — vượt là bị khóa tới ~9 giờ (HTTP 429 `RATE_LIMIT_EXCEEDED`, header `Retry-After`). Đã bị khóa 2026-12-12 do `watch` hỏi mỗi 10'. Giờ `watch` mặc định 30', cache kênh, dừng hẳn khi gặp 429. Đừng gõ API lung tung khi đã bị khóa.
11. **TikTok báo lỗi lúc đăng = 15 video trong 24 giờ trượt** (không phải ngày lịch): bài hẹn khi 15 bài trước còn trong 24 giờ sẽ `error` ("daily posting limit"). `tt_slots` giờ kiểm cả 24 giờ trượt lẫn ngày VN; `reconcile` in lý do lỗi trước khi xóa.

## Chạy trên GitHub Actions (không cần bật máy) — thiết lập 2026-12-13
- **Workflow:** `.github/workflows/youtube.yml` (mỗi ngày 15:30 giờ VN = 08:30 UTC, ~19 video/ngày vì hạn mức upload YouTube) và `.github/workflows/buffer.yml` (mỗi giờ phút 17: `watch --once` cho TikTok + Facebook + Instagram). Cả hai chạy được thủ công ở tab Actions (Run workflow).
- **Video nằm ở đâu:** runner không có `output/`. Video và ảnh bìa chưa đăng được tải lên Release `sdt-media` (tên file = đường dẫn đổi `/` thành `__`); danh sách ở `publish/media_manifest.json` (được commit). Các tool gọi `media.exists()` / `media.ensure()` (`studio/tools/media.py`) nên không đổi cách dùng ở máy: nếu file có sẵn thì dùng luôn, không thì tải khi cần. **Làm thêm tập mới:** chạy `python -X utf8 studio/tools/media.py push` (tải lên phần còn thiếu, cập nhật manifest) rồi commit + push manifest.
- **Secrets (Settings → Secrets and variables → Actions):** `PUBLISH_JSON` = nội dung `.secrets/ci_PUBLISH_JSON.json` (chỉ mục `youtube`), `BUFFER_JSON` = nội dung `.secrets/buffer.json`. Token GitHub dùng `GITHUB_TOKEN` có sẵn. Khóa không bao giờ commit.
- **Trạng thái:** mỗi lần chạy xong workflow commit lại `publish/*.json` (queue.json cho YouTube; *_state.json + buffer_defer.json cho Buffer). Muốn chạy ở máy thì `git pull` trước.
- **KHÔNG chạy song song hai nơi:** khi đã bật Actions thì tắt `watch` ở máy và tác vụ `SDT_YouTube_Daily` (`schtasks /delete /tn SDT_YouTube_Daily /f`), nếu không hai nơi cùng đẩy bài (trạng thái lệch -> đăng trùng Buffer).
- **Hết hạn mức Buffer (429):** vòng đó dừng, ghi `publish/buffer_defer.json`; vòng đầu sau khi hồi sẽ dời các bài hẹn trong ngày sang ngày mai.
- **Lưu ý:** GitHub tự tắt workflow theo lịch nếu repo 60 ngày không có hoạt động (commit trạng thái tính là hoạt động). Refresh token YouTube hết hạn sau 7 ngày nếu dự án Google OAuth đang ở chế độ "Testing" — nếu YouTube báo `invalid_grant` thì chạy lại `publish.py auth youtube` rồi cập nhật secret `PUBLISH_JSON`.
- **MỖI NGÀY ĐÚNG 1 TẬP (user chốt 2026-12-13, tránh bị mạng xã hội coi là tài khoản bị hack):** Buffer (TikTok/Facebook/Instagram) xếp theo ngày của tập: phần 1..9 lúc 08:00, 09:30, 11:00, 12:30, 14:00, 16:00, 18:00, 20:00, 21:30, video đầy đủ (Facebook) 19:00, giờ VN (`cal_time`/`plan_due` trong publish_tiktok.py). `resched [--start-day YYYY-MM-DD] --go` xếp lại toàn bộ bài đang chờ theo lịch này; `defer` dời cả lịch xuống 1 ngày. YouTube: `publish.py run --platform youtube --one-ep --go` mỗi lần chỉ đăng 1 tập (tập lẻ ≤3 video gộp chung ngày với tập kế), hẹn công khai ngày kế tiếp, trải đều; workflow youtube.yml dùng sẵn.
- **2026-12-17: kênh Facebook trên Buffer đã tạo lại + kết nối lại; `facebook_state.json` xóa để đăng lại từ ep02 (kèm video đầy đủ ep02/ep03 qua `episodes/epNN/publish.json`). Facebook: tập mới đăng ngay trong ngày (trước 21:00), phần quá giờ nối nhau cách 15'. TikTok/Instagram không đổi (tập mới từ hôm sau). Mỗi kênh chạy theo nhịp riêng. `BUFFER_PLATFORMS` = `tiktok facebook instagram`. Khi sửa code: TẮT workflow buffer (API `/disable`) trước, vì lần chạy theo giờ dùng code cũ sẽ đẩy bài lệch.**
- **Biến `BUFFER_PLATFORMS`** (Settings → Secrets and variables → Actions → Variables): kênh buffer.yml chạy (mặc định `tiktok facebook instagram`). Đặt `tiktok` để tạm tắt Facebook/Instagram khi kênh trên Buffer báo "lost authorization" (cần vào Buffer kết nối lại kênh).
- **ffmpeg trên runner Linux từng treo vô hạn** khi chèn bìa bằng `-loop 1 ... -t 0.2` ở đầu vào: `bake()` nay tạo đoạn bìa riêng (`-t` ở đầu ra) rồi ghép; không thêm `setpts/fps` vào bộ lọc ghép (làm mất vài giây cuối video).
