import arima
import re, json, sys, time, subprocess, html
from pathlib import Path
from datetime import datetime,timezone,timedelta
from logic import profile
from debut import add_debut
import alternate
from record import schedule, lock, finish, metrics, result_due, cutoff
now=datetime.now(timezone(timedelta(hours=9)))
sat=now.date()+timedelta(days=5-now.weekday())
days=[(sat+timedelta(days=i)).strftime('%Y%m%d') for i in (0,1)]
local='--seed' in sys.argv
cache=Path('../../work')
dest=Path('docs/index.html')
failures={}
def fetch(url):
    host=url.split('/')[2]
    if failures.get(host,0)>=3:raise subprocess.CalledProcessError(28,'curl')
    print('Fetching',url,flush=True)
    time.sleep(1.6)
    try: data=subprocess.check_output(['curl','-fsSL','--connect-timeout','4','--max-time','9',url])
    except subprocess.CalledProcessError as e:
        if e.returncode in (6,7,28,35):failures[host]=failures.get(host,0)+1
        raise
    failures[host]=0
    try:return data.decode('utf8')
    except UnicodeDecodeError:return data.decode('euc_jp','replace')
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
    if not stats:stats={int(k):v for k,v in json.loads(Path('riders.json').read_text()).items() if v[0][:4]==days[0][:4] and v[0].replace('/','')<days[0]}
    previous=dest.read_text() if dest.exists() else ''
    def read(key,default):
        line='const '+key+'='
        return json.loads(previous.split(line,1)[1].split('\n')[0]) if line in previous else default
    archive=read('archive',{})
    races={x['code']:x for x in read('races',[]) if x['code'][:8] in days}
    previous_rows={x['code']:x for x in read('races',[])}
    base='https://www.keibalab.jp/db/race/'
    def tryfetch(url):
        try:return fetch(url)
        except subprocess.SubprocessError:return ''
    if not local and ('--check-source' in sys.argv or now.strftime('%Y%m%d')=='20261217'):
        path='https://race.netkeiba.com/race/'
        test=alternate.card(fetch(path+'shutuba_past.html?race_id=202609050411'),{},stats,'')
        assert test and len(test['field'])==18
        checked=alternate.result(fetch(path+'result.html?race_id=202609050411'),test)
        assert checked and checked['top']==[1,5,9]
        print('Secondary source verified: 18 runners, result 1-5-9',flush=True)
    for d in days:
        listing=(cache/('list'+d[-2:])).read_text() if local else tryfetch('https://race.netkeiba.com/top/race_list_sub.html?kaisai_date='+d)
        program=schedule(d,listing)
        for code,item in program.items():
            races.setdefault(code,item)['netid']=item['netid']
            if item.get('post') and not races[code].get('post'):races[code]['post']=item['post']
            races[code]['checked']=now.strftime('%m/%d %H:%M')
    if not all(any(k.startswith(d) for k in races) for d in days):raise SystemExit('Schedule missing')
    stamp=now.strftime('%Y%m%d%H%M')
    count=0
    fallback=[]
    print('Schedule:',len(races),'races. Rider records:',len(stats),flush=True)
    for code,rec in sorted(archive.items(),reverse=True):
        prev=rec.get('result')
        if prev and len(prev.get('order',{}))>=len(rec['field']):continue
        if local or not result_due(code,races.get(code,{}),stamp) or not re.fullmatch(r'\d{12}',code):continue
        if (now.date()-datetime.strptime(code[:8],'%Y%m%d').date()).days>5:continue
        result=None
        if not result and rec.get('netid'):
            result=alternate.result(tryfetch('https://race.netkeiba.com/race/result.html?race_id='+rec['netid']),rec)
        if not rec.get('netid'):result=finish(code,tryfetch(base+code+'/'),rec)
        if result and (not prev or (prev['top']==result['top'] and len(result.get('order',{}))>len(prev.get('order',{})))):
            rec['result']=dict(result,checked=now.strftime('%m/%d %H:%M'))
            print('Finished',code,result['top'],flush=True)
    for code in sorted(races):
        if not re.fullmatch(r'\d{12}',code):continue
        if code in archive and stamp>=archive[code].get('deadline',cutoff(races[code])):continue
        path=cache/'cards'/code
        if local and not path.exists():continue
        if not local and stamp>=(cutoff(races[code]) or code[:8]+'0000'):continue
        if not local and now.weekday()==3 and now.hour<17:
            if code[8:] in ('0611','0911'):
                trial=tryfetch(base+code+'/')
                if '特別登録</h2>' in trial:
                    provisional=parse(code,trial,stats)
                    if provisional and not provisional['ready']:races[code]=dict(provisional,netid=races[code].get('netid'))
            continue
        s=path.read_text() if local else tryfetch(base+code+'/umabashira.html')
        r=parse(code,s,stats)
        key=races[code].get('netid')
        if not local and key and not r:
            source=tryfetch('https://race.netkeiba.com/race/shutuba_past.html?race_id='+key)
            r=alternate.card(source,races[code],stats,now.strftime('%m/%d %H:%M'))
        if r and key:r.update(netid=key,post=races[code].get('post',''))
        if not r and not local and not races[code]['field'] and int(code[-2:])>=8:fallback.append(code)
        if r and (not races[code]['ready'] or r['ready'] or '新馬' in r['title']):
            r['post']=races[code].get('post','')
            races[code]=r
            count+=1
    print('Cards received:',count,flush=True)
    for code in fallback:
        s=tryfetch(base+code+'/')
        if '特別登録</h2>' in s:
            r=parse(code,s,stats)
            if r and not r['ready']:races[code]=r
    if not local and now.weekday() in (4,5) and not count and failures.get('www.keibalab.jp',0)>=3 and failures.get('race.netkeiba.com',0)>=3:
        raise SystemExit('Race card host unavailable')
    items=[races[k] for k in sorted(races)]
    market=read('arimaOdds',{})
    if arima.CODE in races and not local:
        market=arima.update(market,tryfetch)
    save(items,archive,previous_rows,market)
    print(len(items),len(stats),sum(len(r['field']) for r in items),count)

def prepare(r,archive,old,stamp):
    code=r['code']
    prior=archive.get(code)
    deadline=(prior or {}).get('deadline') or cutoff(r)
    if prior and ('result' in prior or stamp>=deadline):
        if old:return old
        raise ValueError('Missing saved card '+code)
    if not deadline or stamp>=deadline:
        r['ready']=False
        return r
    candidate={}
    if '新馬' in r['title']:
        r['ready']=False
        add_debut(r,candidate,stamp)
    elif r['ready']:
        candidate[code]=dict(lock(r,stamp),netid=r.get('netid'))
    if code not in candidate:return old if prior else r
    rec=candidate[code]
    rec['plans']=profile(r['field'])['plans']
    if prior and prior.get('field')==rec['field'] and prior.get('plans')==rec['plans']:
        rec['at']=prior['at']
    archive[code]=rec
    return r

def save(items,archive,previous_rows=None,market=None):
    timestamp=datetime.now(now.tzinfo).strftime('%Y%m%d%H%M')
    items=[prepare(r,archive,(previous_rows or {}).get(r['code']),timestamp) for r in items]
    scores={k:metrics(v) for k,v in archive.items()}
    dump=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    block=Path('tickets.html').read_text().replace('PAYLOAD',dump([[dict(field=r['field'],plans=archive[r['code']]['plans']) if r['ready'] else None for r in items],None]))
    dest.write_text(Path('template.html').read_text().replace('LASTCHECK',now.strftime('%m/%d %H:%M')).replace('ARIMAODDS',dump(market or {})).replace('RACEDATA',dump(items)).replace('ARCHIVEDATA',dump(archive)).replace('SCOREDATA',dump(scores)).replace('TICKETHTML',block))
if __name__=='__main__':main()
