"""Reject regressions before publishing the generated weekend."""
import json, subprocess
from pathlib import Path
from build import days,now
from record import metrics,cutoff

def extract(page,key):
    return json.loads(page.split('const '+key+'=',1)[1].splitlines()[0])

def verify(old,new):
    before=extract(old,'archive')
    after=extract(new,'archive')
    clock=__import__('datetime').datetime.now(now.tzinfo).strftime('%Y%m%d%H%M')
    prior={r['code']:r for r in extract(old,'races')}
    current={r['code']:r for r in extract(new,'races')}
    for k,v in before.items():
        assert k in after
        deadline=v.get('deadline') or cutoff(current.get(k,{}))
        if deadline and clock<deadline and 'result' not in v:
            assert after[k]['deadline']==deadline
            continue
        if k in current:assert current[k]['field']==prior[k]['field']
        assert all(after[k][f]==a for f,a in v.items() if f!='result'),'Saved prediction changed: '+k
        if 'result' in v:
            old_res=v['result']
            updated=after[k]['result']
            assert old_res['top']==updated['top'] and old_res.get('payout')==updated.get('payout')
            assert all(updated['order'].get(n)==pos for n,pos in old_res.get('order',{}).items())
    assert extract(new,'scores')==json.loads(json.dumps({k:metrics(v) for k,v in after.items()}))
    rows=extract(new,'races')
    codes={r['code'] for r in rows}
    assert len(codes)==len(rows) and {c[:8] for c in codes}==set(days)
    for prefix in {c[:10] for c in codes}:
        assert {prefix+f'{i:02}' for i in range(1,13)}<=codes,'Incomplete meeting: '+prefix
    for r in rows:
        k=r['code']
        if r['ready']:
            nums=[x[0] for x in r['field']]
            assert all(nums) and len(set(nums))==len(nums) and k in after,k
    for k,v in after.items():
        assert v['at']<v.get('deadline',k[:8]+'0900')
    for d in days:
        if d==now.strftime('%Y%m%d'):
            assert any(k.startswith(d) for k in after),'No saved predictions today'
            if now.hour>=17:
                assert any(k.startswith(d) and 'result' in v for k,v in after.items()),'No results today'
    print(len(rows),'races,',len(after),'saved predictions')

if __name__=='__main__':
    verify(subprocess.check_output(['git','show','HEAD:docs/index.html']).decode(),Path('docs/index.html').read_text())
