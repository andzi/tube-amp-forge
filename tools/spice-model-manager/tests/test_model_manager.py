import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from model_manager import inventory, parse_file, markdown

class ModelManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
    def tearDown(self):
        self.temp.cleanup()
    def write(self,name,text):
        p=self.root/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(text,encoding="utf-8")
        return p
    def test_subckt_pins_and_continuation(self):
        p=self.write("triode.lib",".SUBCKT ECC83 A G K\n+ PARAMS: MU=100 EX=1.4\n.ENDS ECC83\n")
        x=parse_file(p,self.root)
        self.assertEqual(x.subcircuits[0].pins,["A","G","K"])
        self.assertEqual(x.subcircuits[0].parameters,["MU=100","EX=1.4"])
        self.assertFalse(x.diagnostics)
    def test_missing_ends(self):
        x=parse_file(self.write("bad.cir",".SUBCKT X A B\n"),self.root)
        self.assertIn("MISSING_ENDS",[d.code for d in x.diagnostics])
    def test_mismatched_ends(self):
        x=parse_file(self.write("bad.lib",".SUBCKT X A B\n.ENDS Y\n"),self.root)
        self.assertIn("ENDS_NAME_MISMATCH",[d.code for d in x.diagnostics])
    def test_orphan_ends(self):
        x=parse_file(self.write("bad.mod",".ENDS\n"),self.root)
        self.assertIn("ORPHAN_ENDS",[d.code for d in x.diagnostics])
    def test_duplicate_subcircuit(self):
        self.write("a.lib",".SUBCKT X A B\n.ENDS X\n")
        self.write("b.lib",".SUBCKT x A B\n.ENDS x\n")
        r=inventory(self.root)
        codes=[d["code"] for f in r["files"] for d in f["diagnostics"]]
        self.assertEqual(codes.count("DUPLICATE_DECLARATION"),2)
    def test_model_and_resolved_include(self):
        self.write("dep/base.lib",".MODEL DFAST D(Is=1e-9)\n")
        self.write("main.cir",".include dep/base.lib\n.MODEL QNPN NPN(BF=100)\n")
        r=inventory(self.root)
        self.assertEqual(r["summary"]["models_found"],2)
        main=next(f for f in r["files"] if f["path"]=="main.cir")
        self.assertEqual(main["includes"],["dep/base.lib"])
        self.assertFalse(main["diagnostics"])
    def test_unresolved_include_warning(self):
        self.write("main.lib",'.include "missing.lib"\n')
        r=inventory(self.root)
        self.assertEqual(r["summary"]["warnings"],1)
        self.assertEqual(r["files"][0]["diagnostics"][0]["code"],"UNRESOLVED_INCLUDE")
    def test_sha256(self):
        self.write("a.lib",".MODEL D1 D\n")
        self.assertEqual(len(inventory(self.root)["files"][0]["sha256"]),64)
    def test_jj_ecc83s_project_extract_inventory(self):
        repo_root=Path(__file__).resolve().parents[3]
        model_path=repo_root/"models/local/jj_ecc83s_koren_extract.cir"
        self.assertTrue(model_path.is_file())
        parsed=parse_file(model_path,repo_root)
        names={d.name:d.pins for d in parsed.subcircuits}
        self.assertEqual(names["TRIODE"],["1","2","3"])
        self.assertEqual(names["JJ-ECC83S"],["1","2","3"])
        self.assertFalse(parsed.diagnostics)

    def test_markdown_disclaimer(self):
        self.write("a.lib",".SUBCKT X A B\n.ENDS X\n")
        self.assertIn("does not execute SPICE or validate electrical accuracy",markdown(inventory(self.root)))

if __name__=="__main__":
    unittest.main()
