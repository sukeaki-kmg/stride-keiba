import re,html
from logic import profile

def schedule(day,s):
    out={}
    for part in s.split('class="RaceList_DataItem')[1:]:
        m=re.search(r'race_id=(\d{12})',part)
        name=re.search(r'class="ItemTitle">([^<]+)',part)
        distance=re.search(r'class="RaceList_ItemLong[^"]*">([^<]+)',part)
        if not distance:distance=re.search(r'<span class="">(障[0-9]+m)</span>',part)
        if not (m and name and distance):continue
        k=m[1]
        if k[:4]!=day[:4] or not 1<=int(k[-2:])<=12:continue
        code=day+k[4:6]+k[-2:]
        start=re.search(r'class="RaceList_Itemtime">\s*(\d{1,2}):(\d{2})',part)
        post=start[1].zfill(2)+start[2] if start else ''
        out[code]=dict(code=code,netid=k,post=post,title=html.unescape(name[1]),dist=distance[1],field=[],status='出馬表待ち',ready=False,stamp='')
    return out

from datetime import datetime,timedelta

def cutoff(r):
    post=r.get('post','')
    if not re.fullmatch(r'(?:[01]\d|2[0-3])[0-5]\d',post):return ''
    return (datetime.strptime(r['code'][:8]+post,'%Y%m%d%H%M')-timedelta(hours=2)).strftime('%Y%m%d%H%M')

def lock(r,stamp):
    if not r['ready'] or stamp>=cutoff(r):return
    return dict(at=stamp,deadline=cutoff(r),field=[[int(a),int(b or 0),c,d] for a,b,c,d,*_ in r['field']])

def finish(code,s,record):
    if 'レース結果</h2>' not in s or code not in s:return
    places={}
    started=set()
    names={x[0]:x[2] for x in record['field']}
    for row in s.split('</tr>'):
        if '/db/horse/' not in row:continue
        cells=[html.unescape(re.sub('<[^>]*>','',c)).strip() for c in re.findall(r'<td\b[^>]*>(.*?)</td>',row,re.S)]
        if len(cells)<5 or not cells[2].isdigit() or not cells[3].isdigit():continue
        pos,frame,num,name=cells[1:5]
        n=int(num)
        if n not in names or names[n]!=name:continue
        if pos in ('取消','除外','取','除'):continue
        if pos.isdigit() or pos in ('中止','失格','中','失'):started.add(n)
        if pos.isdigit() and 1<=int(pos)<=3:places.setdefault(int(pos),[]).append(n)
    if not all(len(places.get(i,[]))==1 for i in (1,2,3)) or len(started)<3:return
    top=[places[i][0] for i in (1,2,3)]
    if len(set(top))!=3:return
    return dict(top=top,started=sorted(started))

def metrics(record):
    if 'result' not in record:return
    result=record['result']
    top=result['top']
    field=record['field']
    first=field[0][0]
    partial=bool(result.get('payout')) and len(result.get('order',{}))<len(field)
    if first not in result['started'] and not partial:return
    if result.get('order',{}).get(str(first)) in ('取消','除外'):return
    frames={x[0]:x[1] for x in field}
    def pair(a):return tuple(sorted(a))
    wins=[{(top[0],)},{(n,) for n in top[:3 if len(field)>=8 else 2]},
          {pair([frames[n] for n in top[:2]])},{pair(top[:2])},
          {pair(top[:2]),pair(top[1:]),pair(top[::2])},{tuple(top[:2])},{pair(top)},{tuple(top)}]
    if result.get('payout'):
        wins=[{tuple(map(int,key.split('-'))) for key in paid} for paid in result['payout']]
    plans=record.get('plans') or profile(field)['plans']
    hits=[[int(bool(set(map(tuple,g))&wins[k])) if g and wins[k] and (len(result['started'])==len(field) or (partial and not any(x in ('取消','除外') for x in result['order'].values()))) else None for k,g in enumerate(p['groups'])] for p in plans]
    return [int(first==top[0]),int(first in top),hits]


def result_due(code, race, stamp):
    if code[:8]!=stamp[:8]:return code[:8]<stamp[:8]
    post=race.get('post') or '0900'
    return int(stamp[8:10])*60+int(stamp[10:])>=int(post[:2])*60+int(post[2:])+10
