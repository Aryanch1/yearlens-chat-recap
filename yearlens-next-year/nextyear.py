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
    ap=base(); ap.add_argument("--goal",action="append",default=[]); a=ap.parse_args(); chats=load_chats(a.dir); out=[]
    for g in a.goal:
        n=sum(1 for c in chats if g.lower() in (c.get("title","")+" "+" ".join(m["text"] for m in c["messages"])).lower())
        out.append({"goal":g,"matching_conversations":n})
    dump(a.dir,"next_year.json",out); print(json.dumps(out,indent=2))
