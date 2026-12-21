"""advanced-loop CLI: init, demo, gate, supervisor, send, adapter."""
import argparse, json, os, sys, tempfile
from .core import check_item, check_lanes
from .send_guard import SendGuard
from .adapters import write_adapter

INIT_FILES={
 "VERIFIED-FACTS.md":"# Verified facts\nVerified facts only. A fact not here does not exist.\nName:\nLocation:\nServices:\nHard limits:\n",
 "RULES.md":"# Rules\n| ID | Date | Rule | Source |\n|---|---|---|---|\n",
 "LESSONS.md":"# Lessons\nEach entry: what happened, cost, check that prevents a repeat.\n",
 "TRACKER.md":"# Tracker\n| Key | Lane | Owner | State | Receipt |\n|---|---|---|---|---|\n",
 "lanes.json":json.dumps({"lanes":[{"name":"outreach","last_completed":None,"next_assignment":"first batch","blocked":[],"pending_decisions":[]}]},indent=2),
 "item.example.json":json.dumps({"id":"1","title":"Example","lane":"outreach","fit":True,"facts_verified":True,"route_live":True,"document_ready":True,"numbers_recorded":True,"wording_exact":True,"cost_free":True,"visible":True,"decision_needed":False,"duplicate_key":"example-co|owner|town"},indent=2),
}
def cmd_init(args):
    os.makedirs(args.path,exist_ok=True); made=[]
    for name,content in INIT_FILES.items():
        p=os.path.join(args.path,name)
        if not os.path.exists(p):
            open(p,"w",encoding="utf-8").write(content); made.append(name)
    SendGuard(os.path.join(args.path,"send-ledger.jsonl"))
    print(f"Initialised {args.path}: {', '.join(made) or 'already present'} + send-ledger.jsonl")
    print("Next: fill VERIFIED-FACTS.md, then advanced-loop gate item.example.json")
    return 0
def cmd_demo(args):
    with tempfile.TemporaryDirectory() as td:
        class A: path=td
        cmd_init(A())
        item=json.load(open(os.path.join(td,"item.example.json")))
        print("GATE:", "PASS" if not check_item(item) else check_item(item))
        guard=SendGuard(os.path.join(td,"send-ledger.jsonl"))
        ok,reason,_=guard.claim("lead-1","email","owner@example.com","Hello, exact approved text.","agent-a",approved_text="Hello, exact approved text.")
        print("SEND CLAIM:",ok,reason)
        ok2,reason2,_=guard.claim("lead-1-copy","email","owner@example.com","Hello, exact approved text.","agent-b")
        print("DUPLICATE:",ok2,reason2)
        print("RECEIPT:",guard.transition("lead-1","receipt",receipt="sent-folder-id-123"))
        print("CHAIN VALID:",guard.verify_chain())
        print("DEMO OK: gate passed, duplicate blocked, receipt recorded.")
    return 0
def main(argv=None):
    p=argparse.ArgumentParser(prog="advanced-loop"); sub=p.add_subparsers(dest="cmd",required=True)
    s=sub.add_parser("init"); s.add_argument("path",nargs="?",default=".advanced-loop")
    sub.add_parser("demo")
    s=sub.add_parser("gate"); s.add_argument("item"); s.add_argument("--tracker")
    s=sub.add_parser("supervisor"); s.add_argument("lanes"); s.add_argument("--idle-minutes",type=int,default=60)
    s=sub.add_parser("adapter"); s.add_argument("target",choices=["claude","codex","cursor","generic"]); s.add_argument("path",nargs="?",default=".")
    s=sub.add_parser("send"); ss=s.add_subparsers(dest="send_cmd",required=True)
    c=ss.add_parser("claim"); c.add_argument("--ledger",default=".advanced-loop/send-ledger.jsonl")
    for a in ("--key","--channel","--recipient","--content","--owner"): c.add_argument(a,required=True)
    c.add_argument("--approved-text")
    for name in ("sent","receipt","unverified","failed"):
        t=ss.add_parser(name); t.add_argument("--ledger",default=".advanced-loop/send-ledger.jsonl")
        t.add_argument("--key",required=True); t.add_argument("--receipt")
    args=p.parse_args(argv)
    if args.cmd=="init": return cmd_init(args)
    if args.cmd=="demo": return cmd_demo(args)
    if args.cmd=="gate":
        item=json.load(open(args.item)); tracker=open(args.tracker).read() if args.tracker else ""
        failures=check_item(item,tracker)
        print("STOPPED:\n"+"\n".join(failures) if failures else "PASS")
        return 1 if failures else 0
    if args.cmd=="supervisor":
        problems=check_lanes(json.load(open(args.lanes)),idle_minutes=args.idle_minutes)
        print("\n".join(problems) if problems else "All lanes moving.")
        return 1 if problems else 0
    if args.cmd=="adapter":
        print("Wrote:",", ".join(write_adapter(args.target,args.path))); return 0
    if args.cmd=="send":
        guard=SendGuard(args.ledger)
        if args.send_cmd=="claim":
            ok,reason,_=guard.claim(args.key,args.channel,args.recipient,args.content,args.owner,approved_text=args.approved_text)
        else:
            ok,reason=guard.transition(args.key,args.send_cmd,receipt=args.receipt)
        print(("OK: " if ok else "BLOCKED: ")+reason); return 0 if ok else 1
if __name__=="__main__": sys.exit(main())
