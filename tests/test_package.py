import os,sys,tempfile,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from advanced_loop import SendGuard, check_item
from advanced_loop.adapters import write_adapter
from advanced_loop.cli import main
class SendGuardTests(unittest.TestCase):
    def setUp(self): self.td=tempfile.mkdtemp(); self.g=SendGuard(os.path.join(self.td,"l.jsonl"))
    def test_claim_and_receipt(self):
        ok,_,_=self.g.claim("k1","email","owner@example.com","Hello","agent-a",approved_text="Hello"); self.assertTrue(ok)
        self.assertTrue(self.g.transition("k1","receipt",receipt="id1")[0]); self.assertTrue(self.g.verify_chain())
    def test_duplicate_blocked_cross_owner(self):
        self.g.claim("k1","email","owner@example.com","Hello","agent-a")
        self.assertFalse(self.g.claim("k2","email","owner@EXAMPLE.com","Hello","agent-b")[0])
    def test_approval_mismatch_blocked(self):
        self.assertFalse(self.g.claim("k1","email","owner@example.com","Changed","a",approved_text="Hello")[0])
    def test_unverified_never_resend(self):
        self.g.claim("k1","email","owner@example.com","Hello","a"); self.g.transition("k1","unverified")
        self.assertFalse(self.g.transition("k1","sent")[0])
        self.assertFalse(self.g.claim("k1","email","owner@example.com","Hello","b")[0])
    def test_receipt_needs_proof(self):
        self.g.claim("k1","email","owner@example.com","Hello","a")
        self.assertFalse(self.g.transition("k1","receipt")[0])
    def test_reconcile(self):
        self.g.claim("k1","email","owner@example.com","Hello","a")
        self.assertEqual(self.g.reconcile([]),["k1"]); self.assertEqual(self.g.reconcile(["k1"]),[])
    def test_tamper_detected(self):
        self.g.claim("k1","email","owner@example.com","Hello","a")
        p=self.g.path; t=open(p).read().replace("agent","x") if False else open(p).read().replace('"a"','"b"',1)
        open(p,"w").write(t); self.assertFalse(SendGuard(p).verify_chain())
class AdapterCliTests(unittest.TestCase):
    def test_adapters(self):
        for target in ("claude","codex","cursor","generic"):
            with tempfile.TemporaryDirectory() as td:
                written=write_adapter(target,td); self.assertTrue(written)
                for rel in written: self.assertTrue(os.path.exists(os.path.join(td,rel)))
    def test_init_and_demo(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(main(["init",td]),0)
            self.assertTrue(os.path.exists(os.path.join(td,"send-ledger.jsonl")))
        self.assertEqual(main(["demo"]),0)
if __name__=="__main__": unittest.main()
