import unittest, json
from arima import update

class Market(unittest.TestCase):
    def test_odds(self):
        def sample(url):
            k='1' if 'type=1' in url else '2'
            return json.dumps(dict(status='result',data=dict(official_datetime='2026-12-27 15:40:00',odds={k:{'02':['4.0','5.0','1']}})))
        odds=update({},sample)
        self.assertEqual(odds['1']['rows']['2'],[4,4,1])
        self.assertEqual(odds['2']['rows']['2'],[4,5,1])
        for bad in ['','{"data":""}',sample('').replace('result','yoso'),sample('').replace('15:40','14:40')]:
            self.assertEqual(odds,update(odds,lambda _:bad))
