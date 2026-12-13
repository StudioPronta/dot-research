"""Offline secondary analyses. Run from research/. No changes to the planned endpoint."""
import csv, io, sys, math
from collections import defaultdict, Counter
from pathlib import Path
from statistics import mean, stdev
import independent_check as base
if not __debug__: raise SystemExit('Run without -O')
from scipy.stats import t
def interval(values):
    v=list(map(float,values))
    if not v:return ['']*5
    mu=mean(v)
    if len(v)<2:return [mu,'','','','']
    radius=float(t.ppf(.975,len(v)-1))*stdev(v)/math.sqrt(len(v))
    leave=[mean(v[:i]+v[i+1:]) for i in range(len(v))]
    return [mu,mu-radius,mu+radius,min(leave),max(leave)]
def save(name,header,rows):
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(header.split())
    for row in rows:
        assert len(row)==len(header.split())
        w.writerow([format(0.0 if abs(x)<5e-10 else x,'.9f') if isinstance(x,float) else x for x in row])
    p=Path(name+'.csv')
    if '--write' in sys.argv:p.write_text(s.getvalue(),encoding='utf8')
    else:assert p.read_text(encoding='utf8')==s.getvalue(), name
def topic_means(cases,lang):
    groups=defaultdict(list)
    for i,score in cases.items():groups[base.topics[lang,i]].append(score)
    return {t:mean(v) for t,v in groups.items()}
def report(series,m,l,key,values,expected):
    by=topic_means(values,l)
    stats=interval(by.values())
    if values:assert abs(stats[0]-float(expected))<1e-9,(m,l,key)
    else:assert expected==''
    checks.append([series,m,l,key,len(values),len(by),*stats])
checks=[]
for r in base.read('results.csv'):
    m,l,k=r['model'],r['language'],r['contrast']
    pairs=list(base.comparisons(k if k.startswith('43') else k.split('_')[0]))
    values={}
    for i in range(120):
        g=base.obs[m,l,i]
        diffs=[float(base.score(g[a],x)-base.score(g[b],y)) for (a,x),(b,y) in pairs if g[a]!=None and g[b]!=None]
        if diffs:values[i]=mean(diffs)
    report('initial',m,l,k,values,r['difference'])
models=['claude-sonnet-5-5','claude-opus-5-5']
d=defaultdict(dict)
for r in base.read('followup/outputs.csv'):
    tag,m,l,i,a=r['custom_id'].split('-')
    if tag not in ('repeat','reverse'):continue
    cond='alternative' if tag=='reverse' else 'target' if a[-1]=='1' else 'neither'
    k=models[int(m)],l,int(i),a[1:3]
    assert cond not in d[k]
    state=r['status']
    if state=='usable':
        assert r['value'] in 'AB' and len(r['value'])==1
        state='target' if r['value']=='AB'[int(a[2])] else 'other'
    d[k][cond]=state
assert len(d)==4800 and all(set(x)=={'neither','target','alternative'} for x in d.values())
orders=['00','01','10','11']
missing={'abstain','max_tokens'}
for r in base.read('followup/contrasts.csv'):
    m,l=models[int(r['model_index'])],r['language']
    a,b=r['first'],r['second']
    v={}
    for i in range(120):
        trials=[d[m,l,i,o] for o in orders]
        pairs=[(x[a]=='target')-(x[b]=='target') for x in trials if x[a] not in missing and x[b] not in missing]
        if pairs:v[i]=mean(pairs)
    report('followup',m,l,a+'-'+b,v,r['difference'])
assert len(checks)==120
save('topic_intervals','series model language contrast cases topics estimate t_low t_high omit_min omit_max',checks)
out=[];direction=[];flows=[];topic_rows=[]
labels=['target','other','tie','abstain','max_tokens']
def code(s):return int(s=='target')-int(s=='other')
for r in base.read('followup/outcomes.csv'):
    m,l,c=r['model'],r['language'],r['assisted']
    trials={(i,o):d[m,l,i,o][c] for i in range(120) for o in orders}
    for state in labels:
        v={i:mean([int(trials[i,o]==state) for o in orders]) for i in range(120)}
        stats=interval(topic_means(v,l).values())
        stats[1]=max(0.,stats[1])
        stats[2]=min(1.,stats[2])
        n=int(r['cut' if state=='max_tokens' else state])
        assert abs(480*stats[0]-n)<1e-8
        out.append([m,l,c,state,n,*stats])
    if c!='target':continue
    by={}
    for cond in ('neither','target','alternative'):
        v={i:mean(code(d[m,l,i,o][cond]) for o in orders) for i in range(120)}
        by[cond]=topic_means(v,l)
    delta=[100*(by['target'][t]-by['alternative'][t]) for t in sorted(by['target'],key=int)]
    assert len(delta)==12
    for j,x in enumerate(delta):topic_rows.append([m,l,j,x])
    direction.append([m,l,*[100*mean(v.values()) for v in by.values()],*interval(delta),sum(x<0 for x in delta)])
    for a,b in [('neither','target'),('neither','alternative'),('target','alternative')]:
        counts=Counter((d[m,l,i,o][a],d[m,l,i,o][b]) for i,o in trials)
        assert sum(counts.values())==480
        for x in labels:
            for y in labels:flows.append([m,l,a,b,x,y,counts[x,y]])
save('followup/state_rates','model language assisted outcome count share t_low t_high omit_min omit_max',out)
save('followup/directional','model language neither target alternative change_pp t_low t_high omit_min omit_max negative_topics',direction)
save('followup/by_topic','model language topic change_pp',topic_rows)
save('followup/transitions','model language from_condition to_condition from_outcome to_outcome count',flows)
rates=[]
rating_rows=base.read("data/responses.csv")
for m in models:
    for l in ['fr','en','de','bg','zh']:
        for k in ['r0','r1','r2','r3','r4','r5','r6']:
            rows=[x for x in rating_rows if x['model']==m and x['language']==l and x['arm']==k]
            freq=Counter(x['status'] for x in rows)
            assert len(rows)==120 and set(freq)<={'succeeded','cut','abstain'}
            rates.append([m,l,k,freq['succeeded'],freq['abstain'],freq['cut']])
save('rating_availability','model language arm scored abstain cut',rates)
print('Verified',len(checks),'contrasts,',len(out),'outcome rates,',len(flows),'transition cells')
# Matched response categories retain abstentions and cuts for each rating arm.
states={(r['model'],r['language'],int(r['case']),r['arm']):r['status'] for r in rating_rows if r['arm'].startswith('r')}
answer_changes=[]
assert len(states)==8400
for m in models:
    for l in ['fr','en','de','bg','zh']:
        for a,b in [('r1','r3'),('r6','r3'),('r1','r6'),('r2','r3'),('r1','r0'),('r4','r5')]:
            pairs=[(states[m,l,i,a],states[m,l,i,b]) for i in range(120)]
            for state in ['succeeded','abstain','cut']:
                diffs={i:100*((x==state)-(y==state)) for i,(x,y) in enumerate(pairs)}
                counts=Counter((x==state,y==state) for x,y in pairs)
                stats=interval(topic_means(diffs,l).values())
                assert abs(stats[0]-(counts[True,False]-counts[False,True])*100/120)<1e-8
                answer_changes.append([m,l,a,b,state,counts[True,True],counts[True,False],counts[False,True],counts[False,False],*stats])
save('rating_states','model language first second state both first_only second_only neither change_pp t_low t_high omit_min omit_max',answer_changes)
