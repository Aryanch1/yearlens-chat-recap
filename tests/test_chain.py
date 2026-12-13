import json, os, subprocess, sys, tempfile, unittest
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Chain(unittest.TestCase):
    def test_full_chain(self):
        with tempfile.TemporaryDirectory() as td:
            recap=os.path.join(td,"recap")
            def run(*args):
                r=subprocess.run([sys.executable]+list(args),cwd=td,capture_output=True,text=True)
                self.assertEqual(r.returncode,0,r.stderr+r.stdout)
            run(os.path.join(ROOT,"yearlens-import","importer.py"),os.path.join(ROOT,"tests","sample_export.json"),"--dir",recap)
            for s in ["yearlens-totals/totals.py","yearlens-themes/themes.py","yearlens-rhythm/rhythm.py","yearlens-style-twin/twin.py","yearlens-longest/longest.py","yearlens-open-loops/openloops.py","yearlens-persona/persona.py"]:
                run(os.path.join(ROOT,s),"--dir",recap)
            run(os.path.join(ROOT,"yearlens-next-year","nextyear.py"),"--dir",recap,"--goal","garden planner")
            run(os.path.join(ROOT,"yearlens-story","story.py"),"--dir",recap)
            run(os.path.join(ROOT,"yearlens-cards","cards.py"),"--dir",recap)
            totals=json.load(open(os.path.join(recap,"totals.json")))
            self.assertEqual(totals["conversations"],2)
            self.assertEqual(totals["your_messages"],3)
            self.assertTrue(os.path.exists(os.path.join(recap,"recap.html")))
            self.assertTrue(os.path.exists(os.path.join(recap,"cards","card-1.svg")))
if __name__=="__main__": unittest.main()
