import copy, json, pathlib, sys, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from render_report import evaluate, render
CAT=json.loads((ROOT/'references/catalog.json').read_text(encoding='utf-8'));DEMO=json.loads((ROOT/'examples/report.json').read_text(encoding='utf-8'))
class TestReport(unittest.TestCase):
    def fresh(self):return copy.deepcopy(DEMO)
    def good(self):
        d=self.fresh();d['findings']=[]
        for t in d['tests']: t.update(status='pass',method='hybrid',evidence='synthetic fixture')
        return d
    def test_demo(self):self.assertEqual(evaluate(self.fresh(),CAT)['gate'],'NO-GO')
    def test_go(self):self.assertEqual(evaluate(self.good(),CAT)['gate'],'GO')
    def test_incomplete(self):
        d=self.good();d['tests'][0].update(status='blocked',reason='missing access');self.assertEqual(evaluate(d,CAT)['gate'],'INCOMPLETE')
    def test_missing(self):
        d=self.good();d['tests'].pop();self.assertRaises(ValueError,evaluate,d,CAT)
    def test_duplicate(self):
        d=self.good();d['tests'].append(d['tests'][0]);self.assertRaises(ValueError,evaluate,d,CAT)
    def test_missing_evidence(self):
        d=self.good();d['tests'][0]['evidence']='';self.assertRaises(ValueError,evaluate,d,CAT)
    def test_runtime(self):
        d=self.good();next(t for t in d['tests'] if t['id']=='BIZ-06')['method']='static';self.assertRaises(ValueError,evaluate,d,CAT)
    def test_baseline_immutable(self):
        d=self.fresh();next(t for t in d['tests'] if t['id']=='BIZ-06')['mandatory']=False;self.assertTrue(next(t for t in evaluate(d,CAT)['tests'] if t['id']=='BIZ-06')['mandatory'])
    def test_no_findings_for_fail(self):
        d=self.fresh();d['findings']=[];self.assertRaises(ValueError,evaluate,d,CAT)
    def test_na_reason(self):
        d=self.good();d['tests'][0].update(status='not_applicable',reason='');self.assertRaises(ValueError,evaluate,d,CAT)
    def test_empty_scope(self):
        d=self.good()
        for t in d['tests']:t.update(status='not_applicable',reason='fixture')
        self.assertEqual(evaluate(d,CAT)['gate'],'INCOMPLETE')
    def test_html_escaping(self):
        d=self.fresh();d['project']='<script>alert(1)</script>';page=render(d,evaluate(d,CAT));self.assertNotIn(d['project'],page);self.assertIn('&lt;script&gt;',page)
if __name__=='__main__':unittest.main()
