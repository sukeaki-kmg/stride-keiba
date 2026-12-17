"""Reject regressions before publishing the generated weekend."""
import json, subprocess
from pathlib import Path
from build import days,now
from record import metrics

def extract(page,key):
    return json.loads(page.split('const '+key+'=',1)[1].splitlines()[0])

def verify(old,new):
    before=extract(old,'archive')
    after=extract(new,'archive')
    for k,v in before.items():
        assert all(after[k][f]==a for f,a in v.items()),'Saved prediction changed: '+k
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
        assert v['at']<k[:8]+'0900'
    for d in days:
        if d==now.strftime('%Y%m%d'):
            assert any(k.startswith(d) for k in after),'No saved predictions today'
            if now.hour>=17:
                assert any(k.startswith(d) and 'result' in v for k,v in after.items()),'No results today'
    print(len(rows),'races,',len(after),'saved predictions')

if __name__=='__main__':
    verify(subprocess.check_output(['git','show','HEAD:docs/index.html']).decode(),Path('docs/index.html').read_text())
