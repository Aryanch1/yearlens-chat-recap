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

if __name__=="__main__":
    a=base().parse_args(); chats=load_chats(a.dir); out=[]
    for c in chats:
        msgs=c["messages"]
        reason=None
        if msgs and msgs[-1]["role"] in ("user","human"): reason="Ends on your message"
        elif len(msgs)<=3: reason="Only a few exchanges"
        if reason: out.append({"title":c.get("title","Untitled"),"messages":len(msgs),"reason":reason})
    dump(a.dir,"open_loops.json",out); print(json.dumps(out,indent=2))
