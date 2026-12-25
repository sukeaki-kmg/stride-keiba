import json, math
from datetime import datetime

CODE='202612270611'
URL='https://race.netkeiba.com/api/api_get_jra_odds.html?race_id=202606050811&type={}&action=update&sort=ascending'

def update(previous, fetch):
    out=previous.copy()
    for kind in ('1','2'):
        old=previous.get(kind,{})
        try:
            reply=json.loads(fetch(URL.format(kind)))
            data=reply['data']
            stamp=data['official_datetime']
            datetime.strptime(stamp,'%Y-%m-%d %H:%M:%S')
            status=reply['status']
            if not status or status=='NG' or stamp<old.get('time',''):continue
            if old and old['status']!='yoso' and status=='yoso':continue
            rows={}
            for num,(lo,hi,rank) in data['odds'][kind].items():
                n=int(num)
                if not 1<=n<=16 or not str(rank).isdigit() or not 1<=int(rank)<=16:continue
                a=float(lo)
                b=float(hi) if kind=='2' else a
                if 1<=a<=b and math.isfinite(b):rows[str(n)]=[a,b,int(rank)]
            if rows:out[kind]=dict(time=stamp,status=status,rows=rows)
        except (ValueError,KeyError,TypeError,AttributeError,OverflowError):
            continue
    return out
