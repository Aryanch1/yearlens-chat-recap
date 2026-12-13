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

import zipfile
def norm(raw):
    out=[]
    items=raw if isinstance(raw,list) else raw.get("conversations",[])
    for c in items:
        msgs=[]
        for m in c.get("messages",c.get("mapping",{}).values() if isinstance(c.get("mapping"),dict) else []):
            if isinstance(m,dict):
                role=m.get("role") or (m.get("message",{}) or {}).get("author",{}).get("role","")
                txt=m.get("text") or m.get("content") or ""
                if isinstance(txt,list): txt=" ".join(str(x.get("text","") if isinstance(x,dict) else x) for x in txt)
                ts=m.get("timestamp") or m.get("created_at") or c.get("created_at","")
                if txt: msgs.append({"role":str(role),"text":str(txt),"timestamp":str(ts)})
        if msgs: out.append({"title":c.get("title","Untitled"),"created_at":str(c.get("created_at","")),"messages":msgs})
    return out
if __name__=="__main__":
    ap=base(); ap.add_argument("source"); a=ap.parse_args()
    raw=None
    if a.source.endswith(".zip"):
        import io
        with zipfile.ZipFile(a.source) as z:
            name=[n for n in z.namelist() if n.endswith(".json")][0]; raw=json.loads(z.read(name))
    else: raw=json.load(open(a.source))
    chats=norm(raw); dump(a.dir,"chats.json",chats); print(f"Imported {len(chats)} conversations")
