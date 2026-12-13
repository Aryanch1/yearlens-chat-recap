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
    a=base().parse_args(); chats=load_chats(a.dir)
    rows=[{"title":c.get("title","Untitled"),"messages":len(c["messages"]),"words":sum(len(m["text"].split()) for m in c["messages"])} for c in chats]
    rows.sort(key=lambda r:r["messages"],reverse=True)
    dump(a.dir,"longest.json",rows[:5]); print(json.dumps(rows[:5],indent=2))
