import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Đầu năm một nghìn không trăm bảy mươi bảy.", "Một đạo quân hùng hậu của nhà Tống đã tiến gần kinh thành Thăng Long.", "Nhưng họ bị chặn lại, chỉ bởi một dòng sông.", "Dòng sông ấy tên là Như Nguyệt, nay là một đoạn của sông Cầu.", "Người giữ chiến tuyến là Thái úy Lý Thường Kiệt.", "Và tương truyền, tại nơi này, đã vang lên một bài thơ khẳng định chủ quyền của nước Nam.", "Đây là trận Như Nguyệt năm một nghìn không trăm bảy mươi bảy.", "Cuối thế kỷ mười một, vua Lý Nhân Tông còn nhỏ tuổi, triều đình có Thái úy Lý Thường Kiệt phò tá.", "Ở phương Bắc, nhà Tống đang chuẩn bị đem quân đánh Đại Việt.", "Lý Thường Kiệt chọn cách đi trước một bước: tiên phát chế nhân, đánh trước để chặn thế giặc.", "Cuối năm một nghìn không trăm bảy mươi lăm, quân ta tiến vào đất Tống, hạ châu Khâm và châu Liêm.", "Rồi vây hãm thành Ung Châu, căn cứ tập kết quân của nhà Tống, hơn bốn mươi ngày.", "Kế hoạch xâm lược của Tống bị đảo lộn, quân ta chủ động rút về.", "Nhà Tống nổi giận, cử Quách Quỳ làm chủ soái, Triệu Tiết làm phó, đem đại quân báo thù.", "Đầu năm một nghìn không trăm bảy mươi bảy, họ tiến vào Đại Việt.", "Lý Thường Kiệt hiểu rằng, đối đầu trực diện với đại quân Tống là rất bất lợi.", "Ông chọn sông Như Nguyệt, con đường tất yếu để tiến về Thăng Long, làm nơi chặn giặc.", "Dọc bờ nam, quân ta đắp lũy đất, cắm cọc tre dày nhiều tầng.", "Dưới lòng sông, những hàng chông ngầm đã được chôn sẵn.", "Ngoài cửa sông Bạch Đằng, thủy quân ta chặn đánh thủy binh Tống.", "Kế hoạch rất rõ ràng: giữ vững phòng tuyến, để quân giặc tự kiệt sức.", "Giữa tháng một năm một nghìn không trăm bảy mươi bảy, quân Tống đến bờ bắc sông Như Nguyệt.", "Họ phải dừng lại trước dòng sông rộng và hàng lũy tre dày đặc.", "Quân Tống nhiều lần tìm cách vượt sông, bằng cầu phao và bè lớn.", "Nhưng lần nào cũng bị đánh bật, cầu phao bị phá, bè lớn bị đẩy lùi.", "Đường tiếp tế quá dài, khí hậu nóng ẩm, bệnh tật lan ra trong doanh trại.", "Cuộc giằng co kéo dài nhiều tuần.", "Rồi vào một đêm, tương truyền, từ bờ nam vang lên giọng ngâm trầm hùng:", "Nam quốc sơn hà Nam đế cư,", "Tiệt nhiên định phận tại thiên thư.", "Như hà nghịch lỗ lai xâm phạm,", "Nhữ đẳng hành khan thủ bại hư.", "Tiếng thơ làm quân ta phấn chấn, quân Tống hoang mang.", "Nắm đúng thời cơ, Lý Thường Kiệt tung quân vượt sông phản công vào các doanh trại Tống.", "Quân Tống thiệt hại nặng nề, đành chuyển sang thế phòng thủ.", "Nhưng Lý Thường Kiệt không truy kích đến cùng.", "Ông chủ động giảng hòa, để chấm dứt chiến tranh và bảo toàn lực lượng.", "Quách Quỳ đồng ý rút quân về nước.", "Cuộc xâm lược lần này của nhà Tống đã thất bại.", "Bài thơ Nam quốc sơn hà thường được xem là bản tuyên ngôn độc lập đầu tiên của dân tộc.", "Vừa đánh vừa đàm, biết tiến và biết dừng, đó là tầm nhìn của Lý Thường Kiệt.", "Sông Như Nguyệt năm một nghìn không trăm bảy mươi bảy, nơi sông núi nước Nam được khẳng định."]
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
