import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Tết Kỷ Dậu, năm một nghìn bảy trăm tám mươi chín.", "Quân Thanh đang nghỉ ngơi ăn Tết ở Thăng Long, thì quân Tây Sơn bất ngờ ập đến.", "Chỉ trong vài ngày, đạo quân của Tôn Sĩ Nghị tan vỡ.", "Người cầm quân là Quang Trung, tức Nguyễn Huệ.", "Đây là trận Ngọc Hồi, Đống Đa năm một nghìn bảy trăm tám mươi chín.", "Cuối năm một nghìn bảy trăm tám mươi tám, theo lời cầu viện của triều Lê, quân Thanh do Tôn Sĩ Nghị chỉ huy kéo vào nước ta, và chiếm Thăng Long.", "Vua Lê Chiêu Thống được đưa trở lại ngôi vua.", "Quân Tây Sơn lui về giữ phòng tuyến Tam Điệp.", "Nguyễn Huệ lên ngôi hoàng đế, lấy hiệu Quang Trung, rồi dẫn quân ra bắc.", "Còn Tôn Sĩ Nghị thắng dễ dàng, nên rất chủ quan.", "Từ Tam Điệp, Quang Trung quyết định tiến quân thần tốc, đánh vào lúc quân Thanh lơi lỏng nhất, đúng dịp Tết.", "Theo sách, ông hẹn ba quân sẽ vào Thăng Long ăn Tết vào mồng bảy.", "Quân Tây Sơn chia thành nhiều đạo, tiến nhanh để địch không kịp trở tay.", "Mũi chủ lực có voi chiến, cùng quân cầm mộc che đạn.", "Đêm Giao thừa, quân Tây Sơn rời Tam Điệp, tiến ra bắc.", "Đêm mồng ba Tết, họ vây chặt đồn Hà Hồi, rồi kêu gọi quân Thanh ra hàng.", "Quân giữ đồn không kịp trở tay, đầu hàng gần như không đánh.", "Sáng mồng năm Tết, tức ngày ba mươi tháng một năm một nghìn bảy trăm tám mươi chín, quân Tây Sơn tiến sát đồn Ngọc Hồi.", "Theo sử cũ, họ dùng mộc phủ rơm ướt che đạn, voi chiến xông lên, ngựa quân Thanh hoảng sợ lùi lại.", "Quang Trung cưỡi voi, đích thân đốc chiến.", "Đồn Ngọc Hồi bị phá.", "Các đồn quanh Thăng Long, trong đó có Đống Đa, lần lượt tan vỡ.", "Tôn Sĩ Nghị bỏ chạy về phía bắc.", "Ngay trong ngày hôm đó, Quang Trung tiến vào Thăng Long.", "Quân Thanh bị đánh bật khỏi Thăng Long, vua Lê Chiêu Thống chạy sang Trung Quốc.", "Cuộc tiến quân chỉ kéo dài từ đêm Giao thừa đến mồng năm Tết.", "Âm mưu đưa nhà Lê trở lại ngôi vua đã thất bại.", "Đến nay, mỗi dịp mồng năm Tết, người ta vẫn mở hội ở gò Đống Đa để tưởng nhớ chiến thắng ấy.", "Ngọc Hồi, Đống Đa năm một nghìn bảy trăm tám mươi chín, mùa xuân đại phá quân Thanh."]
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
