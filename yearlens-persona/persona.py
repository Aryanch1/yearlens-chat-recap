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
    a=base().parse_args(); d=a.dir
    pack={}
    for n in ("totals.json","themes.json","rhythm.json","twin.json","longest.json","open_loops.json"):
        p=os.path.join(d,n)
        if os.path.exists(p): pack[n]=json.load(open(p))
    pack["instruction"]="Write a persona read only from this evidence. Give a type name, three habits and two blind spots, and cite the evidence item behind each claim. No medical or diagnostic labels, and no guesses about protected traits."
    dump(d,"persona_evidence.json",pack); print("Evidence pack ready")
