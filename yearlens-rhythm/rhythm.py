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
if __name__=="__main__":
    a=base().parse_args(); chats=load_chats(a.dir); hours=Counter(); mins=Counter(); wdays=Counter()
    for c in chats:
        for m in c["messages"]:
            if m["role"] not in ("user","human"): continue
            try: dt=datetime.fromisoformat(str(m["timestamp"]).replace("Z","+00:00"))
            except Exception: continue
            hours[dt.hour]+=1; mins[dt.strftime("%H:%M")]+=1; wdays[dt.strftime("%A")]+=1
    total=sum(hours.values()) or 1; peak=hours.most_common(1)
    late=sum(v for h,v in hours.items() if h>=21 or h<2)/total
    out={"peak_hour":peak,"peak_minute":mins.most_common(1),"peak_weekday":wdays.most_common(1),"late_night_share":round(late,3),"pattern":"Night leaning" if late>=0.35 else "Daytime leaning"}
    dump(a.dir,"rhythm.json",out); print(json.dumps(out,indent=2))
