import asyncio, json, edge_tts, os
lines = json.load(open('script.json', encoding='utf-8'))
VOICE='vi-VN-NamMinhNeural'
async def one(l):
    for attempt in range(12):
        try:
            c = edge_tts.Communicate(l['text'], VOICE, boundary='WordBoundary')
            words=[]; buf=bytearray()
            async for ch in c.stream():
                if ch['type']=='audio': buf+=ch['data']
                elif ch['type']=='WordBoundary':
                    words.append({'t':ch['text'],'s':ch['offset']/1e7,'d':ch['duration']/1e7})
            if words and buf:
                open(f"build/l{l['id']}.mp3",'wb').write(buf)
                return {'id':l['id'],'text':l['text'],'words':words}
        except Exception as e:
            pass
        await asyncio.sleep(2+attempt)
    parts=[p.strip() for p in l['text'].replace('. ','.|').split('|') if p.strip()]
    if len(parts)>1:
        res=[]; 
        for p in parts: res.append(await one({'id':f"{l['id']}_{len(res)}",'text':p}))
        raise SystemExit('split-needed')
    raise SystemExit(f"line {l['id']} failed")
async def main():
    cache={}
    src='build/words.partial.json'
    if os.path.exists(src):
        for x in json.load(open(src,encoding='utf-8')):
            if x['words'] and os.path.getsize(f"build/l{x['id']}.mp3")>0 and x['text']==lines[x['id']-1]['text']: cache[x['id']]=x
    out=[]
    for l in lines:
        r=cache.get(l['id']) or await one(l)
        out.append(r); print(l['id'],len(r['words']),flush=True)
        json.dump(out+[], open('build/words.partial.json','w',encoding='utf-8'),ensure_ascii=False)
    json.dump(out, open('build/words.json','w', encoding='utf-8'), ensure_ascii=False, indent=1)
asyncio.run(main())
