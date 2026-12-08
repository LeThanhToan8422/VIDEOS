import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
LINES = ["Sau Đồng Tiền. Hiểu câu chuyện phía sau mỗi đồng tiền.", "Cảm ơn bạn đã xem Sau Đồng Tiền. Nếu thấy video hữu ích, hãy đăng ký kênh, để cùng mình hiểu câu chuyện phía sau mỗi đồng tiền."]  # b001 = intro, b002 = outro (from brand/loi.json)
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
