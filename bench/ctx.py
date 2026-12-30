import json,time,urllib.request,random,os,sys
url=os.environ["U"];model=os.environ["M"];N=int(os.environ.get("WORDS","47000"))
random.seed(int(os.environ.get("SEED","1")))
W="система модель токен память кэш карта слой эксперт запрос ответ сервер порт файл поток данные задача проект встреча решение вопрос".split()
body=" ".join(random.choice(W)+str(random.randint(0,999)) for _ in range(N))
needle="В самом начале документа указан секретный код доступа: 73915."
doc=needle+"\n\n"+body
def run(label,q,max_tokens=200):
    b={"model":model,"messages":[{"role":"user","content":doc+"\n\n"+q}],"max_tokens":max_tokens,"temperature":0,"stream":True,"stream_options":{"include_usage":True},"chat_template_kwargs":{"enable_thinking":False}}
    r=urllib.request.Request(url,json.dumps(b).encode(),{"Content-Type":"application/json","Authorization":"Bearer "+os.environ.get("KEY","x")})
    t=time.time();first=None;u=None;txt=""
    for l in urllib.request.urlopen(r,timeout=3000):
        l=l.decode().strip()
        if not l.startswith("data:") or l.endswith("[DONE]"):continue
        d=json.loads(l[5:])
        if d.get("usage"):u=d["usage"]
        ch=d.get("choices") or []
        if ch:
            dl=ch[0]["delta"];c=dl.get("content") or ""
            if (c or dl.get("reasoning_content") or dl.get("reasoning")) and first is None:first=time.time()-t
            txt+=c
    tot=time.time()-t;pt=u["prompt_tokens"];ct=u["completion_tokens"]
    dec=ct/(tot-first) if first and tot>first else 0
    print(f"{label}: prompt {pt} tok, first {first:.1f}s -> prefill {pt/first:.0f} t/s; decode {ct} tok = {dec:.1f} t/s; needle {'OK' if '73915' in txt else 'MISS'}; answer: {txt[:80]!r}",flush=True)
run("cold","Назови секретный код доступа из начала документа. Ответь только числом.",100)
run("cached","Назови секретный код доступа из начала документа и затем расскажи подробно о проекте. Минимум 200 слов.",300)
