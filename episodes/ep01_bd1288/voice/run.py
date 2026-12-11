import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Nếu bạn là một vị tướng, phải đối đầu với đội quân từng chinh phục gần như cả thế giới, bạn sẽ chiến đấu như thế nào?", "Trần Hưng Đạo đã có câu trả lời.", "Ông không chọn đối đầu trực diện.", "Ông biến cả một dòng sông thành chiến trường, biến thủy triều thành vũ khí, và biến sự tự tin của kẻ thù thành con đường dẫn đến diệt vong!", "Đó chính là trận Bạch Đằng năm một nghìn hai trăm tám mươi tám!", "Cuối năm một nghìn hai trăm tám mươi bảy, quân Nguyên Mông một lần nữa tràn vào Đại Việt với tham vọng khuất phục nhà Trần.", "Chúng chiếm được kinh thành Thăng Long, nhưng quân đội nhà Trần vẫn chưa bị tiêu diệt.", "Quân dân Đại Việt chủ động rút lui, thực hiện kế sách vườn không nhà trống, khiến quân Nguyên dần rơi vào cảnh thiếu lương thực và kiệt quệ.", "Đặc biệt, đầu năm một nghìn hai trăm tám mươi tám, tại Vân Đồn, tướng Trần Khánh Dư đã đánh tan đoàn thuyền lương của Trương Văn Hổ.", "Không còn nguồn tiếp tế quan trọng, quân Nguyên buộc phải rút khỏi Đại Việt:", "bộ binh của Thoát Hoan rút theo đường bộ, còn thủy quân của Ô Mã Nhi rút theo đường sông.", "Và đó cũng chính là lúc một cái bẫy khổng lồ đang chờ đợi họ!", "Đoán trước đường rút lui của thủy quân Nguyên do Ô Mã Nhi chỉ huy, Trần Hưng Đạo lựa chọn sông Bạch Đằng làm nơi quyết chiến.", "Ông tiếp nối kế đóng cọc của Ngô Quyền năm chín trăm ba mươi tám.", "Tại đây, quân dân nhà Trần bí mật đóng những bãi cọc gỗ vót nhọn,", "bịt sắt dưới lòng sông, kết hợp với thủy binh và bộ binh mai phục dọc hai bên bờ.", "Nhưng điều đáng sợ nhất không chỉ nằm ở những chiếc cọc.", "Mà chính là thủy triều!", "Khi nước dâng, những chiếc cọc gần như biến mất dưới mặt nước.", "Nhưng khi nước rút, chúng sẽ trở thành chướng ngại chết người đối với những chiến thuyền lớn.", "Sáng sớm ngày chín tháng bốn năm một nghìn hai trăm tám mươi tám.", "Đoàn chiến thuyền của Ô Mã Nhi tiến vào sông Bạch Đằng.", "Quân Đại Việt cho thuyền nhẹ ra khiêu chiến, rồi giả vờ thua chạy, nhử đối phương tiến sâu vào khu vực đã bố trí trận địa.", "Và khi thủy triều bắt đầu rút.", "Cái bẫy chính thức khép lại!", "Những bãi cọc ngầm dần lộ ra.", "Nhiều chiến thuyền quân Nguyên mắc cạn, va vào cọc, đội hình trở nên hỗn loạn.", "Đúng thời khắc ấy, quân thủy và quân bộ Đại Việt từ nhiều hướng đồng loạt đổ ra tiến công!", "Tiếng trống trận vang dậy.", "Lửa cháy trên sông.", "Những chiến thuyền khổng lồ bị dồn vào thế không thể xoay xở.", "Đạo thủy quân xâm lược nhanh chóng tan vỡ!", "Ô Mã Nhi cùng nhiều tướng giặc bị bắt sống.", "Hạm đội Nguyên Mông mất hơn bốn trăm chiến thuyền.", "Cuộc xâm lược Đại Việt lần thứ ba của quân Nguyên Mông chính thức thất bại.", "Một lần nữa, dòng sông Bạch Đằng trở thành nơi ghi dấu chiến công hiển hách của dân tộc Việt Nam.", "Và chiến thắng ấy đã chứng minh một điều:", "Sức mạnh không chỉ nằm ở quân số hay vũ khí.", "Đôi khi, trí tuệ, sự kiên nhẫn và khả năng nắm bắt thời cơ mới là vũ khí quyết định vận mệnh của cả một cuộc chiến!", "Bạch Đằng năm một nghìn hai trăm tám mươi tám, Hào khí ngàn năm không tắt!"]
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
