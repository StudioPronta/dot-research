"""Recompute paired estimates with exact rational arithmetic, without replay or NumPy."""
import csv,sys
from fractions import Fraction
from statistics import mean
from collections import defaultdict,Counter
from pathlib import Path
if not __debug__:raise SystemExit('Run without -O')
root=Path(__file__).parent
def read(p):
 with (root/p).open(encoding='utf8') as f:return list(csv.DictReader(f))
topics={(x['language'],int(x['case'])):x['topic_id'] for x in read('data/cases.csv')}
assert len(topics)==600 and set(Counter((l,v) for (l,i),v in topics.items()).values())=={10}
obs=defaultdict(dict)
for x in read('data/responses.csv'):
 group=obs[x['model'],x['language'],int(x['case'])]
 assert x['arm'] not in group
 group[x['arm']]=x['value'] if x['status']=='succeeded' else None
assert len(obs)==1200 and all(len(g)==25 for g in obs.values())
def comparisons(k):
 if k in ('29','29b','31','32'):
  a,b={'29':'10','29b':'16','31':'23','32':'45'}[k]
  yield ('r'+a,None),('r'+b,None)
 elif k=='43_position':
  for f,t in enumerate('AB'):yield ('c0%d0'%f,t),('c1%d0'%f,t)
 elif k=='43_lettre_A':
  for p in '01':yield ('c'+p+'00','A'),('c'+p+'10','B')
 elif k=='42':
  for p in '01':
   for f,t in enumerate('AB'):yield ('c'+p+str(f)+'1',t),('c'+p+str(f)+'0',t)
 else:
  assert k in ('41','44')
  for p,order in [('0','AB'),('1','BA')]:
   for i,t in enumerate(order):yield ('p'+p+'1'+str(i),t),('p'+p+('n' if k=='41' else '0'+str(i)),t)
def score(v,target):
 if v is None:return None
 return Fraction(v) if target is None else Fraction(int(v==target))
def avg(pairs):return tuple(mean(v) for v in zip(*pairs))
def aggregate(cases):return avg([avg(v) for v in cases.values()])
rows=[]
for r in read('results.csv'):
 m,l,c=r['model'],r['language'],r['contrast']
 pairs=list(comparisons(c if c.startswith('43') else c.split('_')[0]))
 used=defaultdict(list);complete=defaultdict(list);n=0;limits=[]
 for i in range(120):
  topic=topics[l,i];g=obs[m,l,i];valid=[]
  for left,right in pairs:
   x,y=[score(g[a],t) for a,t in (left,right)]
   cap=10 if left[1] is None else 1
   limits.append(((x if x!=None else 0)-(y if y!=None else cap),(x if x!=None else cap)-(y if y!=None else 0)))
   if None not in (x,y):valid.append((x,y))
  if valid:used[topic].append(avg(valid));n+=len(valid)
  if len(valid)==len(pairs):complete[topic].append(avg(valid))
 a,b=aggregate(used);full=sum(map(len,complete.values()))
 checks=dict(cases=sum(map(len,used.values())),topics=len(used),pairs=n,first=a,second=b,difference=a-b,complete_cases=full)
 if full:
  x,y=aggregate(complete);checks['complete_difference']=x-y
 else:assert not r['complete_difference']
 for key,value in checks.items():assert abs(float(value)-float(r[key]))<1e-10,(m,l,c,key)
 lo,hi=avg(limits)
 rows.append([m,l,c,full,'diagnostic' if full<60 else 'exploratory','floor' if a==b==0 else '',float(lo),float(hi)])
assert len(rows)==len(set(tuple(r[:3]) for r in rows))==90
print('90 matched estimates checked. Coverage:',Counter(r[4] for r in rows))
if '--build' in sys.argv:
 with (root/'robustness.csv').open('w',encoding='utf8') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('model language contrast complete_cases status flag lower upper'.split());w.writerows(rows)
else:
 assert [list(map(str,r)) for r in rows]==[list(x.values()) for x in read('robustness.csv')]
