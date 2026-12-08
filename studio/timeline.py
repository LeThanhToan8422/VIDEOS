import json, subprocess, re
FF=r"C:\Users\as\AppData\Local\Programs\Python\Python313\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
w=json.load(open('build/words.json',encoding='utf-8'))
def dur(p):
    r=subprocess.run([FF,'-i',p],capture_output=True,text=True).stderr
    m=re.search(r'Duration: (\d+):(\d+):([\d.]+)',r); return int(m[1])*3600+int(m[2])*60+float(m[3])
t=0.0; lines=[]; chunks=[]; delays=[]
for i,l in enumerate(w):
    a=dur(f"build/l{l['id']}.mp3"); off=0.3 if i==0 else 0.12
    lines.append({'start':t,'end':t+off+a+0.38,'audio':t+off}); delays.append(int((t+off)*1000))
    ws=l['words']
    for k in range(0,len(ws),2):
        g=ws[k:k+2]; s=t+off+g[0]['s']; e=t+off+g[-1]['s']+g[-1]['d']+0.12
        chunks.append({'s':s,'e':e,'text':' '.join(x['t'] for x in g)})
    t=lines[-1]['end']
for k in range(len(chunks)-1): chunks[k]['e']=min(chunks[k]['e'],chunks[k+1]['s']) if chunks[k+1]['s']-chunks[k]['e']<0.3 else chunks[k]['e']
tot=t+0.5
json.dump({'lines':lines,'chunks':chunks,'total':tot},open('build/timeline.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
n=len(w)
fc=''.join(f"[{i}:a]adelay={delays[i]}|{delays[i]}[a{i}];" for i in range(n))+''.join(f"[a{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0,volume=1.6,alimiter=limit=0.95[out]"
cmd=[FF,'-y','-loglevel','error']+sum([['-i',f'build/l{x["id"]}.mp3'] for x in w],[])+['-filter_complex',fc,'-map','[out]','-t',str(tot),'build/voice.wav']
subprocess.run(cmd,check=True); print('total',tot)
