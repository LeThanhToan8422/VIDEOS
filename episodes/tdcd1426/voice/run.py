import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Cuối năm một nghìn bốn trăm hai mươi sáu.", "Hàng vạn quân nhà Minh kéo ra khỏi thành Đông Quan, quyết đè bẹp nghĩa quân Lam Sơn.", "Nhưng chúng không biết, một cái bẫy đã giăng sẵn.", "Người đứng sau chiến thắng là Bình Định vương Lê Lợi, cùng các tướng Lam Sơn.", "Đây là trận Tốt Động, Chúc Động năm một nghìn bốn trăm hai mươi sáu.", "Từ năm một nghìn bốn trăm mười tám, Lê Lợi dựng cờ khởi nghĩa ở Lam Sơn, chống ách đô hộ của nhà Minh.", "Đến năm một nghìn bốn trăm hai mươi sáu, nghĩa quân đã làm chủ Nghệ An và vùng đất phía nam, rồi tiến quân ra phía bắc.", "Nhà Minh sai Vương Thông làm tổng chỉ huy, đem thêm viện binh về thành Đông Quan, nay là Hà Nội.", "Hắn quyết mở một cuộc phản công lớn, đánh vào Cao Bộ, nơi quân chủ lực Lam Sơn đóng giữ.", "Nghĩa quân bắt được trinh sát của giặc, nên biết rõ ý đồ của Vương Thông.", "Các tướng Lý Triện, Đinh Lễ, Nguyễn Xí bố trí mai phục ở hai nơi: Tốt Động và Chúc Động.", "Tốt Động là cánh đồng lầy, giặc muốn đến Cao Bộ phải đi qua.", "Chúc Động nằm sát chân núi, nơi chặn đường lui của chúng về Đông Quan.", "Quân ta im lặng, chờ giặc đi vào.", "Vương Thông chia quân làm nhiều đạo, kéo ra khỏi Đông Quan, tiến về phía Cao Bộ.", "Quân Minh qua Ninh Kiều, rồi dồn vào cánh đồng lầy Tốt Động.", "Một tiếng pháo nổ vang.", "Giặc tưởng là hiệu lệnh của mình, càng thúc quân tiến nhanh.", "Khi chúng đã lọt hẳn vào trận, phục binh từ bốn phía đồng loạt xông ra.", "Quân Minh hoảng loạn, sa lầy, đội hình tan vỡ.", "Kẻ chạy về phía Chúc Động lại đâm vào ổ phục kích thứ hai, nhiều tên bị giết hoặc chết đuối.", "Vương Thông bị thương, tháo chạy về Đông Quan.", "Quân Minh mất hàng vạn người, cùng rất nhiều ngựa và khí giới.", "Cuộc phản công của Vương Thông thất bại hoàn toàn, nghĩa quân thừa thắng vây chặt thành Đông Quan.", "Trong Bình Ngô đại cáo, Nguyễn Trãi ghi lại: Ninh Kiều máu chảy thành sông, Tốt Động thây chất đầy nội.", "Để cứu Vương Thông, nhà Minh phải sai thêm viện binh sang, mở đường cho trận Chi Lăng, Xương Giang.", "Tốt Động, Chúc Động năm một nghìn bốn trăm hai mươi sáu, giăng bẫy giữa đồng lầy, bẻ gãy cuộc phản công của quân Minh."]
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
