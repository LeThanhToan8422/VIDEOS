import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Năm chín trăm tám mươi mốt.", "Nhà Tống đem quân sang đánh nước ta, và bị đại bại.", "Người chống giặc là Lê Hoàn, vị vua vừa lên ngôi.", "Đây không phải Bạch Đằng năm chín trăm ba mươi tám của Ngô Quyền, cũng không phải Bạch Đằng năm một nghìn hai trăm tám mươi tám của Trần Hưng Đạo.", "Đây là trận Lê Hoàn đại phá quân Tống năm chín trăm tám mươi mốt.", "Năm chín trăm sáu mươi tám, Đinh Bộ Lĩnh thống nhất đất nước, lập nên nước Đại Cồ Việt.", "Năm chín trăm bảy mươi chín, vua Đinh Tiên Hoàng bị ám hại.", "Người con nối ngôi còn nhỏ, triều đình rối ren.", "Nhà Tống thấy vậy liền tính chuyện đem quân sang.", "Năm chín trăm tám mươi, Thập đạo tướng quân Lê Hoàn được suy tôn lên ngôi, để lo việc chống giặc.", "Phía Tống, sử cũ chép tướng Hầu Nhân Bảo giữ chức chỉ huy cuộc tiến quân.", "Quân Tống chia làm hai đạo, một đạo thủy, một đạo bộ.", "Lê Hoàn đích thân cầm quân.", "Ông dựa vào chỗ hiểm của sông núi, chặn giặc cả trên sông lẫn trên bộ.", "Hai đạo quân Tống ở xa nhau, khó phối hợp, lại bị cầm chân và hao mòn dần.", "Còn quân ta chọn chỗ hiểm, dụ địch vào trận địa đã chuẩn bị sẵn.", "Đầu năm chín trăm tám mươi mốt, thủy quân Tống tiến vào cửa sông Bạch Đằng.", "Quân ta chặn đánh, giữ chân đạo thủy quân trên sông.", "Trên bộ, theo sử cũ, quân Tống tiến lên Lạng Sơn, vào vùng Chi Lăng.", "Lê Hoàn cho quân dụ địch vào chỗ hiểm, rồi phục binh đổ ra đánh.", "Hầu Nhân Bảo bị giết, còn nơi ông ngã xuống, các sách chép không giống nhau.", "Quân Tống mất chủ tướng, tan vỡ.", "Hai tướng Quách Quân Biện và Triệu Phụng Huân bị bắt sống.", "Thủy quân Tống cũng phải tháo chạy ra biển.", "Mùa xuân năm chín trăm tám mươi mốt, cuộc xâm lược của nhà Tống thất bại hoàn toàn.", "Về sau, Lê Hoàn cho trả hai tướng bị bắt, và hai nước lại giao hảo.", "Nhờ trận thắng này, nền độc lập mà nhà Đinh vừa dựng nên được giữ vững.", "Cùng một dòng Bạch Đằng, ba thời, ba người chống giặc: chín trăm ba mươi tám, chín trăm tám mươi mốt, một nghìn hai trăm tám mươi tám.", "Lê Hoàn năm chín trăm tám mươi mốt, trận đại phá quân Tống, giữ vững nền độc lập."]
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
