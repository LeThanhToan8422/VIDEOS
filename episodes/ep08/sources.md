# Nguồn đã kiểm — Tập 08 "Bí mật đằng sau thẻ tín dụng: ngân hàng kiếm tiền từ bạn ra sao?"
(Kiểm bằng WebSearch/WebFetch ngày 2026-12-09. Mỗi mục: nguồn 1 + nguồn 2.)

## Định nghĩa và vai trò theo pháp luật Việt Nam
- Thẻ tín dụng = giao dịch trong hạn mức tín dụng đã cấp theo thỏa thuận với tổ chức phát hành; thẻ ghi nợ = trong phạm vi số tiền trên tài khoản thanh toán + hạn mức thấu chi (nếu có); tổ chức phát hành / tổ chức thanh toán / tổ chức chuyển mạch thẻ là 3 vai trò riêng:
  - Thông tư 18/2024/TT-NHNN (Điều 3; hiệu lực 01/07/2024): https://luatvietnam.vn/tai-chinh/thong-tu-18-2024-tt-nhnn-cua-ngan-hang-nha-nuoc-viet-nam-quy-dinh-ve-hoat-dong-the-ngan-hang-358546-d1.html (đọc trực tiếp)
  - Thông tư 19/2016/TT-NHNN (khoản 3 Điều 3, định nghĩa thẻ tín dụng): https://thuvienphapluat.vn/van-ban/EN/Tien-te-Ngan-hang/Circular-19-2016-TT-NHNN-bank-card-operations/316997/tieng-anh.aspx ; https://english.luatvietnam.vn/circular-no-19-2016-tt-nhnn-dated-june-30-2016-of-the-state-bank-of-vietnam-on-bank-card-operation-106375-doc1.html
- Giới hạn rút tiền mặt thẻ tín dụng: TT 18/2024 Điều 13(3) (nêu 100 triệu/tháng theo BIN, hiệu lực 01/01/2025) và có sửa đổi bởi TT 45/2025 (lsvn.vn, luatvietnam). CHƯA đối chiếu bản hiện hành -> trong kịch bản chỉ nói "có giới hạn riêng, kiểm tra quy định hiện hành", KHÔNG nêu số.

## Mô hình bốn bên / phí liên ngân hàng
- Chủ thẻ, cửa hàng, ngân hàng thanh toán (acquirer), ngân hàng phát hành (issuer), mạng lưới thẻ; phí chiết khấu = interchange + phí ngân hàng thanh toán + phí mạng lưới; ví dụ $100: issuer giữ $1,70, acquirer $0,40, network $0,10, cửa hàng nhận $97,80 (minh họa):
  - Fed Richmond Econ Brief 11-05: https://fraser.stlouisfed.org/files/docs/historical/frbrich/econbrief/frbrich_eb_11-05.pdf
  - Fed Minneapolis "The Interchange Fee Debate" (interchange chiếm 70-90% phí chiết khấu): https://minneapolisfed.org/article/2006/the-interchange-fee-debate-issues-and-economics ; SIX "four-party model": https://www.six-group.com/dam/download/banking-services/debit-and-mobile-services/en/learning-nugget/learning-nugget-vier-parteien-modell-en.pdf
- Interchange do Visa/Mastercard đặt, merchant trả, issuer dùng để bù chi phí thưởng: CFPB Consumer Credit Card Market Report 2023 https://files.consumerfinance.gov/f/documents/cfpb_consumer-credit-card-market-report_2023.pdf ; Fed Minneapolis (trên).
- Cách tính theo VND (1.000.000 -> 17.000 / 4.000 / 1.000 / 978.000) chỉ là phép chia tỉ lệ của ví dụ minh họa trên, đã nói rõ "để dễ hình dung".

## Lịch sử
- Diners Club 1950 (thẻ thanh toán đa dụng đầu tiên, trả đủ cuối tháng); BankAmericard, Bank of America, Fresno 1958, 60.000 thẻ gửi sẵn (kịch bản bỏ hạn mức $300): NerdWallet https://www.nerdwallet.com/article/credit-cards/history-credit-card ; History.com https://www.history.com/articles/when-were-credit-cards-invented ; a16z https://a16z.com/2019/09/18/history-of-the-credit-card/ . Các nguồn lệch về mốc/cách gọi -> kịch bản nói "thường được nhắc đến", "nhiều nguồn coi".

## Thời gian miễn lãi
- CFPB "What is a grace period": https://www.consumerfinance.gov/ask-cfpb/what-is-a-grace-period-en-47/ (đọc trực tiếp: định nghĩa, 21 ngày sao kê trước hạn, mất ân hạn nếu không trả đủ, rút tiền mặt tính lãi từ ngày giao dịch); Nolo https://nolo.com/legal-encyclopedia/what-credit-card-grace-period.html (CARD Act, hiệu lực 22/02/2010).
- Thời gian miễn lãi ở Việt Nam: KHÔNG tìm thấy quy định trong TT 18/2024 -> nói "do ngân hàng quy định trong hợp đồng", không nêu số ngày.
- Ví dụ lãi 5 triệu x 24% x 30/365 = 98.630 đồng (tự tính, lãi đơn theo ngày, giả định).

## Quy mô thu nhập từ lãi/phí (Mỹ)
- 2022: lãi > $105 tỷ, phí > $25 tỷ, tổng ~$130 tỷ; phí trễ hạn $14,5 tỷ: CFPB newsroom https://www.consumerfinance.gov/about-us/newsroom/cfpb-report-finds-credit-card-companies-charged-consumers-record-high-130-billion-in-interest-and-fees-in-2022 (đọc trực tiếp); CFPB report 2023 (trên).
- 2024: lãi $160 tỷ (từ $105 tỷ năm 2022), do nhiều chủ thẻ, APR và dư nợ cao hơn: Orrick https://www.orrick.com/it-IT/Insights/2026/01/Trends-and-Takeaways-from-the-2025-Credit-CARD-Act-Report (đọc trực tiếp); CFPB 2025 report (công bố 30/12/2025) https://www.consumerfinance.gov/data-research/research-reports/the-consumer-credit-card-market-2025/ (trang tóm tắt, không nêu số; PDF 404).
- Người dư nợ dài hạn chiếm phần lớn lãi/phí, người trả đủ hưởng phần lớn thưởng: CFPB newsroom 2022 (94% / 6%, 27% / 73%). Chỉ có 1 nguồn trực tiếp -> kịch bản nói định tính, không nêu %.

## Thanh toán tối thiểu
- Cách tính phổ biến: lớn hơn của (1-3% dư nợ + lãi/phí) hoặc mức sàn; luật cấm tăng dư nợ (negative amortization): Brookings https://www.brookings.edu/articles/revolving-debts-challenge-to-financial-health-and-one-way-to-help-consumers-pay-it-off ; CFPB Reg Z App. M1 https://www.consumerfinance.gov/rules-policy/regulations/1026/m1/ ; CFPB card definitions https://consumerfinance.gov/credit-cards/definitions . Kịch bản dùng quy tắc GIẢ ĐỊNH "5% dư nợ, tối thiểu 100.000 đ" và nói rõ mỗi ngân hàng khác nhau.
- Phép tính (tự viết mô phỏng Python, lãi 2%/tháng trên dư nợ đầu tháng, không chi tiêu thêm, trả cuối tháng): nợ 20.000.000: T1 lãi 400.000, trả 1.000.000, gốc 600.000, dư 19.400.000; T2 lãi 388.000, trả 970.000, gốc 582.000, dư 18.818.000. Trả tối thiểu: 102 tháng (8,5 năm), tổng lãi ≈ 12.579.580, tổng trả ≈ 32.579.580 (+62,9% so với 20 triệu). Trả cố định 2.000.000/tháng: 12 tháng (11 kỳ x 2 triệu + kỳ cuối ≈ 0,54 triệu), tổng lãi ≈ 2.540.656. Chênh lãi ≈ 10,04 triệu. Đã kiểm hai lần (mô phỏng + tính tay 2 tháng đầu).

## Thẻ ghi nợ vs tín dụng, an toàn
- Mỹ: Reg Z giới hạn trách nhiệm thẻ tín dụng tối đa $50 (lesser of $50...), FDIC nói giao dịch online/điện thoại có thể $0; Reg E thẻ ghi nợ phụ thuộc thời gian báo ($50 / $500 / không giới hạn): https://www.law.cornell.edu/cfr/text/12/1026.12 ; https://www.consumerfinance.gov/rules-policy/regulations/1026/12/ ; FDIC https://www.fdic.gov/consumers/consumer/news/october2018.html . Kịch bản chỉ nêu mốc $50 của tín dụng và nói "ở Mỹ"; không nêu chi tiết Reg E. Việt Nam: nói chung "xem điều khoản và quy định tra soát, khiếu nại" (TT 30/2016 từng có thời hạn tra soát, chưa xác nhận bản hiện hành -> không nêu).
- Lời khuyên an toàn (giữ kín OTP/CVV, bật thông báo giao dịch, báo ngay): khuyến nghị chung, không số liệu.

## Đã BỎ / làm nhẹ
- Lãi suất và phí thẻ cụ thể của ngân hàng nào (không nêu; ví dụ 24%/năm là giả định).
- Mức interchange hiện hành của Việt Nam/Mỹ (không tìm thấy nguồn chắc chắn; chỉ dùng ví dụ minh họa của Fed).
- Số ngày miễn lãi tại Việt Nam (45/55 ngày thường nghe nói) - không xác nhận được từ văn bản pháp luật.
- Hạn mức BankAmericard $300, "gần một phần mười người dùng ở nợ dai dẳng", 94%/6% (1 nguồn trực tiếp).
- Hạn mức rút tiền mặt 100 triệu/tháng (đã sửa bởi TT 45/2025, chưa đối chiếu).
- Không khuyến nghị sản phẩm/ngân hàng cụ thể.
- Video 19 theo Series.md: "SWIFT là gì? Làm thế nào tiền di chuyển giữa các quốc gia?" (teaser dùng đúng tiêu đề).
