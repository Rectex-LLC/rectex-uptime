#!/usr/bin/env python3
"""Tiny uptime monitor: check sites on an interval, log to JSONL, optional webhook alert. Stdlib only."""
import argparse, json, time, urllib.request, urllib.error, datetime
def probe(url, timeout=10):
    if not url.startswith("http"): url="https://"+url
    start=time.time()
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"rectex-uptime/1.0"})
        with urllib.request.urlopen(req,timeout=timeout) as r: status=r.status
    except urllib.error.HTTPError as e: status=e.code
    except Exception as e: return {"url":url,"up":False,"status":None,"error":str(e),"ms":round((time.time()-start)*1000)}
    return {"url":url,"up":200<=status<400,"status":status,"ms":round((time.time()-start)*1000)}
def alert(webhook, msg):
    if not webhook: return
    data=json.dumps({"content":msg}).encode()
    req=urllib.request.Request(webhook,data=data,headers={"Content-Type":"application/json"})
    try: urllib.request.urlopen(req,timeout=10)
    except Exception: pass
def main():
    p=argparse.ArgumentParser(description="Simple uptime monitor")
    p.add_argument("urls",nargs="+"); p.add_argument("--interval",type=int,default=60)
    p.add_argument("--once",action="store_true"); p.add_argument("--log",default="uptime.jsonl")
    p.add_argument("--webhook",help="Discord/Slack-style webhook URL for down alerts")
    a=p.parse_args(); state={}
    while True:
        for u in a.urls:
            r=probe(u); r["time"]=datetime.datetime.now(datetime.timezone.utc).isoformat()
            print(r["time"],r["url"],"UP" if r["up"] else "DOWN",r["status"],f'{r["ms"]}ms',flush=True)
            with open(a.log,"a") as f: f.write(json.dumps(r)+"\n")
            if state.get(u,True) and not r["up"]: alert(a.webhook,f"DOWN: {r['url']} status={r['status']}")
            if not state.get(u,True) and r["up"]: alert(a.webhook,f"BACK UP: {r['url']}")
            state[u]=r["up"]
        if a.once: break
        time.sleep(a.interval)
if __name__=="__main__": main()
