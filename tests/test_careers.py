import json, re, sys, threading, unittest, urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"src"))
from space_careers.core import analyze, demo, grafico_svg, DEMO_PROFILE
from space_careers.web import PAGE
from space_careers.server import make_server
ROOT=Path(__file__).resolve().parent.parent
class Core(unittest.TestCase):
    def test_demo_best(self):
        d=demo(); self.assertEqual(d["best"],"Aerospace Engineering"); self.assertGreaterEqual(d["score"],80)
    def test_ranking_sorted(self):
        s=[r["score"] for r in demo()["ranking"]]; self.assertEqual(s,sorted(s,reverse=True)); self.assertEqual(len(s),8)
    def test_gaps_and_plan(self):
        d=analyze({"skills":{"math":1}}); self.assertTrue(d["study_plan"])
        self.assertTrue(all(g["gap"]>0 for r in d["ranking"] for g in r["gaps"]))
    def test_validation(self):
        with self.assertRaises(ValueError): analyze({"skills":{"math":9}})
        with self.assertRaises(ValueError): analyze([])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("#7dd3fc",grafico_svg())
class I18n(unittest.TestCase):
    def test_same_keys(self):
        blocks={}
        for lang in ("en","pt","es"):
            m=re.search(rf"^ {lang}:(\{{.*\}}),$",PAGE,re.M); self.assertIsNotNone(m,lang)
            blocks[lang]=set(json.loads(m.group(1)).keys())
        self.assertEqual(blocks["en"],blocks["pt"]); self.assertEqual(blocks["en"],blocks["es"])
    def test_selector_and_storage(self):
        for token in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1466-lang"): self.assertIn(token,PAGE)
    def test_readmes_link(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=(ROOT/f).read_text(); self.assertIn("README.pt-BR.md",t); self.assertIn("README.es.md",t); self.assertIn("assets/demo.gif",t)
class Api(unittest.TestCase):
    def test_health_demo_plan(self):
        srv=make_server(0); port=srv.server_address[1]
        threading.Thread(target=srv.serve_forever,daemon=True).start()
        try:
            h=json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health").read())
            self.assertEqual(h,{"ok":True,"agente":"ara1466","porta":14660})
            d=json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo").read()); self.assertIn("ranking",d)
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/plan",data=json.dumps(DEMO_PROFILE).encode(),headers={"Content-Type":"application/json"})
            p=json.loads(urllib.request.urlopen(req).read()); self.assertEqual(p["best"],"Aerospace Engineering")
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
