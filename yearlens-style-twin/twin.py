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

ARCH=[
 ("The Sprint Planner","Short, direct prompts, mostly in working hours, focused on plans and lists."),
 ("The Midnight Maker","Long late sessions, building and iterating after dark."),
 ("The Deep Researcher","Long questions, many follow ups, sources and comparisons."),
 ("The Rapid Fixer","Short urgent prompts about errors, bugs and quick answers."),
 ("The Story Shaper","Prompts about drafts, tone, rewriting and making text shorter or sharper."),
 ("The Curious Generalist","Many different topics, short visits, lots of first questions."),
]
if __name__=="__main__":
    a=base().parse_args(); chats=load_chats(a.dir)
    from datetime import datetime
    lens=[]; late=0; tot=0; qs=0; topics=set()
    for c in chats:
        topics.add(c.get("title",""))
        for m in c["messages"]:
            if m["role"] in ("user","human"):
                lens.append(len(m["text"].split())); tot+=1; qs+=("?" in m["text"])
                try:
                    h=datetime.fromisoformat(str(m["timestamp"]).replace("Z","+00:00")).hour
                    if h>=21 or h<2: late+=1
                except Exception: pass
    avg=sum(lens)/max(len(lens),1); late_share=late/max(tot,1); q_share=qs/max(tot,1)
    scores={"The Sprint Planner": max(0,1-avg/20), "The Midnight Maker": late_share, "The Deep Researcher": min(1,avg/25+q_share/2), "The Rapid Fixer": max(0,1-avg/12), "The Story Shaper": q_share/2+0.2, "The Curious Generalist": min(1,len(topics)/20)}
    best=max(scores,key=scores.get)
    out={"twin":best,"match_percent":round(scores[best]*100),"average_prompt_words":round(avg,1),"late_share":round(late_share,3),"question_share":round(q_share,3),"scores":{k:round(v*100) for k,v in scores.items()}}
    dump(a.dir,"twin.json",out); print(json.dumps(out,indent=2))
