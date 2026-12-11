import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Năm một nghìn bốn trăm hai mươi bảy.", "Hàng chục vạn quân viện binh của nhà Minh kéo vào nước ta, quyết cứu thành Đông Quan.", "Nhưng chỉ trong một thời gian ngắn, đạo quân ấy đã tan vỡ.", "Người đứng sau chiến thắng là Bình Định vương Lê Lợi, cùng nghĩa quân Lam Sơn.", "Đây là trận Chi Lăng, Xương Giang năm một nghìn bốn trăm hai mươi bảy.", "Từ năm một nghìn bốn trăm mười tám, Lê Lợi dựng cờ khởi nghĩa ở Lam Sơn, chống ách đô hộ của nhà Minh.", "Sau nhiều năm gian khổ, quân Lam Sơn chuyển sang phản công.", "Cuối năm một nghìn bốn trăm hai mươi sáu, quân ta thắng lớn ở Tốt Động, Chúc Động.", "Quân Minh co về thành Đông Quan, nay là Hà Nội, và bị vây hãm.", "Tướng Vương Thông chỉ còn biết trông chờ viện binh từ phương Bắc.", "Vua Minh sai Liễu Thăng dẫn đại quân qua Quảng Tây, tiến vào Lạng Sơn.", "Mộc Thạnh dẫn một đạo quân khác từ Vân Nam.", "Lê Lợi hiểu rằng, phải đánh bại viện binh trước khi chúng đến được Đông Quan.", "Ông chọn ải Chi Lăng, một thung lũng hiểm trở, nhiều đầm lầy, làm nơi chặn đánh.", "Lê Sát, Lưu Nhân Chú cùng các tướng đem quân tinh nhuệ mai phục từ trước.", "Một cánh quân do Trần Lựu chỉ huy sẽ giả thua để dụ địch vào trận.", "Liễu Thăng cho quân tiến vào Lạng Sơn, đi đến đâu cũng thấy quân ta rút chạy.", "Hắn chủ quan, càng thúc quân đuổi theo.", "Cho đến khi đại quân Minh dồn vào cánh đồng lầy trước ải Chi Lăng.", "Phục binh từ bốn phía đồng loạt đổ ra.", "Quân Minh sa lầy, hàng ngũ tan rã.", "Ngày hai mươi tháng chín âm lịch năm một nghìn bốn trăm hai mươi bảy, Liễu Thăng bị chém ở núi Mã Yên.", "Bình Ngô đại cáo của Nguyễn Trãi ghi lại:", "Ngày mười tám, trận Chi Lăng, Liễu Thăng thất thế;", "Ngày hai mươi, trận Mã Yên, Liễu Thăng cụt đầu.", "Mộc Thạnh nghe tin, hoảng sợ rút chạy.", "Quân Minh còn lại, do Thôi Tụ và Hoàng Phúc chỉ huy, tiếp tục bị vây đánh ở Xương Giang.", "Hai tướng ấy bị bắt, đạo quân viện binh tan vỡ hoàn toàn.", "Mất hết hy vọng, Vương Thông xin giảng hòa.", "Ngày mười tháng mười hai năm một nghìn bốn trăm hai mươi bảy, hội thề Đông Quan được tổ chức.", "Lê Lợi đồng ý cho quân Minh rút về nước, để chấm dứt chiến tranh.", "Năm một nghìn bốn trăm hai mươi tám, Lê Lợi lên ngôi, lập nên nhà Hậu Lê.", "Chi Lăng, Xương Giang năm một nghìn bốn trăm hai mươi bảy, trận quyết định chấm dứt ách đô hộ của nhà Minh."]
v = Vieneu()
out = []
for i, t in enumerate(LINES, 1):
    t0 = time.time()
    a = None
    for attempt in range(3):
        try:
            a = v.infer(t, voice="Hải Đăng"); break
        except Exception as e:
            print("retry", i, repr(e)[:120], flush=True)
    if a is None: out.append({"id": i, "sec": 0}); continue
    v.save(a, f"/kaggle/working/b{i:03d}.wav")
    out.append({"id": i, "sec": len(a) / 48000})
    if i % 10 == 0: print(i, "done", flush=True)
json.dump(out, open("/kaggle/working/durations.json", "w"))
print("TOTAL SEC", sum(o["sec"] for o in out))
