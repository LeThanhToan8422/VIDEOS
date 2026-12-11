import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Cuối năm một nghìn không trăm bảy mươi lăm.", "Một đạo quân của nhà Lý bất ngờ vượt biên giới, tiến vào đất Tống.", "Họ không chờ giặc đến, mà đánh vào nơi giặc đang chuẩn bị xâm lược.", "Người cầm quân là Thái úy Lý Thường Kiệt.", "Đây là cuộc tiến công Ung Châu, năm một nghìn không trăm bảy mươi lăm đến một nghìn không trăm bảy mươi sáu.", "Vua Lý Nhân Tông còn nhỏ tuổi, Thái úy Lý Thường Kiệt cùng triều đình gánh vác việc nước.", "Ở phương Bắc, nhà Tống tập trung quân ở vùng biên giới, chuẩn bị đánh Đại Việt.", "Lý Thường Kiệt chủ trương tiên phát chế nhân: ra tay trước để chặn thế giặc.", "Ông chia quân làm hai đạo.", "Tông Đản, thủ lĩnh người Nùng, dẫn quân bộ tiến từ biên giới.", "Còn ông cầm quân thủy, đi đường biển.", "Quân bộ đánh chiếm các trại biên giới, kéo quân Tống về phía tây.", "Cùng lúc, thủy quân vượt biển, đổ vào các châu ven biển.", "Mục tiêu cuối cùng là Ung Châu, nay là thành phố Nam Ninh, nơi nhà Tống tập trung quân.", "Cách đánh rất rõ: vây thành, diệt viện binh.", "Cuối năm một nghìn không trăm bảy mươi lăm, quân ta hạ châu Khâm.", "Đầu năm một nghìn không trăm bảy mươi sáu, hạ tiếp châu Liêm.", "Hai đạo quân hội lại, vây thành Ung Châu.", "Tri châu Tô Giám, với chưa đầy ba nghìn quân, quyết giữ thành.", "Quân Tống cử Trương Thủ Tiết đem viện binh đến cứu.", "Nhưng ở ải Côn Lôn, viện binh bị đánh tan, Trương Thủ Tiết bị chém.", "Thành cố thủ hơn bốn mươi ngày.", "Quân Tống dùng lửa chặn quân ta leo thành.", "Quân ta đổ từng bao đất, chất dần thành dốc sát chân tường, rồi tràn lên mặt thành.", "Thành vỡ. Tô Giám không chịu hàng, ông để người thân chết trước, rồi tự thiêu.", "Quân ta phá thành lũy, kho tàng, lấp sông chặn đường viện binh, rồi chủ động rút về nước.", "Kế hoạch xâm lược của nhà Tống bị đảo lộn.", "Với Lý Thường Kiệt, đây là đòn đánh để tự vệ, không phải để chiếm đất.", "Nhưng cuộc chiến cũng để lại nhiều mất mát, cả với dân thường.", "Sang năm một nghìn không trăm bảy mươi bảy, đại quân Tống báo thù, và bị chặn lại ở sông Như Nguyệt.", "Ung Châu năm một nghìn không trăm bảy mươi lăm, đánh trước để chặn giặc."]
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
