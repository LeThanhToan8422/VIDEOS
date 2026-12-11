# Nguồn đã kiểm — Tập 16 (video 26) "Vì sao lương tăng nhưng nhiều người vẫn cảm thấy nghèo hơn?"
Tất cả số liệu là Tổng cục Thống kê/Cục Thống kê (nso.gov.vn), đối chiếu chéo với báo kinh tế. Lời thoại luôn nêu năm số liệu và làm tròn.

## CPI bình quân
- CPI bình quân 2023 tăng 3,25% (NSO Niên giám 2023 / thông cáo; Dân Trí "Thu nhập bình quân đầu người năm 2023" dantri; Vietstock bản Niên giám). Lời thoại: "khoảng ba phẩy hai phần trăm".
- CPI bình quân 2024 tăng 3,63%, lạm phát cơ bản 2,71% (suckhoedoisong.vn; cafef.vn; vietstock.vn; vneconomy.vn; NSO "Thông cáo báo chí về tình hình giá tháng 12, quý IV và năm 2024"). Một bài baochinhphu ghi tiêu đề 3,66% nhưng nội dung 3,63% (lỗi đánh máy) → dùng 3,63 làm tròn "khoảng ba phẩy sáu".
## CPI theo nhóm, bình quân 2024 so 2023
- Ăn uống & dịch vụ ăn uống +4,03%; nhà ở, điện nước, chất đốt, VLXD +5,2%; giáo dục +5,37%; thuốc & dịch vụ y tế +7,16%; giao thông +0,76%; bưu chính viễn thông -1,02% (suckhoedoisong.vn; mekongasean.vn; cafef.vn; vietstock.vn; NSO). Lưu ý: một số báo ghi giao thông 0,57% → lời thoại chỉ nói "chưa đến một phần trăm"; bưu chính -1,02% nói "giảm khoảng một phần trăm".
## Thu nhập (Khảo sát mức sống dân cư)
- 2023: thu nhập bình quân 1 người/tháng 4,96 triệu, +6,2% (NSO thông cáo KSMS 2023; Dân Trí; RFA).
- 2024: 5,4 triệu, +9,1% giá hiện hành (NSO thông cáo KSMS 2024; Vietstock; plo.vn). VietnamPlus/họp báo ghi 8,8% → lời thoại nói "khoảng chín phần trăm" (hedge). Thành thị 6,9 triệu, nông thôn 4,5 triệu; nhóm 20% cao nhất 11,8 triệu, gấp 7,4 lần nhóm thấp nhất (1,6 triệu) (NSO; tapchikinhtetaichinh.vn; vietnamplus).
- Chi giáo dục bình quân người đi học 2024 khoảng 9,5 triệu, +36,3% so 2022; chi y tế bình quân người có khám chữa bệnh hơn 3,5 triệu, +41,9% so 2022 (NSO; tapchikinhtetaichinh.vn). Bộ Tài chính nêu 9,6 triệu → lời thoại nói "chín đến mười triệu", "hơn một phần ba", "hơn bốn mươi phần trăm", kèm cảnh báo là giá hiện hành, so 2 năm, gồm cả tăng sử dụng dịch vụ.
## Lương tối thiểu vùng
- Nghị định 74/2024/NĐ-CP hiệu lực 1/7/2024, tăng bình quân khoảng 6% (vietnamplus.vn; hhtp.gov.vn; tuoitre.vn; anninhthudo.vn). Chưa đọc nguyên văn nghị định trên cổng Chính phủ → lời thoại chỉ nói "tăng bình quân khoảng sáu phần trăm", không nêu số điều khoản.
## CPI và giá nhà
- CPI nhóm nhà ở theo dõi tiền thuê, điện, nước, chất đốt, VLXD; giá mua bán nhà thường không tính trực tiếp (NSO các báo cáo CPI; vfs.com.vn; một blog phân tích). MỨC NGUỒN YẾU: chưa đọc phương pháp luận NSO, NSO có nhắc "tiền thuê nhà ước tính cho nhà tự sở hữu" → lời thoại dùng "thường không được tính trực tiếp".
## Phần tâm lý
- So sánh xã hội, nâng chuẩn chi tiêu (lifestyle inflation): mô tả định tính, không số liệu, không nêu tên nghiên cứu.
## Ví dụ giả định (tự tính, đã kiểm lại bằng Python)
- Chi 22 triệu/tháng: ăn 9, nhà 6, học 2, y tế 1, khác 4; dư 3 (thu nhập 25). Áp mức tăng nhóm 2024 (4,03%; 5,2%; 5,37%; 7,16%; khác theo giao thông 0,76%): 9,363 + 6,312 + 2,107 + 1,072 + 4,030 = 22,884 triệu → giỏ hàng riêng +4,02% (so CPI 3,63%).
- Lương +3% = 25,75 triệu (+0,75); chi +0,884; dư 2,866 (giảm ~134 nghìn). Lương +4% = 26,0 → dư 3,116.
- Căn hộ 3 tỷ, thu nhập 300 triệu/năm = 10 năm thu nhập; giá +10%/năm 5 năm = 4,83 tỷ; thu nhập +6%/năm 5 năm = 401 triệu/năm; tỷ lệ 12,03 năm. Dư 3 triệu/tháng = 36 triệu/năm → 3 tỷ/36 triệu = 83,3 năm. Toàn bộ GIẢ ĐỊNH, ghi rõ trong lời thoại, không phải lời khuyên mua/bán.
## Bỏ
- Giá nhà thực tế Hà Nội/TP.HCM và tỷ lệ giá nhà/thu nhập (nguồn không thống nhất, không chính thống); trung vị thu nhập; so sánh quốc tế; tỷ lệ chi ăn uống trong tổng chi (chỉ nguồn đơn); nhận định chính trị.
## Teaser
- Video 27 (Series.md): "Thuế Được Thu Và Sử Dụng Như Thế Nào?".
