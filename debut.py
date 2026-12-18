from record import lock,cutoff

def add_debut(r,archive,stamp):
    code=r['code']
    if '新馬' not in r['title'] or r['status']!='出馬表':return
    h=r['field']
    if len(h)<3 or not all(x[0] and x[1] for x in h) or len({x[0] for x in h})!=len(h):return
    saved=archive.get(code)
    if saved:
        if saved.get('method')=='debut':
            r.update(method='debut',ready=True,field=saved['snapshot'])
        return
    if stamp>=cutoff(r):return
    if sum(bool(x[7] and sum(x[7][1:])) for x in h)<3:return
    for x in h:
        c=x[7][1:] if x[7] else []
        x[5]=round(100*(c[0]+sum(c[:3])+8)/(2*(sum(c)+20)),2) if sum(c) else 0
    h.sort(key=lambda x:(-x[5],x[0]))
    r.update(ready=True,method='debut')
    archive[code]=dict(lock(r,stamp),netid=r.get('netid'),method='debut',snapshot=h)
