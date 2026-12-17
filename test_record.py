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
