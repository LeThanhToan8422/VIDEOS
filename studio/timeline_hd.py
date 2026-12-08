import json, subprocess, re, numpy as np
FF=r"C:\Users\as\AppData\Local\Programs\Python\Python313\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
lines=json.load(open('script.json',encoding='utf-8'))
def pcm(p):
    r=subprocess.run([FF,'-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.int16).astype(np.float32)/32768
def span(p):
    x=pcm(p); win=160; n=len(x)//win; e=np.sqrt((x[:n*win].reshape(n,win)**2).mean(1))
    th=max(0.012,e.max()*0.06); idx=np.where(e>th)[0]
    return len(x)/16000, idx[0]*win/16000, (idx[-1]+1)*win/16000
t=0.0; TL=[]; chunks=[]; delays=[]; words_out=[]
for i,l in enumerate(lines):
    p=f'build/kaggle_out/l{l["id"]}.wav'; dur,a,b=span(p)
    off=0.3 if i==0 else 0.12
    ws=l['text'].split()
    wt=[len(w.strip('.,:;!?'))+2+(5 if w[-1] in ',:' else 0)+(9 if w[-1] in '.!?' else 0) for w in ws]
    # trailing pause weight on last word shouldn't eat time: remove it
    wt[-1]=len(ws[-1].strip('.,:;!?'))+2
    spn=b-a; tot=sum(wt); cur=a; words=[]
    for w,k in zip(ws,wt):
        d=spn*k/tot; words.append({'t':w,'s':cur,'d':d*0.8}); cur+=d
    start=t; end=t+off+dur+0.4
    TL.append({'start':start,'end':end,'audio':t+off}); delays.append(int((t+off)*1000))
    for k in range(0,len(words),2):
        g=words[k:k+2]; s=t+off+g[0]['s']; e=t+off+g[-1]['s']+g[-1]['d']+0.18
        chunks.append({'s':s,'e':e,'text':' '.join(x['t'] for x in g)})
    t=end
for k in range(len(chunks)-1):
    chunks[k]['e']=min(chunks[k]['e'],chunks[k+1]['s'])
total=t+0.5
json.dump({'lines':TL,'chunks':chunks,'total':total},open('build/timeline.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
n=len(lines)
fc=''.join(f"[{i}:a]adelay={delays[i]}|{delays[i]}[a{i}];" for i in range(n))+''.join(f"[a{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0,volume=1.0,alimiter=limit=0.95[out]"
cmd=[FF,'-y','-loglevel','error']+sum([['-i',f'build/kaggle_out/l{x["id"]}.wav'] for x in lines],[])+['-filter_complex',fc,'-map','[out]','-ar','48000','-t',str(total),'build/voice.wav']
subprocess.run(cmd,check=True); print('total',round(total,2),'lines',[round(x['end']-x['start'],2) for x in TL])
