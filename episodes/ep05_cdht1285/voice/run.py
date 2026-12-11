import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Năm một nghìn hai trăm tám mươi lăm.", "Quân Nguyên Mông ồ ạt tràn vào nước ta lần thứ hai, và chiếm được kinh thành Thăng Long.", "Nhưng chỉ vài tháng sau, quân Trần đã phản công, giành lại kinh thành.", "Người cầm quân là Hưng Đạo Vương Trần Quốc Tuấn, cùng các tướng nhà Trần.", "Đây là trận Chương Dương, Hàm Tử năm một nghìn hai trăm tám mươi lăm.", "Cuối năm một nghìn hai trăm tám mươi bốn, Trấn Nam vương Thoát Hoan dẫn đại quân Nguyên từ phía bắc tiến vào Đại Việt.", "Cùng lúc, tướng Toa Đô từ Chiêm Thành đánh ra từ phía nam, định hợp quân với Thoát Hoan.", "Quân Trần chủ động rút lui để bảo toàn lực lượng.", "Đầu năm một nghìn hai trăm tám mươi lăm, quân Nguyên vào Thăng Long, chỉ thấy một kinh thành trống rỗng.", "Nhưng vua tôi nhà Trần chưa hề chịu thua.", "Quân Nguyên ở xa hậu phương, lương thực thiếu thốn, lại không quen khí hậu nóng ẩm.", "Đó là cơ hội của quân Trần.", "Theo kế của Hưng Đạo Vương, quân ta đánh vào hai hướng của giặc, không để chúng hợp lại.", "Ở phía nam, Trần Nhật Duật cùng Trần Quốc Toản, Nguyễn Khoái chặn đánh đạo quân của Toa Đô.", "Ở phía bắc, Trần Quang Khải chỉ huy quân chủ lực, chuẩn bị đánh thẳng vào quân Nguyên quanh Thăng Long.", "Tại Hàm Tử, quân ta đánh bại đạo quân của Toa Đô.", "Toa Đô buộc phải rút lui.", "Sang mùa hè năm một nghìn hai trăm tám mươi lăm, quân Trần đánh vào bến Chương Dương, trên sông Hồng.", "Thủy quân và bộ binh tấn công dồn dập, quân Nguyên tan vỡ.", "Toa Đô tử trận trong cuộc truy kích.", "Quân Trần tiến thẳng về Thăng Long, giành lại kinh thành.", "Thoát Hoan phải bỏ thành, rút sang bờ bắc sông Hồng.", "Chiến thắng này, tương truyền, khiến Trần Quang Khải viết hai câu thơ:", "Chương Dương cướp giáo giặc,", "Hàm Tử bắt quân thù.", "Thăng Long được giải phóng, đạo quân Nguyên tháo chạy về nước.", "Hai trận Chương Dương, Hàm Tử đã đảo ngược cục diện cuộc chiến.", "Nó cũng chứng tỏ sức mạnh của tinh thần đoàn kết, từ vua tôi đến toàn dân.", "Ba năm sau, quân Nguyên trở lại, và thất bại ở Bạch Đằng năm một nghìn hai trăm tám mươi tám.", "Chương Dương, Hàm Tử năm một nghìn hai trăm tám mươi lăm, trận phản công giành lại kinh thành."]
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
