import json,sys,time,urllib.request,os
url=os.environ.get("U","http://127.0.0.1:8088/v1/chat/completions")
P=["Расскажи подробно, как устроена MoE-модель, на русском.","Напиши на Python класс LRU-кэша с тестами.","Объясни разницу между TCP и UDP с примерами."]
res=[]
for p in P:
    b={"model":os.environ.get("M","x"),"messages":[{"role":"user","content":p}],"max_tokens":500,"temperature":0.7,"stream":True,"stream_options":{"include_usage":True},"chat_template_kwargs":{"enable_thinking":False}}
    r=urllib.request.Request(url,json.dumps(b).encode(),{"Content-Type":"application/json","Authorization":"Bearer "+os.environ.get("KEY","x")})
    t=time.time();first=None;usage=None
    for l in urllib.request.urlopen(r,timeout=300):
        l=l.decode().strip()
        if not l.startswith("data:") or l.endswith("[DONE]"):continue
        d=json.loads(l[5:])
        if d.get("usage"):usage=d["usage"]
        ch=d.get("choices") or []
        if ch and first is None and (ch[0]["delta"].get("content") or ch[0]["delta"].get("reasoning_content")):first=time.time()
    ct=usage["completion_tokens"];res.append(ct/(time.time()-first))
    print(f"{ct} tok {res[-1]:.1f} t/s",flush=True)
print("avg",sum(res)/len(res))
