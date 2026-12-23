# SAU ĐỒNG TIỀN — Rubric duyệt hình (cổng 9/10)

Tham khảo `D:\Projects\VIDEOS_2D_3D\series\tay_du_ky\docs\DESIGN_RULES.md`, bỏ phần hài/khổ ngang. Áp dụng cho khung dọc 1080x1920, video giải thích tài chính.

## 0. Vai trò
Claude làm hai vai tách bạch: người thiết kế và người review độc lập, khó tính. **Mọi hạng mục >= 9/10 mới được render dài / báo "đạt".** Dưới 9 = sửa rồi review lại. Không làm tròn lên.
- Lỗi NGHIÊM TRỌNG = trượt dù điểm khác cao: nhân vật chìm vào nền, sai chữ/dấu/số liệu trên thẻ, cháy sáng, cắt xén mặt, thẻ che mặt nhân vật hoặc phụ đề, lỗi vẽ rõ.
- Phải **thấy ảnh thật** (Read) trước khi chấm, ở 3 mức: (a) toàn khung, (b) crop 100% mặt/tay/thẻ/phụ đề, (c) ghép nhân vật + thẻ + phụ đề ở kích thước video, tại ít nhất 1 khung mỗi PHẦN.
- Ghi từng vòng vào `episodes/<ep>/REVIEW_LOG.md`: điểm, lỗi (kèm vị trí/giây), việc sửa. Báo người dùng điểm thật. Điểm của người dùng là cuối cùng.
- Thang: 10 không tìm ra lỗi; 9 chỉ lỗi cực nhỏ, người xem không nhận ra; 8 người tinh ý thấy; <=7 lỗi rõ.

## 1. Nhân vật (chấm từng mục)
1. Nhận dạng và silhouette khác các nhân vật khác của series.
2. Giải phẫu/tư thế: tay có khuỷu + bàn tay có ngón (không chỉ hình tròn), nghiêng thân/đầu nhẹ, không đứng thẳng đối xứng cứng đơ.
3. Mặt/biểu cảm: đủ viseme (đóng, a, o, e, u/m) + chớp mắt; nét mặt khớp ý câu (lo, ngạc nhiên, vui), không lặp một nét cả phần.
4. Trang phục/phụ kiện đúng nhân vật (bà Lan: búi tóc bạc, áo bà ba, khăn vàng...).
5. Chất lượng render: viền, bóng, specular, không răng cưa.
6. Nhất quán qua các biểu cảm/tư thế.
7. Hòa cảnh: rim light theo nguồn sáng chính, bóng đổ cùng hướng, tương phản giá trị với nền ngay sau lưng (không nâu trên nâu), cỡ nhân vật đủ lớn (R≈150–190 ở cảnh trung).
## 2. Bối cảnh
1. Bố cục + vùng diễn: nhân vật không đè biển hiệu/chữ; chừa vùng trên (y 170–700) cho thẻ số liệu và vùng y 1480–1640 cho phụ đề.
2. Chiều sâu: xa (nhòe) / trung / sàn / đồ vật có bóng tiếp xúc / **tiền cảnh mờ làm khung** / bụi hoặc tia sáng.
3. Ánh sáng và màu: có nguồn sáng chính, tương phản ấm/lạnh, không cháy (<2% pixel >97% ngoài nguồn sáng), không đen bệt.
4. Chi tiết/chất liệu: vân gỗ, gạch, vải; mặt phẳng trơn một màu = lỗi.
5. Tương phản với nhân vật. 6. Kỹ thuật: chữ đúng dấu, không banding. 7. Chi tiết kể chuyện của cảnh. 8. Tách lớp để parallax.
## 3. Thẻ số liệu (chart/stat cards) — riêng cho series này
1. Số liệu khớp kịch bản và `sources.md` (đúng đơn vị, đúng năm; mục "CHƯA kiểm" phải ghi rõ "ước tính/khoảng" trên thẻ).
2. Đọc được trong 2 giây: chữ chính >= 100px, phụ >= 40px, tương phản cao, không quá 3 dòng phụ.
3. Xuất hiện đúng lúc: vào trước câu nói số ~0,3 s, ra sau khi nói xong; không chồng hai thẻ.
4. Không che mặt nhân vật hay phụ đề; không lộ nền xuyên qua.
5. Kiểu thẻ hợp dữ liệu (so sánh -> bars; đổi giá -> drop; một con số -> stat; ý rời -> list); thanh bars tỉ lệ đúng.
## 4. Dựng / clip
Nhịp (không im lặng quá 0,6 s giữa câu, trừ chủ ý), phụ đề khớp từng từ, cử chỉ theo ý câu (không xoay vòng máy móc), camera zoom mượt không giật, đổi cảnh có lý do (đổi chủ đề thì đổi cảnh), không lỗi hình. Cùng cổng 9/10.
## 5. Quy trình
Thiết kế -> render still -> review 3 mức -> ghi REVIEW_LOG -> sửa -> review lại phần bị ảnh hưởng -> chỉ khi đạt 9/10 mới render dài. Trước khi treo máy render: thử 1 khung ở MỖI phần.
