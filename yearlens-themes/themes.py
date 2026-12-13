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

import re
from collections import Counter
STOP=set("the a an and or to of in for on with is are can you please make this that it my me i to be do how what when".split())
if __name__=="__main__":
    a=base().parse_args(); chats=load_chats(a.dir); counts=Counter(); per={}
    for c in chats:
        words=set()
        for m in c["messages"]:
            if m["role"] in ("user","human"):
                for w in re.findall(r"[a-z]{4,}",m["text"].lower()):
                    if w not in STOP: words.add(w)
        for w in words: counts[w]+=1; per.setdefault(w,[]).append(c.get("title","Untitled"))
    out=[{"keyword":w,"conversations":n,"examples":per[w][:3]} for w,n in counts.most_common(10)]
    dump(a.dir,"themes.json",out); print(json.dumps(out,indent=2))
