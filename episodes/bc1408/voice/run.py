import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Cuối năm một nghìn bốn trăm linh tám.", "Nhà Hồ đã sụp đổ, quân Minh đang chiếm đóng nước ta.", "Nhưng ở vùng Ninh Bình, một ngọn cờ khôi phục nhà Trần đã dựng lên.", "Giản Định Đế cùng tướng Đặng Tất đánh bại quân Minh ngay trên sông.", "Đây là trận Bô Cô năm một nghìn bốn trăm linh tám.", "Sau khi nhà Hồ sụp đổ, nhà Minh đặt ách cai trị khắp nước ta.", "Giản Định Đế, tức Trần Ngỗi, nhân danh nhà Trần, dấy binh chống Minh.", "Tướng Đặng Tất cầm quân ra trận, nhiều nghĩa sĩ nghe tin kéo về theo.", "Quân Hậu Trần tiến ra phía bắc, hướng về thành Đông Quan, nơi quân Minh đóng giữ.", "Biết tin, nhà Minh vội cử Kiềm quốc công Mộc Thạnh, từ Vân Nam đem quân sang tiếp viện.", "Mộc Thạnh hợp với tướng Lữ Nghị ở bến Bô Cô, nay thuộc Nam Định.", "Quân Hậu Trần không né tránh, mà đón đánh ngay tại bến sông này.", "Hai bên đều chia quân thủy và quân bộ, giữ thế đối đầu trên sông.", "Một trận đánh lớn sắp nổ ra.", "Giản Định Đế đích thân cầm dùi, thúc trống cho quân xông lên.", "Đặng Tất chỉ huy quân tiến công, trận đánh kéo dài từ sáng đến chiều.", "Tiếng trống nổi lên, quân Hậu Trần dồn dập xông tới.", "Quân Minh bị đánh tan, nhiều tướng bị diệt, trong đó có Lữ Nghị.", "Mộc Thạnh bỏ chạy vào thành Cổ Lộng.", "Viện binh Minh phải kéo đến đón ông ta về Đông Quan.", "Bô Cô là một thắng lợi lớn của nhà Hậu Trần.", "Nhưng sau trận, vua muốn đánh ngay Đông Quan, còn Đặng Tất muốn diệt hết tàn quân trước.", "Vua tôi bàn mãi không quyết, và cơ hội đã trôi qua.", "Đầu năm một nghìn bốn trăm linh chín, Giản Định Đế nghe lời gièm pha, giết Đặng Tất và Nguyễn Cảnh Chân.", "Đặng Dung và Nguyễn Cảnh Dị, con của hai ông, bất bình bỏ đi, rồi lập Trần Quý Khoáng làm vua, tức Trùng Quang Đế.", "Từ đó, nhà Hậu Trần mất đi hai viên tướng giỏi, và suy yếu dần.", "Chiến thắng Bô Cô cho thấy sức mạnh của sự đồng lòng, và cái giá của sự chia rẽ.", "Bô Cô, năm một nghìn bốn trăm linh tám, trận thắng lớn của quân Hậu Trần."]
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
