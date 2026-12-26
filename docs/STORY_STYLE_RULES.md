# Quy tắc "diễn theo lời" (chốt 26/12/2026, áp dụng cho Sau Đồng Tiền từ ep31)

Người dùng duyệt bản thử `output/ep33/demo_ke_chuyen_v3.mp4`. Mọi video mới làm theo cách này.

## Nguyên tắc số 1
Nhân vật KHÔNG đứng đọc thoại như người dẫn chương trình. Mỗi câu lời phải NHÌN THẤY được:
ai đang làm gì, ở đâu, với vật gì. Tắt tiếng vẫn đoán được đoạn đó nói về điều gì.

| Lời nói về | Hình |
|---|---|
| Một người làm gì | Nhân vật làm đúng việc đó (gõ máy, cầm thiệp, đi vào, quay lại, ôm vàng) |
| Ai đó dặn/nói | Người nói bước vào, chỉ tay, bong bóng có HÌNH vật được nhắc |
| Một con số | Con số nằm trên vật thật (điện thoại, tờ giấy, bảng giá), không phải thẻ chữ trôi |
| Phép tính | Cận cảnh tay cầm bút viết từng dòng |
| So sánh, chênh lệch | Vật so với vật (hai chồng vàng, cái cân), khoảng chênh được tô |
| Câu hỏi, giả định | Cảnh tưởng tượng (bóng người hưởng lợi, giá rơi, nhân vật toát mồ hôi) |

## Dựng cảnh
- Cảnh đổi theo ý trong lời, thường 2–5 giây; không cảnh nào đứng yên quá 6 giây (phải có diễn, máy quay hoặc vật chuyển động).
- Luân phiên cỡ cảnh: rộng → trung → cận → đặc tả tay/vật.
- Có chiều sâu (nền mờ khi cận), ánh sáng viền + bóng đổ, chuyển cảnh, tiếng động theo hành động, nhạc nền nhỏ.
- Vật và bảng không che mặt, tay, chữ trên vật, phụ đề. Tay viết nằm DƯỚI dòng đang viết.

## Nhân vật
- Dùng bộ `studio/series/sdt/rig2.py` (xoay người, bàn tay kiểu relax/open/fist/point/pinch/grip, biểu cảm, đi/ngồi).
- Chớp mắt, thở, miệng cử động khi nói; cử chỉ vào có nhịp (pop/ease), không bật tức thì.
- Dàn nhân vật theo đúng nội dung từng tập.
- Người thật (vụ án, lãnh đạo, doanh nhân): chỉ diễn hành động đã có nguồn trong `sources.md`; không bịa cảnh, lời thoại hay cử chỉ. Phần chưa có nguồn dùng nhân vật giả định, bóng người hoặc đồ vật.

## Quy trình mỗi tập
1. Chia cảnh theo `beats.json`: mỗi câu ghi rõ bối cảnh, ai, làm gì, vật gì, cỡ cảnh.
2. Kiểm khung tĩnh đầu/giữa mỗi cảnh, rồi tờ ảnh 1 khung/giây.
3. Theo `docs/REVIEW_RUBRIC.md`, ghi điểm thật vào `episodes/<ep>/REVIEW_LOG.md`; cho người dùng xem trước khi render dài.
4. Render theo đoạn, chạy lại được, không chạy song song với render khác.

## Mã tham chiếu
- `studio/series/sdt/story/ep33_demo_v2.py` (máy quay, chuyển cảnh, âm thanh), `ep33_demo_v3.py` (diễn bằng rig2).

## Mỗi tập phải có video full VÀ video short (người dùng chốt 26/12/2026)

- Làm xong video full thì cắt short ngay, không đợi nhắc. Một tập chỉ "xong" khi có cả hai.
- Mỗi short tối đa 3 phút (giới hạn YouTube Shorts, tính cả thẻ mở 4 s và thẻ kết 5 s). Không cắt vụn: gộp các phần liền nhau để một tập có khoảng 4–5 short, mỗi short khoảng 2–3 phút.
- Chỉ cắt ở ranh giới PHẦN. Cấu hình ở `episodes/<ep>/shorts.json` (`series`, `tag`, `next`, `groups`, `titles`).
- Lệnh: `python -X utf8 studio/tools/make_shorts.py <ep>` (cắt từ `output/<ep>/sau_dong_tien_<ep>_dien_raw.mp4`) → `output/<ep>/shorts/`.

## Công cụ storyboard

`studio/series/sdt/story/`: `engine.py` (`stills` / `video`), `lib.py` (bối cảnh, đạo cụ, tư thế), mỗi tập một file `epXX.py`. Render: `python -X utf8 studio/series/sdt/story/engine.py <ep> video` rồi `python -X utf8 studio/tools/brand.py attach <raw> <dien>`. Không sửa `lib.py`/`engine.py` khi đang render.
