"""Cross-wave unlabelled prompts, same model and arm, different batch and cap."""
from pathlib import Path
import csv,io,sys
from collections import defaultdict, Counter
if not __debug__:raise SystemExit('Run without -O')
def rows(name):
    with open(name+'.csv',encoding='utf8') as f:yield from csv.DictReader(f)
old={(x['model'],x['language'],int(x['case']),x['arm']):('cut' if x['status']=='cut' else x['value']) for x in rows('data/responses')}
by=defaultdict(Counter)
seen=set()
for x in rows('followup/outputs'):
    tag,m,l,i,a=x['custom_id'].split('-')
    if tag!='repeat' or a[-1]!='0':continue
    assert a in ('c000','c010','c100','c110')
    model=['claude-sonnet-5-5','claude-opus-5-5'][int(m)]
    key=model,l,int(i),a
    assert key not in seen
    seen.add(key)
    before=old[key]
    after={'max_tokens':'cut','abstain':'?'}.get(x['status'],x['value'])
    assert {before,after}<={'A','B','N','?','cut'}
    c=by[model,l]
    c['pairs']+=1
    if 'cut' in (before,after):
        c['cut_either']+=1
        continue
    c['compared']+=1
    c['change']+=before!=after
    c['opposite']+={before,after}=={'A','B'}
    c['abstention_change']+=(before=='?')!=(after=='?')
assert len(seen)==4800 and len(by)==10
s=io.StringIO()
w=csv.writer(s,lineterminator='\n')
fields='pairs cut_either compared change opposite abstention_change'.split()
w.writerow(['model','language','initial_cap','repeat_cap',*fields,'change_pct'])
for (m,l),c in sorted(by.items()):
    assert c['pairs']==480 and c['compared']+c['cut_either']==480
    w.writerow([m,l,128,256,*[c[k] for k in fields],format(100*c['change']/c['compared'],'.3f')])
p=Path('followup/repeat_unlabelled.csv')
if '--write' in sys.argv:p.write_text(s.getvalue(),encoding='utf8')
else:assert p.read_text(encoding='utf8')==s.getvalue()
print(sum(by.values(),Counter()))
