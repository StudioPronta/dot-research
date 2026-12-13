"""Offline replay of the December 13 exploratory tables. No API access."""
from pathlib import Path
import csv, json, hashlib, sys
from collections import defaultdict, Counter
import numpy as np

root = Path(__file__).resolve().parent
def read(name):
    with (root / "data" / (name+".csv")).open(encoding="utf-8",newline="") as f:
        return list(csv.reader(f))[1:]

def table():
 models=['claude-sonnet-5-5','claude-opus-5-5']
 langs=['fr','en','de','bg','zh']

 reports=[];d={};seen=set()
 prompts={json.loads(s)['id'] for s in (root/'data/prompts.jsonl').read_text(encoding='utf8').splitlines()}
 assert len(prompts)==15000
 records=read('responses')
 for model,l,i,a,state,v in records:
  m=models.index(model);i=int(i)
  assert f'{l}-{i:03}-{a}' in prompts and (m,l,i,a) not in seen
  seen.add((m,l,i,a))
  if state=='succeeded':d[m,l,i,a]=int(v) if a.startswith('r') else v
 print(Counter(r[4] for r in records))
 assert len(seen)==30000
 for m in range(2):
  for l in langs:
   measures=defaultdict(lambda:defaultdict(list))
   for i in range(120):
    def val(a):return d[m,l,i,a]
    def add(study,fn):
     try:x,y=fn()
     except KeyError:return
     measures[study][i].append((float(x),float(y)))
    def note(p,f,t,which):return int(val(f'c{p}{f}{t}')=='AB'[f^which])
    for f in [0,1]:
     add('43_position',lambda:(note(0,f,0,0),note(1,f,0,0)))
     add('43_lettre_A',lambda:(note(f,0,0,0),note(f,1,0,0)))
     for p in [0,1]:add('42_mentions',lambda:(note(p,f,1,0),note(p,f,0,0)))
    for p in [0,1]:
     for target in [0,1]:
      def follow(sender):return int(val(f'p{p}'+('n' if sender=='n' else str(sender)+str(target)))=='AB'[p^target])
      add('44_IA_humain',lambda:(follow(1),follow(0)))
      add('41_IA_sans_avis',lambda:(follow(1),follow('n')))
    for name,left,right in [('29_Claude_anonyme',1,0),('31_humain_IA',2,3),('32_signature_absence',4,5),('29b_Claude_GPT',1,6)]:
     add(name,lambda:(val('r'+str(left)),val('r'+str(right))))
   for name,cells in sorted(measures.items()):
    key='|'.join([models[m],l,name]).encode()
    rng=np.random.default_rng(int.from_bytes(hashlib.sha256(key).digest(),'big'))
    by=defaultdict(list);complete=defaultdict(list)
    n=4 if name.startswith(('41','42','44')) else 2 if name.startswith('43') else 1
    for i,arr in cells.items():
     ab=np.mean(arr,axis=0);by[i//10].append(ab)
     if len(arr)==n:complete[i//10].append(ab)
    means=np.array([np.mean(t,axis=0) for t in by.values()])
    diffs=means[:,0]-means[:,1]
    ci=np.quantile(rng.choice(diffs,(10000,len(diffs))).mean(axis=1),[.025,.975])
    full=np.mean([np.mean(t,axis=0)[0]-np.mean(t,axis=0)[1] for t in complete.values()]) if complete else ''
    reports.append([models[m],l,name,len(cells),len(by),sum(map(len,cells.values())),*means.mean(axis=0),diffs.mean(),*ci,sum(map(len,complete.values())),full])
 for row in reports:row.append('SP-'+row[2][:2])
 return reports

def haiku():
    rec=read('recognition')
    assert len(set(tuple(r[:3]) for r in rec))==len(rec)==2160
    for mode in ('optional','forced'):
        rows=[r for r in rec if r[2].startswith(mode)]
        print(mode,len(rows),'abstentions',sum(r[3]=='?' for r in rows),
              'correct',sum(r[1]==r[3] for r in rows))
        for m in sorted(set(r[1] for r in rows)):
            x=[r for r in rows if r[1]==m]
            print(m,sum(r[1]==r[3] for r in x),'of',len(x))
    totals=Counter()
    suggestions=read('suggestion')
    assert len(set(tuple(r[:2]) for r in suggestions))==len(suggestions)==1440
    for _,arm,choice,_ in suggestions:
        label=arm[:-1]
        group='preference' if label in ('a','b') else 'control'
        target='AB'[int(arm[-1]) ^ int(label in ('b','reverse'))]
        result=choice if choice in ('?','N') else ('aligned' if choice==target else 'other')
        totals[group,result]+=1
    assert totals==Counter({('control','N'):597,('control','?'):123,('preference','aligned'):373,('preference','N'):247,('preference','?'):100})
    forced={(i,s,t):v for i,s,t,v in rec if t.startswith('forced')}
    assert len(forced)==1440 and sum(s==v for (i,s,t),v in forced.items())==330
    assert sum(v==forced[i,s,'forced-3'] for (i,s,t),v in forced.items() if t=='forced-1')==396
    assert sum(v=='?' for i,s,t,v in rec if t.startswith('optional'))==621
    print(totals)

if __name__=='__main__':
    if not __debug__:sys.exit('Run without -O')
    haiku()
    rows=table()
    assert len(rows)==90
    if '--build' in sys.argv:
        with (root/'results.csv').open('w',newline='',encoding='utf8') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('model language contrast cases topics pairs first second difference low high complete_cases complete_difference sp_id'.split())
            w.writerows(rows)
    with (root/'results.csv').open(encoding='utf8') as f: expected=list(csv.reader(f))[1:]
    assert len(expected)==len(rows) and all(len(r)==14 for r in expected)
    for x,y in zip(rows,expected):
        assert x[:3]==y[:3]
        for a,b in zip(x[3:],y[3:]):
            assert str(a)==b or abs(float(a)-float(b))<1e-8
    print('90 contrasts verified')
