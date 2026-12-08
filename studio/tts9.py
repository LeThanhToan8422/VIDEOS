import asyncio, json, edge_tts, subprocess, re
FF=r"C:\Users\as\AppData\Local\Programs\Python\Python313\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
parts=["Lần tới ngồi trên máy bay, hãy nhìn ô cửa tròn nhỏ ấy.","Nó được viết nên bằng một bài học rất đắt."]
async def syn(text):
    for a in range(15):
        try:
            c=edge_tts.Communicate(text,'vi-VN-NamMinhNeural',boundary='WordBoundary'); w=[]; b=bytearray()
            async for ch in c.stream():
                if ch['type']=='audio': b+=ch['data']
                elif ch['type']=='WordBoundary': w.append({'t':ch['text'],'s':ch['offset']/1e7,'d':ch['duration']/1e7})
            if w and b: return bytes(b),w
        except Exception: pass
        await asyncio.sleep(2)
    raise SystemExit('fail '+text)
async def main():
    out=[]
    for i,p in enumerate(parts):
        b,w=await syn(p); open(f'build/l9_{i}.mp3','wb').write(b); out.append(w); print('ok',i,flush=True)
    d=lambda p: (lambda r:(lambda m:int(m[1])*3600+int(m[2])*60+float(m[3]))(re.search(r'Duration: (\d+):(\d+):([\d.]+)',r)))(subprocess.run([FF,'-i',p],capture_output=True,text=True).stderr)
    d0=d('build/l9_0.mp3')+0.25
    words=out[0]+[{**x,'s':x['s']+d0} for x in out[1]]
    subprocess.run([FF,'-y','-loglevel','error','-i','build/l9_0.mp3','-i','build/l9_1.mp3','-filter_complex',f'[0:a]apad=pad_dur=0.25[a];[a][1:a]concat=n=2:v=0:a=1','build/l9.mp3'],check=True)
    allw=json.load(open('build/words.partial.json',encoding='utf-8'))
    allw=[x for x in allw if x['id']!=9]+[{'id':9,'text':' '.join(parts),'words':words}]
    json.dump(allw,open('build/words.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
asyncio.run(main())
