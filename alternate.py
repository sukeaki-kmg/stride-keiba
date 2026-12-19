"""Secondary card and result parser. Never use partial starter lists."""
import re,html

def clean(s):
    return html.unescape(re.sub('<[^>]*>','',s)).strip()

def card(source,race,stats,stamp):
    title=re.search(r'<title>(.*?)</title>',source,re.S)
    if not title or '5走' not in title[1]:return
    size=re.search(r'<span>\s*(\d+)頭</span>',source)
    field=[]
    for row in re.findall(r'<tr class="HorseList[^"]*" id="tr_.*?</tr>',source,re.S):
        cells=re.findall(r'<td[^>]*>(.*?)</td>',row,re.S)
        if len(cells)<4:return
        f,n=map(clean,cells[:2])
        name=re.search(r'class="Horse02">.*?<a[^>]+>(.*?)</a>',row,re.S)
        if not name or not n.isdecimal() or not f.isdecimal():return
        jockey=re.search(r'/jockey/result/recent/(\d+)[^>]*>(.*?)</a>',row,re.S)
        rec=stats.get(int(jockey[1])) if jockey else None
        rider=clean(jockey[2]) if jockey else '未定'
        pop=re.search(r'id="ninki-[^"]+">(\d+)',row)
        form=[int(x) for x in re.findall(r'<span class="Num">(\d+)</span>',row)[:3] if int(x)>0]
        score=round(100*(sum(1/v for v in form)+0.5)/(len(form)+1),2) if form else 0
        field.append([int(n),int(f),clean(name[1]),int(pop[1]) if pop else 0,form,score,rider,rec,''])
    if not size or len(field)!=int(size[1]) or not field or len({x[0] for x in field})!=len(field):return
    field.sort(key=lambda x:(-x[5],x[0]))
    return dict(race,field=field,status='出馬表',ready=sum(bool(x[5]) for x in field)>=3,stamp=stamp,via='netkeiba')

def result(source,rec):
    names={x[0]:x[2] for x in rec['field']}
    started=[]
    ranks={}
    order={}
    for row in source.split('</tr>'):
        if 'HorseNameSpan' not in row:continue
        cells=re.findall(r'<td[^>]*>(.*?)</td>',row,re.S)
        if len(cells)<4:continue
        pos,frame,num=map(clean,cells[:3])
        name=re.search(r'class="HorseNameSpan">([^<]+)',row)
        if not name or not num.isdigit() or names.get(int(num))!=clean(name[1]):continue
        order[num]=pos
        if pos.isdigit() or pos in ('中止','失格','中','失'):started.append(int(num))
        if pos.isdigit():ranks.setdefault(int(pos),[]).append(int(num))
    if all(len(ranks.get(i,[]))==1 for i in (1,2,3)):
        top=[ranks[i][0] for i in (1,2,3)]
        pay=payouts(source)
        if str(top[0]) not in pay[0] or '-'.join(map(str,top)) not in pay[7]:return
        return dict(top=top,started=sorted(set(started)),order=order,payout=pay)

def payouts(source):
    data=[]
    for i,typ in enumerate(('Tansho','Fukusho','Wakuren','Umaren','Wide','Umatan','Fuku3','Tan3')):
        row=re.search(r'<tr class="'+typ+r'">(.*?)</tr>',source,re.S)
        m=re.search(r'<td class="Result">(.*?)</td>.*?<td class="Payout">(.*?)</td>',row[1],re.S) if row else None
        paid={}
        if m:
            nums=list(map(int,re.findall(r'<span>\s*(\d+)\s*</span>',m[1])))
            amounts=[int(v.replace(',','')) for v in re.findall(r'([0-9,]+)円',m[2])]
            size=[1,1,2,2,2,2,3,3][i]
            if len(nums)==size*len(amounts):
                for j,amount in enumerate(amounts):
                    ns=nums[size*j:size*(j+1)]
                    if i not in (5,7):ns.sort()
                    paid['-'.join(map(str,ns))]=amount
        data.append(paid)
    return data
