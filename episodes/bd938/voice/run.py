import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Hơn một nghìn năm Bắc thuộc.", "Nhiều thế hệ người Việt đã sống dưới ách cai trị của các triều đại phương Bắc.", "Nhưng năm chín trăm ba mươi tám, một vị tướng đã quyết định thay đổi tất cả.", "Ông không chọn đối đầu với quân thù giữa biển khơi.", "Ông đưa chúng đến một dòng sông, nơi thủy triều sẽ trở thành vũ khí hủy diệt.", "Tên ông là Ngô Quyền.", "Và dòng sông ấy là Bạch Đằng!", "Năm chín trăm ba mươi bảy, Dương Đình Nghệ bị Kiều Công Tiễn sát hại để đoạt quyền.", "Ngô Quyền, vừa là con rể, vừa là thuộc tướng của Dương Đình Nghệ, lập tức kéo quân từ Ái Châu ra Bắc.", "Kiều Công Tiễn hoảng sợ, cầu cứu nhà Nam Hán.", "Vua Nam Hán liền điều quân xâm lược nước ta.", "Ngô Quyền diệt trừ kẻ phản bội, nhưng quân Nam Hán đã kéo tới.", "Một cánh quân thủy do Hoằng Tháo chỉ huy tiến vào sông Bạch Đằng.", "Nếu để đạo quân này tiến sâu, vận mệnh đất nước sẽ một lần nữa rơi vào hiểm nguy.", "Ngô Quyền hiểu rằng: muốn thắng một đạo thủy quân mạnh, không nhất thiết phải đối đầu trực diện.", "Ông chọn sông Bạch Đằng làm chiến trường.", "Đây là vùng sông nước có thủy triều lên xuống mạnh, nhiều cửa lạch và địa hình phức tạp.", "Quân ta đóng những cọc gỗ lớn, đầu bịt sắt nhọn xuống lòng sông, tại những vị trí hiểm yếu.", "Các bãi cọc được bố trí để phát huy tác dụng khi nước triều rút.", "Lực lượng mai phục cũng sẵn sàng chờ thời cơ phản công.", "Một trận địa đã được chuẩn bị.", "Và đối phương vẫn chưa hề hay biết điều gì đang chờ phía trước.", "Cuối năm chín trăm ba mươi tám, thủy quân Nam Hán tiến vào sông Bạch Đằng.", "Ngô Quyền cho thuyền nhẹ ra khiêu chiến, rồi giả vờ rút lui.", "Hoằng Tháo tưởng quân ta đang thất thế, liền thúc quân đuổi theo.", "Những chiến thuyền Nam Hán tiến sâu vào khu vực đã được bố trí trận địa.", "Khi thủy triều bắt đầu rút.", "Mực nước hạ xuống.", "Những hàng cọc nhọn dần lộ ra, cản đường và đâm vào các chiến thuyền của đối phương.", "Đội hình thủy quân Nam Hán rối loạn.", "Đúng lúc ấy, quân ta từ nhiều hướng đồng loạt phản công.", "Trên sông, thuyền chiến áp sát.", "Hai bên bờ, lực lượng mai phục cũng tiến công.", "Đạo thủy quân xâm lược rơi vào thế hỗn loạn.", "Hoằng Tháo tử trận.", "Thủy quân Nam Hán chịu thất bại nặng nề.", "Chiến thắng Bạch Đằng năm chín trăm ba mươi tám đã đập tan cuộc xâm lược của nhà Nam Hán.", "Âm mưu đặt lại ách cai trị lên đất Việt bị đánh bại.", "Năm chín trăm ba mươi chín, Ngô Quyền xưng vương, đóng đô ở Cổ Loa.", "Đất nước bước vào kỷ nguyên độc lập, tự chủ, chấm dứt thời kỳ Bắc thuộc.", "Bạch Đằng không chỉ là một chiến thắng quân sự.", "Đó là dấu mốc chứng minh rằng:", "Dân tộc Việt Nam có thể tự quyết định vận mệnh của chính mình.", "Bạch Đằng năm chín trăm ba mươi tám, một dòng sông, một chiến thắng, mở ra kỷ nguyên độc lập.", "Đây là Một Phút Sử Việt."]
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
