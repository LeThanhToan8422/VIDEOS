import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Ngày hai mươi mốt tháng mười hai năm một nghìn tám trăm bảy mươi ba.", "Ngoài cửa ô Cầu Giấy, phía tây thành Hà Nội, một toán lính Pháp đuổi theo địch ra khỏi tường thành.", "Họ không biết rằng phía trước là ổ phục kích.", "Người dẫn đầu toán quân ấy là Phờ-răng-xít Gác-ni-ê.", "Ông sẽ không trở về.", "Đây là trận Cầu Giấy lần thứ nhất.", "Năm một nghìn tám trăm bảy mươi ba, nước Đại Nam dưới triều vua Tự Đức.", "Phờ-răng-xít Gác-ni-ê, sĩ quan hải quân Pháp, mang quân từ Nam Kỳ ra Bắc, với lý do giải quyết một vụ tranh chấp thương mại.", "Ngày hai mươi tháng mười một, quân Pháp hạ thành Hà Nội.", "Danh tướng Nguyễn Tri Phương, người giữ thành, bị thương nặng và bị bắt.", "Sau đó, Gác-ni-ê chiếm thêm nhiều tỉnh ở đồng bằng sông Hồng.", "Triều đình cử Hoàng Tá Viêm, còn gọi là Hoàng Kế Viêm, làm Tiết chế quân vụ Bắc Kỳ, lo việc chống giữ.", "Ông liên kết với Lưu Vĩnh Phúc, thủ lĩnh quân Cờ Đen, đội quân người Hoa đóng ở vùng Sơn Tây.", "Trong lúc sứ thần của triều đình còn thương thuyết với Gác-ni-ê, quân ta tiến sát Hà Nội.", "Cách đánh là nhử địch ra khỏi tường thành, rồi đánh ở nơi đã bố trí mai phục.", "Ngày hai mươi mốt tháng mười hai, quân của Hoàng Tá Viêm cùng quân Cờ Đen kéo đến sát thành Hà Nội.", "Đại bác trên thành nổ vang, đẩy lui họ.", "Gác-ni-ê chớp thời cơ, dẫn một nhóm nhỏ lính đuổi theo về phía Cầu Giấy.", "Giữa đồng ruộng và bụi tre ngoài thành, họ rơi vào ổ phục kích.", "Gác-ni-ê ngã xuống gần chân đê La Thành.", "Sĩ quan Ban-ni Đa-vơ-ri-cua đem lính ra tiếp ứng, cũng tử trận gần đền Voi Phục.", "Quân Pháp trong thành mất người chỉ huy.", "Tin Gác-ni-ê chết gây chấn động.", "Quân Pháp ở Hà Nội không tiến công nữa, và hai bên ngồi vào thương nghị.", "Sang năm một nghìn tám trăm bảy mươi bốn, quân Pháp rút khỏi Hà Nội.", "Hòa ước Giáp Tuất được ký ngày mười lăm tháng ba: Pháp trả lại các tỉnh đã chiếm ở Bắc Kỳ.", "Nhưng triều đình phải công nhận Nam Kỳ thuộc Pháp và mở sông Hồng cho thương nhân Pháp.", "Năm một nghìn tám trăm tám mươi ba, quân Pháp trở lại, và lại thua một trận ngay tại Cầu Giấy.", "Cầu Giấy năm một nghìn tám trăm bảy mươi ba, trận phục kích buộc Pháp phải rời Hà Nội."]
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
