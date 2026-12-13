import json, os, sys, argparse
def load_chats(d):
    p=os.path.join(d,"chats.json")
    if not os.path.exists(p): raise SystemExit(f"No chats.json in {d}. Run the import skill first.")
    return json.load(open(p))
def dump(d,name,obj):
    os.makedirs(d,exist_ok=True)
    p=os.path.join(d,name); json.dump(obj,open(p,"w"),indent=2); print(p); return obj
def base():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="recap"); ap.add_argument("--json",action="store_true"); return ap

from collections import Counter
from datetime import datetime
def parse(ts):
    try: return datetime.fromisoformat(str(ts).replace("Z","+00:00"))
    except Exception: return None
if __name__=="__main__":
    a=base().parse_args(); chats=load_chats(a.dir)
    days=set(); dayc=Counter(); monthc=Counter(); uw=rw=um=am=0
    for c in chats:
        for m in c["messages"]:
            w=len(m["text"].split())
            if m["role"] in ("user","human"): um+=1; uw+=w
            else: am+=1; rw+=w
            dt=parse(m.get("timestamp"))
            if dt: days.add(dt.date()); dayc[dt.date().isoformat()]+=1; monthc[dt.strftime("%Y-%m")]+=1
    sd=sorted(days); best=streak=1; cur=1
    for i in range(1,len(sd)):
        cur=cur+1 if (sd[i]-sd[i-1]).days==1 else 1; streak=max(streak,cur)
    out={"conversations":len(chats),"messages":um+am,"your_messages":um,"reply_messages":am,"words_you_wrote":uw,"words_you_read":rw,"active_days":len(days),"longest_streak_days":streak if sd else 0,"busiest_day":dayc.most_common(1),"busiest_month":monthc.most_common(1)}
    dump(a.dir,"totals.json",out); print(json.dumps(out,indent=2))
