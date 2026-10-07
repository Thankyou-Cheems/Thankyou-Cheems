import copy,datetime as dt,importlib.util,json,sys,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from generate_contribution_calendar import validate,render
from parse_public_contributions import parse
class CalendarTests(unittest.TestCase):
    def setUp(self):self.data=json.loads((ROOT/'source/contributions.json').read_text())
    def test_verified_total(self):
        validate(self.data);self.assertEqual(sum(d['contributionCount'] for d in self.data['days']),self.data['totalContributions'])
    def test_no_missing_dates(self):
        self.data['days'].pop(12)
        with self.assertRaises(ValueError):validate(self.data)
    def test_no_duplicate_dates(self):
        self.data['days'][12]=self.data['days'][11]
        with self.assertRaises(ValueError):validate(self.data)
    def test_no_total_mismatch(self):
        self.data['totalContributions']+=1
        with self.assertRaises(ValueError):validate(self.data)
    def test_no_private_repository_field(self):
        self.data['repository']='private-repository'
        with self.assertRaises(ValueError):validate(self.data)
    def test_no_private_daily_field(self):
        self.data['days'][0]['repository']='private-repository'
        with self.assertRaises(ValueError):validate(self.data)
    def test_no_negative_count(self):
        self.data['days'][0]['contributionCount']=-1
        with self.assertRaises(ValueError):validate(self.data)
    def test_no_unknown_level(self):
        self.data['days'][0]['contributionLevel']='other'
        with self.assertRaises(ValueError):validate(self.data)
    def test_deterministic_safe_svg(self):
        for dark in [False,True]:
            for mobile in [False,True]:
                s=render(self.data,dark,mobile);self.assertEqual(s,render(self.data,dark,mobile));root=ET.fromstring(s)
                groups=root.findall('{http://www.w3.org/2000/svg}g');self.assertEqual(len(groups),len(self.data['days']))
                self.assertFalse(any(k in s for k in ['<script','foreignObject','href=','https://','token']))
    def test_privacy_not_assumed(self):self.data['privateContributions']='unknown';self.assertIn('Repository details omitted',render(self.data));self.assertNotIn('Includes private contribution totals',render(self.data))
    def test_all_zero_does_not_divide_by_zero(self):
        for d in self.data['days']:d.update(contributionCount=0,contributionLevel='NONE')
        self.data['totalContributions']=0;ET.fromstring(render(self.data))
    def test_parser_missing_tooltips_fails(self):
        with self.assertRaises(ValueError):parse('<td data-date="2026-01-01" id="x" data-level="0"></td>','2026-10-07T11:07:31Z')
if __name__=='__main__':unittest.main()
