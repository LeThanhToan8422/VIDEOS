import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Năm bốn mươi.", "Một người phụ nữ dựng cờ khởi nghĩa, đánh đuổi thái thú nhà Hán khỏi đất Giao Chỉ.", "Nhưng chỉ ít năm sau, đại quân nhà Hán kéo sang trả thù.", "Người dẫn đầu cuộc nổi dậy là Trưng Trắc, cùng em gái là Trưng Nhị.", "Đây là cuộc khởi nghĩa Hai Bà Trưng, từ năm bốn mươi đến năm bốn mươi ba.", "Lúc ấy, đất Giao Chỉ của người Lạc Việt nằm dưới ách đô hộ của nhà Đông Hán.", "Thái thú Tô Định nổi tiếng tham lam, tàn bạo, bóc lột dân chúng.", "Lòng căm giận dồn nén, cho đến mùa xuân năm bốn mươi.", "Trưng Trắc và Trưng Nhị dựng cờ khởi nghĩa.", "Các thủ lĩnh khắp nơi nô nức hưởng ứng.", "Nghĩa quân đánh chiếm các thành, Tô Định phải bỏ chạy về phương bắc.", "Cuộc nổi dậy lan sang cả Cửu Chân và Nhật Nam.", "Theo sử cũ, Hai Bà lấy lại được sáu mươi lăm thành.", "Trưng Trắc lên làm vua, đóng đô ở Mê Linh.", "Nhưng vua Hán Quang Vũ không chịu bỏ mất Giao Chỉ.", "Ông sai Phục Ba tướng quân Mã Viện, đem quân thủy bộ sang đàn áp.", "Về phía Hai Bà, quân từ Mê Linh kéo ra, quyết đón đánh giặc ở Lãng Bạc.", "Tương truyền, bên cạnh Hai Bà có nhiều nữ tướng cùng cầm quân.", "Năm bốn mươi hai, hai bên giao chiến ở Lãng Bạc.", "Nghĩa quân thất thế, nhiều thủ lĩnh tan rã hoặc hàng giặc.", "Hai Bà phải lui về Cấm Khê, tiếp tục chống cự.", "Mã Viện đuổi theo, đánh tới cùng.", "Sang năm bốn mươi ba, lực lượng nghĩa quân cạn dần, và Hai Bà hy sinh.", "Tương truyền, Hai Bà gieo mình xuống sông Hát để giữ trọn khí tiết.", "Ở Cửu Chân, nghĩa quân vẫn còn chống cự đến cuối năm bốn mươi ba.", "Trong mấy năm ngắn ngủi, người Việt đã tự làm chủ quê hương mình.", "Rồi nhà Hán lập lại ách đô hộ, và hơn ba trăm thủ lĩnh bị đày sang Linh Lăng.", "Dù thất bại, đây là cuộc khởi nghĩa đầu tiên của người Việt chống ách đô hộ phương Bắc.", "Cũng là cuộc khởi nghĩa đầu tiên do phụ nữ lãnh đạo.", "Hai Bà được nhân dân lập đền thờ, tưởng nhớ qua bao đời.", "Từ Mê Linh đến Lãng Bạc, Hai Bà Trưng thắp ngọn lửa đầu tiên của khát vọng độc lập."]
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
