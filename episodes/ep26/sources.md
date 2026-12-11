# Nguồn đã kiểm — Video 36 (ep26) "Vì sao đồng USD trở thành đồng tiền quyền lực nhất thế giới?"
(Ví dụ anh Khoa, hợp đồng 100.000 USD, đô la +3% => 3.000 USD: giả định, đã tính.)
- Hội nghị Bretton Woods 07/1944, 44 quốc gia, lập IMF và Ngân hàng Thế giới: history.state.gov (Milestones "Bretton Woods-GATT 1941-1947") + Fed History "Creation of the Bretton Woods System". Nguồn 3: Quỹ Tiền tệ/WGC/St. Louis Fed (kết quả tìm kiếm khớp).
- Đô la gắn vàng 35 USD/ounce; tiền khác cố định nhưng điều chỉnh được, biên độ 1%: Fed History (Creation of the Bretton Woods System) + St. Louis Fed (kết quả tìm kiếm). Biên độ 1% chỉ qua tóm tắt tìm kiếm.
- 15/08/1971 Nixon ngừng đổi đô la ra vàng cho ngân hàng trung ương nước ngoài, thuế phụ thu 10% hàng nhập, đóng băng giá/lương 90 ngày: history.state.gov "Nixon and the End of the Bretton Woods System" + Fed History "Nixon Ends Convertibility...". Hệ thống tỷ giá cố định thử lại 12/1971 (Smithsonian) — không dùng trong script.
- Đô la ở một bên của 88% giao dịch ngoại hối, tháng 4/2022: BIS press release 27/10/2022 + BIS Triennial Survey (rpfx22_fx) + Marketscreener. Lưu ý: BIS Quarterly Review 12/2022 nói "khoảng 90%" (làm tròn); tổng các tiền = 200%.
- Dự trữ ngoại hối: đô la ~57% (IMF COFER): Q2/2025 56,32% (số thô) hoặc 57,08% (số mới); Q3/2025 56,92-56,93%; Q4/2025 56,77% hoặc 56,42% tùy bản công bố; Q1/2026 57,13%. Script chỉ nói "khoảng 57% năm 2025". IMF đổi phương pháp từ Q3/2025 (ước tính phần chưa phân bổ ~7%) nên số cũ/mới không so trực tiếp.
- 71% (1999) -> 59% (giữa 2023)/58% (cuối 2022): IMF blog 05/05/2021 (71 -> 59), Frankel (PIIE/Harvard). Script: "từ khoảng 71% năm 1999 xuống khoảng 57% đến 59% những năm gần đây" (hai thang đo khác phương pháp, nên dùng "khoảng"). "Phần lớn chuyển sang nhiều tiền nhỏ hơn" theo IMF WP/22/58 (Arslanalp, Eichengreen, Simpson-Bell) — chỉ đọc qua tóm tắt tìm kiếm.
- Đô la ~40% hóa đơn xuất khẩu; USD + euro >80%; nhân dân tệ <2%: ECB Economic Bulletin/IRE 06/2025 (qua tóm tắt tìm kiếm); IMF WP/25/178 (09/2025, Boz, Brüggen, Casas, Georgiadis, Gopinath, Mehl) xác nhận cơ cấu khá ổn định, nhưng con số chính xác không đọc được từ trang. Dùng "theo một số ước tính".
- Mô hình đồng tiền thống trị: Gopinath, Boz, Casas, Díez, Gourinchas, Plagborg-Møller (AER 2020; NBER w22943): phần đô la trong hóa đơn lớn gấp ~4,7 lần phần nhập khẩu thế giới của Mỹ (không dùng số này trong script).
- Mỹ ~26% GDP thế giới (danh nghĩa, 2024): statisticstimes (25,9%) + Voronoi/Visual Capitalist (~26%); World Bank-based có nơi 27,5% -> "khoảng 26%", "theo đô la hiện hành".
- Đường hoán đổi Fed: đỉnh >580 tỷ USD tháng 12/2008 (~25% tổng tài sản Fed): Brookings/Yale newbagehot/Fed; 2020 đỉnh 449 tỷ USD tuần 27/05/2020: CFR/NBER/Fed (qua tóm tắt tìm kiếm). "Người cho vay cuối cùng toàn cầu": cách gọi của nhiều nhà kinh tế (Brookings, Yale).
- "Đặc quyền quá mức" (exorbitant privilege): Giscard d'Estaing, Bộ trưởng Tài chính Pháp, 1965 — Eichengreen (2011), Banque de France, Wikipedia; hay bị gán nhầm cho de Gaulle. "Nghĩa vụ quá mức" (Gourinchas–Rey 2022): Banque de France.
- Nghịch lý Triffin (Robert Triffin, cuối thập niên 1950): kiến thức kinh tế sử phổ thông (Fed History/EBSCO), chưa trích nguồn riêng.

## Điểm yếu cần kiểm lại trước khi đăng
1. Số 57% dự trữ: các bản COFER lệch nhau (56,4-57,1%) và đổi phương pháp 2025 — kiểm lại dataset IMF COFER mới nhất.
2. ~40% hóa đơn xuất khẩu và ">80% / <2%": chỉ qua tóm tắt ECB, chưa đọc nguyên văn IMF WP/25/178 -> đang nói "theo một số ước tính".
3. 71% (1999) -> 57-59%: hai thang đo khác nhau (số đã phân bổ cũ vs mới); đang dùng khoảng.
4. 26% GDP Mỹ: lệch theo nguồn mẫu số (25,9-27,5%).
5. Đường hoán đổi 449 tỷ USD (2020): một số nguồn thứ cấp; Fed 2008 580 tỷ (chính xác theo từng nguồn khác nhau).
6. Các câu định tính KHÔNG có số liệu/nguồn riêng: Mỹ nắm phần lớn vàng tiền tệ năm 1944 (kiến thức sử học, chưa trích), "hỗn loạn tiền tệ làm thương mại co lại" thập niên 1930, dầu mỏ chủ yếu định giá bằng đô la, thị trường trái phiếu Mỹ "rất lớn" (không nêu số vì các nguồn lệch theo định nghĩa nợ), nhân dân tệ chưa tự do chuyển đổi, euro thiếu thị trường trái phiếu chung, bảng Anh mất vị thế, đô la mạnh làm xuất khẩu Mỹ khó cạnh tranh.
7. Biên độ 1% và "44 quốc gia" ổn định giữa nguồn; một số nguồn nói 730 đại biểu (không dùng).
## Bỏ / né
Giá/tỷ giá/lãi suất hiện tại; phần đô la trong thanh toán SWIFT; quy mô thị trường trái phiếu kho bạc Mỹ; tỷ trọng đô la trong nợ quốc tế; "petrodollar 1974" (một nguồn); mọi dự báo về BRICS (để dành tập 27).
