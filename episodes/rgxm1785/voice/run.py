import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Đầu năm một nghìn bảy trăm tám mươi lăm.", "Một đoàn thuyền chiến Xiêm đông đảo tiến trên sông Tiền, định đánh chiếm Mỹ Tho.", "Nhưng chúng không biết, một cái bẫy đã giăng sẵn hai bên bờ sông.", "Người giăng bẫy là Nguyễn Huệ, tướng của nhà Tây Sơn.", "Đây là trận Rạch Gầm, Xoài Mút năm một nghìn bảy trăm tám mươi lăm.", "Năm một nghìn bảy trăm tám mươi ba, quân Tây Sơn chiếm Gia Định, và Nguyễn Ánh phải chạy trốn.", "Ông cầu viện vua Xiêm.", "Giữa năm một nghìn bảy trăm tám mươi bốn, quân Xiêm kéo vào Gia Định, do hai tướng Chiêu Tăng và Chiêu Sương chỉ huy.", "Chúng chiếm nhiều vùng phía tây, đóng quân ở Trà Tân, gần Mỹ Tho.", "Quân Xiêm cướp bóc dân lành, khiến nhiều người dân ngả theo Tây Sơn.", "Cuối năm một nghìn bảy trăm tám mươi bốn, Tây Sơn cử Nguyễn Huệ vào Nam chỉ huy cuộc chống trả.", "Đầu năm một nghìn bảy trăm tám mươi lăm, Nguyễn Huệ đến Mỹ Tho.", "Ông không đánh thẳng vào Trà Tân, mà chọn cách dụ địch vào bẫy.", "Ông cho quân quấy phá nhỏ lẻ, và vờ xin giảng hòa để tướng Xiêm chủ quan.", "Rồi ông chọn khúc sông Tiền, từ Rạch Gầm đến Xoài Mút, làm trận địa.", "Thủy binh giấu trong hai con rạch, chờ chặn hai đầu đoàn thuyền địch.", "Pháo binh và bộ binh nấp ở hai bên bờ, và trên cù lao Thới Sơn.", "Quân Xiêm rời Trà Tân, kéo thuyền tiến về Mỹ Tho, và lọt vào trận địa.", "Lập tức, hai đội thủy binh Tây Sơn từ Rạch Gầm và Xoài Mút xông ra, chặn cả đầu lẫn đuôi đoàn thuyền địch.", "Pháo binh và bộ binh hai bờ dồn lửa bắn vào giữa đội hình.", "Đoàn thuyền Xiêm bị chia cắt, không thể tiến, cũng không thể lui.", "Gần như toàn bộ chiến thuyền Xiêm bị đánh chìm hoặc phá hủy.", "Chiêu Tăng và Chiêu Sương thoát được, cùng vài nghìn tàn quân, đi bộ qua đất Chân Lạp để về Xiêm.", "Còn Nguyễn Ánh bỏ chạy, chỉ còn vài người đi theo.", "Cuộc can thiệp của quân Xiêm bị chặn đứng, và phía nam được giữ vững cho Tây Sơn.", "Nguyễn Ánh phải trốn sang Xiêm.", "Tên tuổi Nguyễn Huệ từ đây vang khắp cả nước.", "Bốn năm sau, ông đại phá quân Thanh ở Đống Đa.", "Rạch Gầm, Xoài Mút năm một nghìn bảy trăm tám mươi lăm, trận mai phục trên sông Tiền."]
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
