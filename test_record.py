import unittest
from record import lock,metrics
class Test(unittest.TestCase):
    def setUp(self):
        self.r=dict(ready=True,code='202612190601',field=[[i,i,str(i),i] for i in range(1,9)])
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
        r=dict(code='202612190604',title='2歳新馬',status='出馬表',field=[[i,i,'馬',0,[],0,'騎手',['2026/12/13',i,1,1,20],''] for i in range(1,5)])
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
