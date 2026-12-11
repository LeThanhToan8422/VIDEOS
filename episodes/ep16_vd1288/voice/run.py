import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Đầu năm một nghìn hai trăm tám mươi tám.", "Một đoàn thuyền chở đầy lương thực của quân Nguyên Mông lặng lẽ tiến vào vùng biển Vân Đồn.", "Nhưng chúng không biết, một cái bẫy đang chờ sẵn giữa những hòn đảo.", "Người giăng bẫy là Nhân Huệ vương Trần Khánh Dư.", "Đây là trận Vân Đồn, trận đánh cắt đứt lương thực của giặc, ngay trước chiến thắng Bạch Đằng.", "Cuối năm một nghìn hai trăm tám mươi bảy, quân Nguyên Mông đánh vào nước ta lần thứ ba.", "Thoát Hoan chỉ huy đại quân, còn Ô Mã Nhi cầm quân thủy đi đường biển.", "Đoàn thuyền lương do Trương Văn Hổ chỉ huy, đi theo sau đạo thủy quân.", "Theo sử cũ, đoàn thuyền ấy chở khoảng mười bảy vạn thạch lương.", "Ngoài khơi, Trần Khánh Dư giữ vùng biển Đông Bắc.", "Ông từng bị vua cách chức, phải về Chí Linh sống bằng nghề than củi, rồi được triệu lại và giao trấn giữ Vân Đồn.", "Khi chiến thuyền của Ô Mã Nhi kéo tới, quân ta đánh không nổi và để chúng vượt qua.", "Trần Khánh Dư bị trách, ông xin hoãn vài ba ngày để lập công chuộc tội.", "Ô Mã Nhi tưởng thủy quân ta đã tan, nên bỏ lại đoàn thuyền lương phía sau để đi thẳng về Vạn Kiếp.", "Trần Khánh Dư gom tàn binh, mai phục sẵn giữa vùng đảo Vân Đồn.", "Đoàn thuyền lương nặng nề, đi chậm, lại không có chiến thuyền hộ tống.", "Đầu năm một nghìn hai trăm tám mươi tám, đoàn thuyền lương tiến vào vùng đảo Vân Đồn.", "Quân ta từ các đảo bất ngờ xông ra đánh.", "Trương Văn Hổ không có quân hộ tống, đoàn thuyền nhanh chóng tan vỡ.", "Quân ta đuổi đánh hàng chục ki-lô-mét, tới tận vùng Cửa Lục.", "Lương thực bị đánh chìm hoặc đổ xuống biển, khí giới bị thu, nhiều quân giặc bị bắt sống.", "Trương Văn Hổ chỉ kịp lên một chiếc thuyền, bỏ chạy về phương bắc.", "Từ đó, quân Nguyên thiếu lương ăn, ngày một quẫn bách.", "Thoát Hoan đóng ở Thăng Long, chờ mãi không có lương, rồi phải rút quân.", "Tháng Tư năm một nghìn hai trăm tám mươi tám, thủy quân Nguyên bị đánh tan ở Bạch Đằng.", "Vân Đồn không phải trận cuối, nhưng đã bẻ gãy đường tiếp tế của giặc.", "Một viên tướng từng bị cách chức, đã lập công chuộc tội bằng một trận phục kích.", "Vân Đồn năm một nghìn hai trăm tám mươi tám, chặn đứng đoàn thuyền lương của giặc."]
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
