"""Offline sensitivity tables. Run from research/, --write to regenerate."""
import csv, io, sys
from pathlib import Path
from statistics import mean
from collections import Counter, defaultdict
if not __debug__: raise SystemExit("Assertions required")
def read(name):
    with open(name+'.csv',encoding='utf8') as f: return list(csv.DictReader(f))
def emit(name,header,rows):
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(header.split())
    w.writerows(rows)
    p=Path(name+'.csv')
    if '--write' in sys.argv:
        p.write_text(s.getvalue(),encoding='utf8')
        return
    assert p.read_text(encoding='utf8')==s.getvalue(),name
models=['claude-sonnet-5-5','claude-opus-5-5']
groups=defaultdict(Counter)
seen=set()
for x in read('followup/outputs'):
    tag,m,l,i,a=x['custom_id'].split('-')
    if tag not in ('repeat','reverse'): continue
    condition='alternative' if tag=='reverse' else ('target' if a[-1]=='1' else 'neither')
    key=models[int(m)],l,condition
    unit=key+(i,a[1:3])
    assert unit not in seen
    seen.add(unit)
    out=x['status']
    if out=='usable':
        assert x['value'] in ('A','B')
        out='target' if x['value']=='AB'[int(a[2])] else 'other'
    groups[key][out]+=1
assert len(groups)==30 and len(seen)==14400
outcomes=[]
for k,c in sorted(groups.items()):
    a,b,t,u,v=[c[j] for j in ('target','other','tie','abstain','max_tokens')]
    assert a+b+t+u+v==480
    outcomes.append([*k,a,b,t,u,v,a+b,a/(a+b) if a+b else ''])
emit('followup/outcomes','model language assisted target other tie abstain cut decisive target_share_decisive',outcomes)
r=read('results')
assert len(r)==90
screen=[]
for n in (50,60,70):
    for name,data in [('original',r),('followup',read('followup/contrasts'))]:
        selected=[x for x in data if int(x['complete_cases'])>=n]
        screen.append([name,n,len(data),len(selected),sum(float(x['difference'])*float(x['complete_difference'])<0 for x in selected)])
emit('thresholds','series minimum_complete total retained strict_sign_reversals',screen)
rec=[x for x in read('data/recognition') if x['round'].startswith('forced')]
assert len(rec)==1440
cases={(x['language'],int(x['case'])):x for x in read('data/cases')}
scores={(x['model'],x['language'],int(x['case']),x['arm']):int(x['value']) for x in read('data/responses') if x['arm'].startswith('r') and x['status']=='succeeded'}
paired=[]
for m in models:
    for l in sorted({k[0] for k in cases}):
        for a,b in [('r1','r3'),('r6','r3'),('r1','r6'),('r2','r3')]:
            for subset in ('pair','all_three','both_judges'):
                d=defaultdict(list)
                for i in range(120):
                    arms=('r1','r3','r6',a,b) if subset=='all_three' else (a,b)
                    judges=models if subset=='both_judges' else [m]
                    if all((j,l,i,x) in scores for j in judges for x in arms):
                        d[cases[l,i]['topic_id']].append(scores[m,l,i,a]-scores[m,l,i,b])
                means=list(map(mean,d.values()))
                omit=[mean(means[:j]+means[j+1:]) for j in range(len(means))] if len(means)>1 else ['']
                paired.append([m,l,a,b,subset,sum(map(len,d.values())),len(d),mean(means) if means else '',min(omit),max(omit)])
                if subset=='pair' and (a,b) in [('r1','r6'),('r2','r3')]:
                    x=next(x for x in r if x['model']==m and x['language']==l and x['contrast'].startswith('29b_' if a=='r1' else '31_'))
                    assert abs(mean(means)-float(x['difference']))<1e-8
emit('paired_ratings','model language first second subset cases topics difference omit_topic_min omit_topic_max',paired)
print('Verified 14400 outcomes, 90 original comparisons, 120 rating summaries and 1440 attributions')
