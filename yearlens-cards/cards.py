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
BAD=[r"[\w.]+@[\w.]+\.\w+",r"\b\d{3}[- ]\d{3}[- ]\d{4}\b",r"sk-[A-Za-z0-9]+",r"\b\d{13,16}\b"]
if __name__=="__main__":
    a=base().parse_args(); d=a.dir; os.makedirs(os.path.join(d,"cards"),exist_ok=True)
    src=json.load(open(os.path.join(d,"totals.json"))) if os.path.exists(os.path.join(d,"totals.json")) else {}
    text=f"Conversations: {src.get('conversations',0)}  Messages: {src.get('messages',0)}  Active days: {src.get('active_days',0)}"
    for pat in BAD:
        if re.search(pat,text): raise SystemExit("Refusing card: possible private data found")
    svg=f"<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920'><rect width='100%' height='100%' fill='#14172e'/><text x='60' y='200' fill='white' font-size='64' font-family='sans-serif'>YearLens Recap</text><text x='60' y='320' fill='white' font-size='36' font-family='sans-serif'>{text}</text></svg>"
    p=os.path.join(d,"cards","card-1.svg"); open(p,"w").write(svg); print(p)
