import re, json, sys, time, subprocess, html
from pathlib import Path
from datetime import datetime,timezone,timedelta
from logic import profile
now=datetime.now(timezone(timedelta(hours=9)))
sat=now.date()+timedelta(days=5-now.weekday())
days=[(sat+timedelta(days=i)).strftime('%Y%m%d') for i in (0,1)]
local='--seed' in sys.argv
cache=Path('../../work')
dest=Path('docs/index.html')
def fetch(url):
    time.sleep(1.6)
    return subprocess.check_output(['curl','-fsSL','--max-time','20',url]).decode('utf8','replace')
def clean(s):
    return ' '.join(html.unescape(re.sub('<[^>]*>','',s)).split())
def one(pattern,s,default=''):
    m=re.search(pattern,s,re.S)
    return m[1] if m else default
def riders():
    out={}
    for i in range(1,10):
        try:
            s=(cache/f'j{i}').read_text() if local else fetch(f'https://v1.spaia-keiba.com/leading/jockey?order=asc&order_column=rank&page={i}&year={days[0][:4]}')
            stamp=one(r'(\d{4}/\d\d/\d\d)現在',s)
            if not stamp or stamp.replace('/','')>=days[0]:continue
            for row in s.split('</tr>'):
                id=one(r'jockey_id=(\d+)',row)
                cells=re.findall('<td[^>]*>(.*?)</td>',row,re.S)
                if id and len(cells)>=6:
                    out[int(id)]=[stamp]+[int(clean(x)) for x in cells[2:6]]
        except (ValueError,OSError,subprocess.SubprocessError): continue
    return out
def parse(code,s,stats):
    if code not in s or 'data-hsnm="' not in s:return
    title=clean(one(r'<h1 class="raceTitle.*?>(.*?)</h1>',s)).replace('朝日フューチュリティ','朝日杯フューチュリティS')
    if not title:return
    dist=one(r'((?:ダ|芝|障)[^<> ]{0,6}?\d{3,4}m)',s)
    horses=[]
    def add(name,j,form,n=0,f=0,p=0,flag=''):
        jid=one(r'/db/jockey/(\d+)',j)
        rider=clean(one(r'/db/jockey/[^>]+>(.*?)</a>',j)) or '未定'
        rec=stats.get(int(jid or 0))
        places=[v for v in form if v>0]
        score=round(100*(sum(1/v for v in places)+0.5)/(len(places)+1),2) if places else 0
        horses.append([n,f,name,p,form,score,rider,rec,flag])
    def line(key):
        return re.findall(r'<td\b[^>]*>(.*?)</td>',one(r'<tr class="'+key+r'[^"]*">(.*?)</tr>',s),re.S)
    if 'class="horseName"' in s:
        names=re.findall('data-hsnm="([^"]+)"',one(r'<tr class="horseName">(.*?)</tr>',s))
        nn,ff,jj=line('umaban'),line('wakuban'),line('kisyu')
        odds=re.findall(r'<td\b[^>]*>(.*?)</td>',one(r'<!-- 単勝 -->.*?<tr[^>]*>(.*?)</tr>',s),re.S)
        forms=[]
        for k in range(1,4):
            part=s.split(f'<tr class="zensou{k}">')[-1].split(f'<tr class="zensou{k+1}">')[0]
            cols=re.findall(r'<td class="(hcolor [^"]*|BeforRaces [^"]*)"(?: name="\d{12}")?>',part)
            forms.append([int(one(r'cyaku(\d+)',v,0)) for v in cols] if len(cols)==len(names) else [0]*len(names))
        if not names or len(jj)!=len(names):return
        for i,name in enumerate(names):
            val=lambda l:int(clean(l[i])) if len(l)==len(names) and clean(l[i]).isdigit() else 0
            pop=int(one(r'\((\d+)\)',clean(odds[i]),0)) if len(odds)==len(names) else 0
            if '取消' in jj[i] or '除外' in jj[i]: continue
            add(name,jj[i],[a[i] for a in forms],val(nn),val(ff),pop)
        status='出馬表'
    else:
        status='特別登録'
        for item in s.split('data-hsnm="')[1:]:
            name=item.split('"')[0]
            j=item.split('<!-- 前走 -->')[0]
            form=[int(v) for v in re.findall(r'class="zensouBox [^"]*"[^>]* title="(\d+)"',item)[:3]]
            add(name,j,form,flag='除外対象' if '除外対象' in clean(j) else '')
    if not horses:return
    horses.sort(key=lambda x:(bool(x[8]),-x[5],x[0],x[2]))
    ready=status=='出馬表' and len({x[0] for x in horses})==len(horses) and all(x[0] for x in horses) and sum(bool(x[5]) for x in horses)>=3
    return dict(code=code,title=title,dist=dist,status=status,field=horses,ready=ready,stamp=now.strftime('%m/%d %H:%M'))
def main():
    stats=riders()
    old=json.loads(dest.read_text().split('const races=')[1].split('\n')[0]) if dest.exists() else []
    if not local:
        try:
            deployed=fetch('https://sukeaki-kmg.github.io/stride-keiba/')
            old=json.loads(deployed.split('const races=')[1].split('\n')[0])
        except (IndexError,ValueError,subprocess.SubprocessError):pass
    races={x['code']:x for x in old if x['code'][:8] in days}
    base='https://www.keibalab.jp/db/race/'
    if local: codes=sorted(p.name for p in (cache/'cards').iterdir() if p.name[:8] in days)
    else:
        codes=set(races)
        for d in days:
            try:
                listing=fetch(base+d+'/')
                codes.update(re.findall(r'/db/race/('+d+r'0[679]\d\d)/',listing) if d in ('20261219','20261220') else re.findall(r'/db/race/('+d+r'\d{4})/',listing))
                if d in ('20261219','20261220') or len([c for c in codes if c.startswith(d)])<12:
                    for place in set(re.findall('/db/race/('+d+r'\d\d)\d\d/',listing))|({d+'06',d+'07',d+'09'} if d in ('20261219','20261220') else set()):
                        codes.update(place+f'{i:02}' for i in range(1,13))
            except subprocess.SubprocessError:continue
    count=0
    for code in sorted(codes):
        if not local and code[:8]<now.strftime('%Y%m%d'):continue
        if not re.fullmatch(r'\d{12}',code):continue
        try:
            s=(cache/'cards'/code).read_text() if local else fetch(base+code+'/umabashira.html')
            r=parse(code,s,stats)
            if not r and not local and code not in races:r=parse(code,fetch(base+code+'/'),stats)
            if r and (not races.get(code,{}).get('ready') or r['ready']):
                races[code]=r
                count+=1
        except (ValueError,IndexError,subprocess.SubprocessError) as e: print(code,type(e).__name__)
    if not count: raise SystemExit('No recent race cards. Previous deployment retained.')
    items=[races[k] for k in sorted(races)]
    dump=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    block=Path('tickets.html').read_text().replace('PAYLOAD',dump([[profile(r['field']) if r['ready'] else None for r in items],None]))
    dest.write_text(Path('template.html').read_text().replace('RACEDATA',dump(items)).replace('TICKETHTML',block))
    print(len(items),len(stats),sum(len(r['field']) for r in items),count)
if __name__=='__main__':main()
