import unittest
from record import lock,metrics
class Test(unittest.TestCase):
    def setUp(self):
        self.r=dict(ready=True,post='1100',code='202612190601',field=[[i,i,str(i),i] for i in range(1,9)])
    def test_cutoff(self):
        self.assertFalse(lock(self.r,'202612190900'))
        self.assertFalse(lock(dict(self.r,ready=False),'202612180800'))
    def test_hits(self):
        a=lock(self.r,'202612190800')
        self.assertIsNone(metrics(a))
        a['result']=dict(top=[2,1,5],started=list(range(1,9)))
        win,placed,hits=metrics(a)
        self.assertEqual((win,placed),(0,1))
        self.assertEqual([p[6] for p in hits],[0,1,1])
        a['result']['started'].remove(1)
        self.assertIsNone(metrics(a))

class DebutTests(unittest.TestCase):
    def test_newcomers(self):
        from debut import add_debut
        r=dict(post='1100',code='202612190604',title='2歳新馬',status='出馬表',field=[[i,i,'馬',0,[],0,'騎手',['2026/12/13',i,1,1,20],''] for i in range(1,5)])
        a={}
        add_debut(r,a,'202612190900')
        self.assertFalse(a)
        add_debut(r,a,'202612180800')
        self.assertEqual(a[r['code']]['field'][0][0],4)
        r['field']=[]
        self.assertEqual(len(a[r['code']]['snapshot']),4)

class Hourly(unittest.TestCase):
    def test_results(self):
        from record import result_due
        r={'post':'1540'}
        self.assertFalse(result_due('202612190611',r,'202612191549'))
        self.assertTrue(result_due('202612190611',r,'202612191550'))
        self.assertFalse(result_due('202612200611',r,'202612191815'))
        self.assertTrue(result_due('202612190611',r,'202612200015'))

class TwoHours(unittest.TestCase):
    def test_freeze(self):
        from build import prepare
        from copy import deepcopy
        a={}
        r=dict(ready=True,post='1540',code='202612190611',title='特別',field=[[i,i,'馬',i] for i in range(1,9)])
        prepare(r,a,None,'202612191200')
        other=deepcopy(r)
        other['field'].reverse()
        prepare(other,a,r,'202612191339')
        frozen=deepcopy(a)
        self.assertEqual(a[r['code']]['deadline'],'202612191340')
        self.assertEqual(prepare(r,a,other,'202612191340'),other)
        self.assertEqual(prepare(r,a,other,'202612191600'),other)
        self.assertEqual(a,frozen)
        self.assertFalse(lock(dict(r,post=''),'202612190500'))

class PersistedResults(unittest.TestCase):
    def test_json_ticket_order_and_hits(self):
        import json
        from logic import profile
        field=[[i,i,str(i),i] for i in range(1,9)]
        plans=json.loads(json.dumps(profile(field)['plans']))
        a=dict(field=field,plans=plans,result={'top':[2,1,4],'started':list(range(1,9))})
        self.assertEqual(metrics(a)[2][0],[0,1,1,1,1,1,0,0])
        self.assertEqual(metrics(a)[2][2][7],1)
    def test_pay(self):
        from alternate import payouts
        x=payouts('<tr class="Umatan"><td class="Result"><span>9</span><span>2</span></td><td class="Payout">3,200円</td></tr>')
        self.assertEqual(x[5],{'9-2':3200})
