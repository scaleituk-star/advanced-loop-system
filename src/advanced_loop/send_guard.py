"""Send Guard: claim ledger + receipt state machine.

One exact send, one owner, one receipt. A claim is written BEFORE sending.
Duplicate claim (same channel+recipient+content hash, or same exact key)
is blocked. Ambiguous outcome = UNVERIFIED, never resend.
States: claimed -> sent -> receipt | unverified | failed
Ledger is append-only JSONL with a hash chain (tamper-evident).
"""
import hashlib, json, os
from datetime import datetime, timezone

def _hash(*parts):
    return hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()

def content_hash(text): return _hash("content", text.strip())
def approval_hash(text): return _hash("approval", text.strip())

class SendGuard:
    def __init__(self, ledger_path):
        self.path = ledger_path
        os.makedirs(os.path.dirname(os.path.abspath(ledger_path)), exist_ok=True)
        if not os.path.exists(ledger_path):
            open(ledger_path, "a").close()

    def entries(self):
        out=[]
        with open(self.path, encoding="utf-8") as fh:
            for line in fh:
                line=line.strip()
                if line: out.append(json.loads(line))
        return out

    def verify_chain(self):
        prev="GENESIS"
        for e in self.entries():
            body={k:v for k,v in e.items() if k!="chain"}
            if e.get("prev")!=prev or e.get("chain")!=_hash(prev, json.dumps(body,sort_keys=True)):
                return False
            prev=e["chain"]
        return True

    def _append(self, entry):
        entries=self.entries(); prev=entries[-1]["chain"] if entries else "GENESIS"
        entry=dict(entry, prev=prev, at=datetime.now(timezone.utc).isoformat())
        entry["chain"]=_hash(prev, json.dumps(entry,sort_keys=True))
        with open(self.path,"a",encoding="utf-8") as fh: fh.write(json.dumps(entry)+"\n")
        return entry

    def _latest(self):
        latest={}
        for e in self.entries(): latest[e["key"]]=e
        return latest

    def claim(self, key, channel, recipient, content, owner, approved_text=None):
        """Claim before sending. Returns (ok, reason, entry|None)."""
        if not key or not owner: return False,"key and owner required",None
        ch=content_hash(content)
        if approved_text is not None and approval_hash(approved_text)!=approval_hash(content):
            return False,"content does not match approved exact text",None
        for k,e in self._latest().items():
            same = k==key or (e.get("channel")==channel and e.get("recipient","").lower()==recipient.lower() and e.get("content_hash")==ch)
            if same and e["state"] in ("claimed","sent","receipt","unverified"):
                return False,f"duplicate blocked: {k} state={e['state']} owner={e.get('owner')}",None
        entry=self._append({"key":key,"channel":channel,"recipient":recipient,
            "content_hash":ch,"owner":owner,"state":"claimed"})
        return True,"claimed",entry

    def transition(self, key, state, receipt=None):
        if state not in ("sent","receipt","unverified","failed"): raise ValueError(state)
        cur=self._latest().get(key)
        if not cur: return False,"no claim for key"
        if cur["state"]=="receipt": return False,"already receipted, terminal"
        if state=="receipt" and not receipt: return False,"receipt proof required"
        if cur["state"]=="unverified" and state=="sent": return False,"unverified: never resend, reconcile first"
        self._append({**{k:cur[k] for k in ("key","channel","recipient","content_hash","owner")},
                      "state":state,"receipt":receipt})
        return True,state

    def reconcile(self, history_keys):
        """History = keys proven in Sent/records. Claimed/sent not in history -> unverified list."""
        hist=set(history_keys); out=[]
        for k,e in self._latest().items():
            if e["state"] in ("claimed","sent") and k not in hist: out.append(k)
        return out
