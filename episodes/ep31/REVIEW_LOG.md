# ep31 — REVIEW_LOG (rubric: docs/REVIEW_RUBRIC.md)

## Vòng 1 (23/12/2026) — 16 khung, mỗi phần >= 1 khung. KHÔNG ĐẠT.
Điểm: nhân vật: nhận dạng 8.5 | tư thế/tay 6.5 | mặt+viseme 8 (mắt quá to, nét mặt lặp) | trang phục 8.5 | render 8.5 | nhất quán 8.5 | hòa cảnh 8
Bối cảnh: bố cục 8 | chiều sâu 7 (thiếu tiền cảnh khung) | ánh sáng 8 | chi tiết 7.5 | tương phản 8.5 | kỹ thuật 8.5 | kể chuyện 7 | tách lớp 8
Thẻ: số liệu khớp 9 | đọc nhanh 8 (nhãn bars 36px < 40) | đúng lúc 8.5 | che/lộ nền 6 | kiểu thẻ 9
Dựng: cử chỉ 6 (xoay vòng theo số beat, giơ tay khi nét mặt lo) | đa dạng cảnh 6 (6/10 phần cùng một phòng) | phụ đề 8
Lỗi nghiêm trọng:
1. Phần 7 (~419 s): thẻ "drop" không phủ hết nền, tiêu đề bảng giá "GIÁ VÀNG HÔM NAY" thò lên trên thẻ khi camera zoom.
2. Tay chỉ là hình tròn, không khuỷu/ngón (engine chibi.arms dùng chung) — chưa sửa được ở vòng này.
Lỗi khác: phần 3 (ký ức lạm phát) cùng phòng sáng vui như phần 1; không có tiền cảnh mờ làm khung; cử chỉ không theo ý câu; nhãn bars 36px.
Việc sửa vòng 2: màn tối phía sau thẻ (scrim); phòng "đêm" cho phần 3, 5, 7; tiền cảnh lá ở hai góc dưới; cử chỉ theo ý (câu hỏi -> 'wide', ít giơ tay); nhãn bars 40px.

## Vòng 2 (23/12/2026) — đã sửa, xem lại 8 khung (rev2.png). VẪN CHƯA ĐẠT 9.
Đã sửa: scrim tối phía sau thẻ (hết lộ tiêu đề bảng giá ở phần 7; ghost chỉ còn trong 0,35 s fade-in); phòng "đêm" (trăng, tông tím, đèn ấm) cho phần 3 và 5; lá tiền cảnh ở hai góc dưới (nhà + tiệm); cử chỉ theo ý (câu hỏi -> 'wide', giơ tay hiếm và chỉ khi nét mặt không lo); nhãn bars 40px.
Điểm ước lượng sau sửa: bối cảnh chiều sâu 8.5, kể chuyện 8; thẻ che/lộ nền 8.5; đa dạng cảnh 7.5 (3 cảnh/10 phần); cử chỉ 7.
Còn dưới 9 (chặn render dài):
1. Tay nhân vật = hình tròn, không khuỷu/ngón (chibi.arms dùng chung) ~6.5.
2. Mắt quá to và nét mặt ít biến hóa giữa các câu ~8.
3. Chỉ 3 cảnh; phần 4, 6, 7, 10 cùng một tiệm vàng ~7.5.
4. Phụ đề che chân/thân dưới nhân vật (y 1480) — theo chuẩn series, ghi nhận.

## Vòng 3 (23/12/2026) — sửa theo yêu cầu, xem 12 khung (rev3_0/1.png). Chưa render lại.
Đã làm: tay riêng cho bà Lan (`lan_arms`: vai-khuỷu-cổ tay, bàn tay có ngón cái + 4 ngón, cổ tay áo; 5 tư thế down/up/wide/hold/point); mắt nhỏ lại (eye_s .8); biểu cảm theo nội dung câu (`direction.mood`: hỏi -> nhướng mày, vui -> mắt cười, lo -> mày lo); 2 cảnh mới `street` (ngày) và `street_dusk` (hoàng hôn) có tiệm vàng + biển TIỆM VÀNG; phân cảnh: 1 home, 2 street, 3 home_night, 4 goldshop, 5 home_night, 6 goldshop, 7 street_dusk, 8 home, 9 home, 10 street; cử chỉ 'hold' khi nhắc giữ/hộp/bà Lan.
Điểm ước lượng: tư thế/tay 8 | mặt+biểu cảm 8.5 | đa dạng cảnh 8 | chiều sâu 8.5 | thẻ 8.5-9 | cử chỉ 8.
Còn dưới 9: bàn tay vẫn đơn giản (ngón ngắn, khó thấy khi nhỏ); cảnh street phẳng, nhân vật đè lên cửa sổ tiệm sáng (tương phản vừa phải); phụ đề che thân dưới; cử chỉ vẫn chọn theo luật, chưa theo từng ý.
Phần 1–2 đã render (build/ep31/parts/p01, p02) là BẢN CŨ, phải render lại từ đầu.

## 26/12: làm lại theo kiểu "diễn theo lời" (studio/series/sdt/story/ep31.py + ep31b.py)
- 172 cảnh cho 163 câu. Đã xem tờ ảnh tĩnh mọi cảnh (1 khung mỗi cảnh), sửa các chỗ che khuất.
- Tự chấm trên ảnh tĩnh: bám nội dung 8,5 · nhân vật 8,5 · bố cục/che khuất 8 · tay 7,5 · chuyển động chưa chấm (chưa xem phát). CHƯA đạt cổng 9/10; render theo yêu cầu người dùng để duyệt.
