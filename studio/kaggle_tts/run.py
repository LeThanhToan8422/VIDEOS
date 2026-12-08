import subprocess, sys, json, time
subprocess.check_call([sys.executable,"-m","pip","install","-q","vieneu"])
from vieneu import Vieneu
import numpy as np, soundfile as sf
LINES = ["Năm 1954, chiếc máy bay phản lực chở khách đầu tiên trên thế giới bắt đầu rơi khỏi bầu trời.", "Không bão, không bom. Máy bay đang bay êm ru thì thân máy bay bỗng nứt toác.", "Một kỹ sư được giao đi tìm lý do. Ông nghi ngờ mọi thứ, từ động cơ đến cả phi công.", "Nhưng thủ phạm lại là thứ nhỏ nhất: những ô cửa sổ hình vuông.", "Góc vuông khiến lực căng dồn hết vào một điểm. Mỗi chuyến bay, vết nứt lại dài thêm một chút.", "Để chứng minh, ông nhấn cả chiếc máy bay xuống bể nước, rồi bơm áp suất lên xuống hàng nghìn lần.", "Đến lần thứ ba nghìn, thân máy bay nứt đúng ở góc cửa sổ.", "Từ đó, mọi cửa sổ máy bay đều được bo tròn. Lực được dàn đều, vết nứt không còn chỗ để bắt đầu.", "Lần tới ngồi trên máy bay, hãy nhìn ô cửa tròn nhỏ ấy. Nó được viết nên bằng một bài học rất đắt."]
v = Vieneu()
print("voices:", [l for l,_ in v.list_preset_voices()])
out = []
for i, t in enumerate(LINES, 1):
    t0 = time.time()
    a = v.infer(t, voice="Hải Đăng")
    v.save(a, f"/kaggle/working/l{i}.wav")
    out.append({"id": i, "sec": len(a) / 48000})
    print(i, out[-1]["sec"], "rtf", (time.time() - t0) / out[-1]["sec"], flush=True)
json.dump(out, open("/kaggle/working/durations.json", "w"))
