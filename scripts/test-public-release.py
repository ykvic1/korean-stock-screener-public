import copy
import importlib.util
import unittest
import tempfile
import json
from datetime import date
from pathlib import Path

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

rights=module("check-public-rights")
ranks=module("check-public-ranks")

class RightsTests(unittest.TestCase):
    def setUp(self):
        self.doc={"approved":True,"destination":rights.DESTINATION,"model":"v3-stable-r1e-operational-research",
                  "fields":sorted(rights.FIELDS),"sources":{k:{"public_derived_outputs_allowed":True,
                  "providers":["SYNTHETIC TEST ONLY"],"reference":"SYNTHETIC TEST ONLY",
                  "review_until":"2026-12-31"} for k in rights.SCOPES}}
        self.day=date(2026,12,18)
    def assertRejected(self,doc):
        with self.assertRaises(ValueError): rights.check(doc,rights.DESTINATION,self.day)
    def test_complete(self): self.assertTrue(rights.check(self.doc,rights.DESTINATION,self.day))
    def test_missing(self): self.assertRejected({})
    def test_wrong_destination(self):
        self.doc["destination"]="other/repo"; self.assertRejected(self.doc)
    def test_scope_missing(self):
        del self.doc["sources"]["actual_money"]; self.assertRejected(self.doc)
    def test_personal_only(self):
        self.doc["sources"]["actual_money"]["public_derived_outputs_allowed"]=False; self.assertRejected(self.doc)
    def test_expired(self):
        self.doc["sources"]["market_history"]["review_until"]="2026-12-17";self.assertRejected(self.doc)
    def test_history_requires_distinct_scope(self):
        self.doc['fields'].append('history')
        with self.assertRaises(ValueError): rights.check(self.doc,rights.DESTINATION,self.day,True)
        self.doc['sources']['rank_history']=copy.deepcopy(self.doc['sources']['market_history'])
        self.assertTrue(rights.check(self.doc,rights.DESTINATION,self.day,True))
    def test_extra_fields(self):
        self.doc["fields"].append("price");self.assertRejected(self.doc)

class PayloadTests(unittest.TestCase):
    def setUp(self):
        self.raw={"schema":"public-screener-1","asof":"2026-12-17","status":"provisional","ranked_total":1,
        "updated_kst":"2026-12-18T07:30:00+09:00","next_refresh_due_kst":"2026-12-19T08:00:00+09:00",
        "rows":[{"code":"999999","name":"SYNTHETIC TEST ONLY","market":"KOSPI","rank":1,
        "score":20,"areas":dict.fromkeys(ranks.AREAS,4),"short_term":False}]}
    def test_good(self): ranks.validate(self.raw)
    def test_history_optional(self):
        self.raw['history_dates']=['2026-12-16','2026-12-17']
        self.raw['rows'][0]['history']=[None,1]
        ranks.validate(self.raw,True)
        with self.assertRaises(ValueError): ranks.validate(self.raw,False)
    def test_history_mismatch(self):
        self.raw['history_dates']=['2026-12-17']
        self.raw['rows'][0]['history']=[2]
        with self.assertRaises(ValueError): ranks.validate(self.raw,True)
    def test_raw_price(self):
        self.raw["rows"][0]["price"]=100
        with self.assertRaises(ValueError): ranks.validate(self.raw)
    def test_nested_raw(self):
        self.raw["rows"][0]["areas"]["technical"]={"close":100}
        with self.assertRaises(ValueError): ranks.validate(self.raw)
    def test_bad_rank(self):
        self.raw["rows"][0]["rank"]=2
        with self.assertRaises(ValueError): ranks.validate(self.raw)
    def test_bootstrap(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"new.json";p.write_text(json.dumps(self.raw))
            ranks.main(p,Path(d)/"missing.json")
    def test_stale(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"new.json";p.write_text(json.dumps(self.raw))
            old=copy.deepcopy(self.raw);old["asof"]="2026-12-18"
            q=Path(d)/"old.json";q.write_text(json.dumps(old))
            with self.assertRaises(ValueError): ranks.main(p,q)

if __name__=="__main__": unittest.main()
