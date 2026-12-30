import json,time,urllib.request,random,os
url=os.environ.get("U");model=os.environ.get("M","x")
random.seed(int(os.environ.get("SEED","7")))
W=[w for w in "система модель токен память кэш карта слой эксперт запрос ответ сервер порт файл поток данные задача проект встреча решение вопрос".split()]
def txt(n):
    return " ".join(random.choice(W)+str(random.randint(0,999)) for _ in range(n))
for label,n in (("4k",2000),("15k",7500),("30k",15000)):
    p=txt(n)+"\n\nОдним словом: готово?"
    b={"model":model,"messages":[{"role":"user","content":p}],"max_tokens":8,"temperature":0,"stream":True,"stream_options":{"include_usage":True},"chat_template_kwargs":{"enable_thinking":False}}
    r=urllib.request.Request(url,json.dumps(b).encode(),{"Content-Type":"application/json","Authorization":"Bearer "+os.environ.get("KEY","x")})
    t=time.time();first=None;u=None
    for l in urllib.request.urlopen(r,timeout=600):
        l=l.decode().strip()
        if not l.startswith("data:") or l.endswith("[DONE]"):continue
        d=json.loads(l[5:])
        if d.get("usage"):u=d["usage"]
        ch=d.get("choices") or []
        if ch and first is None and (ch[0]["delta"].get("content") or ch[0]["delta"].get("reasoning_content") or ch[0]["delta"].get("reasoning")):first=time.time()-t
    if first is None: first=time.time()-t
    pt=u["prompt_tokens"]
    print(f"{label}: {pt} tok, first {first:.1f}s -> prefill {pt/first:.0f} t/s",flush=True)
