import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Năm một nghìn chín trăm năm mươi bốn.", "Giữa lòng chảo Mường Thanh, vùng Tây Bắc nước ta, quân Pháp lập một tập đoàn cứ điểm kiên cố.", "Người chỉ huy phía Pháp là Christian de Castries.", "Người chỉ huy chiến dịch của Việt Nam là Đại tướng Võ Nguyên Giáp.", "Đây là trận Điện Biên Phủ, kéo dài năm mươi sáu ngày đêm, từ mười ba tháng ba đến bảy tháng năm năm một nghìn chín trăm năm mươi bốn.", "Lòng chảo Điện Biên Phủ nằm giữa núi rừng, xung quanh là những ngọn đồi cao.", "Quân Pháp đóng trong các cứ điểm dày đặc, có sân bay để tiếp tế bằng đường không.", "Ban đầu, ta định đánh nhanh, thắng nhanh, và dự kiến nổ súng vào cuối tháng một.", "Nhưng ngày hai mươi sáu tháng một năm một nghìn chín trăm năm mươi bốn, Đại tướng Võ Nguyên Giáp quyết định hoãn cuộc tiến công.", "Ông thấy đánh nhanh chưa chắc thắng, vì đây là một cứ điểm rất mạnh, trên địa hình trống trải.", "Phương châm mới là đánh chắc, tiến chắc.", "Pháo được kéo ra khỏi trận địa, rồi đặt lại trên những sườn núi, trong các hầm pháo kín.", "Bộ đội kéo từng khẩu pháo bằng sức người, vượt núi, qua suối, trên những con đường mới mở.", "Nhờ vậy, trận địa pháo được giấu kín, ngay trên các sườn núi nhìn xuống lòng chảo.", "Ngày mười ba tháng ba, chiều tối, pháo binh ta nổ súng, mở màn chiến dịch bằng trận đánh cứ điểm Him Lam.", "Ngày hôm sau, ta tiếp tục tiến công cụm cứ điểm Độc Lập.", "Ngày ba mươi tháng ba, đợt tiến công thứ hai bắt đầu vào các cứ điểm trên những ngọn đồi bao quanh trung tâm.", "Sau đó, bộ đội đào hào, siết dần vòng vây, để lực lượng Pháp ngày một bị thu hẹp.", "Từ ngày một tháng năm, đợt tiến công thứ ba mở ra.", "Chiều ngày bảy tháng năm, quân ta tiến vào hầm chỉ huy của Pháp ở Mường Thanh, và quân Pháp ở Điện Biên Phủ đầu hàng.", "Chiến dịch Điện Biên Phủ kết thúc thắng lợi sau năm mươi sáu ngày đêm.", "Hôm sau, ngày tám tháng năm, Hội nghị Giơ-ne-vơ về Đông Dương bắt đầu họp.", "Điện Biên Phủ trở thành trận đánh quyết định của cuộc kháng chiến chống thực dân Pháp.", "Thắng lợi ấy đến từ một quyết định khó: biết dừng lại, để đánh chắc, tiến chắc.", "Điện Biên Phủ năm một nghìn chín trăm năm mươi bốn, chắc thắng mới đánh."]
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
