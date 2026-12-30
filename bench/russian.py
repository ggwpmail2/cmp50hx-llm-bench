import json,re,sys,urllib.request,os
base=os.environ.get("BASE","http://127.0.0.1:8090"); H={"Content-Type":"application/json","Authorization":"Bearer x"}
def post(path,b):
    r=urllib.request.Request(base+path,json.dumps(b).encode(),H); return json.load(urllib.request.urlopen(r,timeout=900))
P=["Объясни, как работает блокчейн, для директора небольшой типографии. Минимум 400 слов.",
"Напиши подробное письмо клиенту, которому сорвали сроки поставки оборудования, с извинениями и планом. 300 слов.",
"Составь план внедрения CRM в агентстве на 10 сотрудников: этапы, риски, сроки. Развёрнуто.",
"Расскажи про историю русского авангарда: основные направления и художники. 400 слов.",
"Объясни разницу между облачной и коробочной версией Битрикс24 для заказчика. Подробно.",
"Напиши инструкцию по настройке резервного копирования файлового сервера на Linux. С примерами.",
"Придумай и опиши сюжет детективного рассказа в декорациях провинциального города. 400 слов.",
"Сделай краткий конспект темы «инфляция и ставка ЦБ» для студента-первокурсника.",
"Опиши плюсы и минусы удалённой работы для руководителя отдела продаж. Развёрнуто.",
"Расскажи, как выбрать зимние шины для города и трассы. Практические советы."]
cjk=re.compile(r'[぀-ヿ㐀-鿿]'); glue=re.compile(r'\b(?=\w*[а-яё])(?=\w*[a-z])\w+\b',re.I)
lat=re.compile(r'\b[A-Za-z]{4,}\b')
tot={"cjk":0,"glue":0,"lat":0,"tok":0}; ex=[]; tt=0
import time
for p in P:
    t0=time.time()
    d=post("/v1/chat/completions",{"model":os.environ.get("MODEL","qwen4-35b-a3b"),"messages":[{"role":"user","content":p}],"max_tokens":700,"temperature":0.7,"top_p":0.8,"top_k":20,"presence_penalty":1.5,"seed":42,"chat_template_kwargs":{"enable_thinking":False}})
    dt=time.time()-t0
    t=d["choices"][0]["message"]["content"]
    tot["cjk"]+=len(cjk.findall(t)); g=glue.findall(t); tot["glue"]+=len(g); tot["lat"]+=len(lat.findall(t)); tot["tok"]+=d["usage"]["completion_tokens"]; tt+=dt
    ex+=g[:2]+[m.group(0) for m in cjk.finditer(t)][:2]
    print(p[:40],"->",t[:160].replace("\n"," "),flush=True)
print("total:",tot,f"{tot['tok']/tt:.1f} t/s",ex[:8])
