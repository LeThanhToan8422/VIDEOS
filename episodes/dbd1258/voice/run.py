import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Năm một nghìn hai trăm năm mươi tám.", "Quân Mông Cổ từ phương bắc tràn vào Đại Việt, và tiến vào kinh thành Thăng Long.", "Nhưng vua tôi nhà Trần không chịu khuất phục.", "Người cầm quân là vua Trần Thái Tông.", "Đây là cuộc kháng chiến đầu tiên của nhà Trần trước quân Mông Cổ.", "Và đây là trận Đông Bộ Đầu năm một nghìn hai trăm năm mươi tám, trận phản công khép lại cuộc kháng chiến đầu tiên chống quân Mông Cổ.", "Mùa thu năm một nghìn hai trăm năm mươi bảy, tướng Mông Cổ Ngột Lương Hợp Thai cho sứ sang đòi mượn đường để đánh nhà Tống.", "Vua Trần Thái Tông không đồng ý, và cho giam các sứ giả.", "Sau đó, quân Mông Cổ vượt biên giới, tiến vào nước ta.", "Giữa tháng một năm một nghìn hai trăm năm mươi tám, quân Trần chặn giặc ở Bình Lệ Nguyên, do chính nhà vua chỉ huy.", "Nhưng quân giặc mạnh, quân Trần không giữ được tuyến phòng thủ.", "Triều đình rút khỏi Thăng Long để bảo toàn lực lượng.", "Theo sử cũ, trong lúc nguy nan ấy, Thái sư Trần Thủ Độ tâu với vua rằng, đầu thần chưa rơi xuống đất, xin bệ hạ đừng lo.", "Quân Mông Cổ vào Thăng Long, chỉ thấy một kinh thành vắng người, không có lương thực.", "Trong ngục, chúng gặp lại các sứ giả của mình, và một người trong số đó đã chết.", "Đó là kế vườn không nhà trống của nhà Trần.", "Giặc ở đất lạ, thiếu lương thực, ngày một mệt mỏi.", "Vua tôi nhà Trần kiên nhẫn chờ đúng thời cơ để phản công.", "Quân Mông Cổ chỉ giữ được Thăng Long khoảng chín ngày.", "Cuối tháng một năm một nghìn hai trăm năm mươi tám, trong đêm, quân Trần đánh vào nơi giặc đóng quân ở bến Đông Bộ Đầu, bên sông Hồng.", "Cuộc tập kích bất ngờ, đánh thẳng vào đại bản doanh của giặc, khi chúng còn đang thiếu ăn và mệt mỏi.", "Quân Mông Cổ thua trận, phải mở đường máu để rút chạy khỏi Thăng Long.", "Quân Trần tiến vào kinh thành, giành lại Thăng Long.", "Giặc tháo chạy về phía bắc, qua vùng Bạch Hạc.", "Thăng Long được giải phóng, cuộc kháng chiến chống Mông Cổ lần thứ nhất kết thúc.", "Nhà Trần thắng nhờ biết lui đúng lúc để giữ lực lượng, rồi phản công khi giặc đã suy yếu.", "Gần ba mươi năm sau, quân Nguyên Mông còn trở lại hai lần nữa, và nhà Trần lại dùng đúng cách ấy.", "Đông Bộ Đầu năm một nghìn hai trăm năm mươi tám, lui để giữ sức, đánh để giành lại kinh thành."]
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
