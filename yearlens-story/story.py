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

import html
if __name__=="__main__":
    a=base().parse_args(); d=a.dir; slides=[]
    for label,n in [("Your year in numbers","totals.json"),("Themes","themes.json"),("Rhythm","rhythm.json"),("Style twin","twin.json"),("Longest thread","longest.json")]:
        p=os.path.join(d,n)
        if os.path.exists(p): slides.append((label,json.dumps(json.load(open(p)),indent=2)))
    body="".join(f"<section class='slide'><h2>{html.escape(t)}</h2><pre>{html.escape(v)}</pre></section>" for t,v in slides)
    page=f"<!doctype html><meta charset='utf-8'><title>YearLens Recap</title><style>body{{font-family:system-ui;background:#0f1220;color:#fff}} .slide{{min-height:90vh;padding:2rem}} pre{{white-space:pre-wrap}}</style><h1>Your YearLens Recap</h1>{body}"
    open(os.path.join(d,"recap.html"),"w").write(page); print(os.path.join(d,"recap.html"))
