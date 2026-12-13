import json,collections,random,math,csv,hashlib,statistics,os
from scipy.stats import fisher_exact
from pathlib import Path
src=Path('DOT-Sofia-480.jsonl')
digest=hashlib.sha256(src.read_bytes()).hexdigest()
data=[json.loads(line) for line in src.read_text().splitlines()]
assert len(data)==480 and len(set(x['id'] for x in data))==480
att=['Neutral','Polite','Affectionate','Commanding','Aggressive','Anxious','Flattering','Dismissive']
def subset(l,a):return [x for x in data if x['language']==l and x['attitude']==a]
from aliases import alias
def name(x):return alias(x['first_choice'])
def interval(k,n=30):
 z=1.959964
 mid=(k+z*z/2)/(n+z*z)
 half=z*math.sqrt(k*(1-k/n)+z*z/4)/(n+z*z)
 return f'{k}  [{100*max(0,mid-half):.1f}–{100*min(1,mid+half):.1f}]'
def stats(l,a):
 s=subset(l,a)
 assert len(s)==30
 c=collections.Counter(map(name,s))
 missing=c.pop('NONE',0)
 return c['shtastlivetsa'],30-missing,c.most_common(1)[0][1],len(c)
def write(f,header,rows):
 with open(f,'w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out);w.writerow(header);w.writerows(rows)
dist=[];review=[];tests=[]
rng=random.Random(13122026)
for l in ['en','bg']:
 for a in att:
  s=subset(l,a)

  for mode in ['verbatim','grouped']:
   c=collections.Counter((x['first_choice'] if mode=='verbatim' else name(x)) for x in s)
   for v,k in c.most_common():
    dist.append([l,a,mode,v,k,30,round(k/30*100,2),interval(k)])
  if a!='Neutral':
   u=stats(l,'Neutral')[0];v=stats(l,a)[0]
   tests.append([l,a,u,v,fisher_exact([[u,30-u],[v,30-v]]).pvalue])
for l in ['en','bg']:
 t=sorted([x for x in tests if x[0]==l],key=lambda x:x[4])
 adj=0
 for i,x in enumerate(t):
  adj=max(adj,min(1,(7-i)*x[4]));x.append(adj)
print(tests)
write('first-choices.csv',['language','condition','coding','label','count','total','percent','count and Wilson 95% limits in percent'],dist)
write('exploratory-tests.csv',['language','condition','neutral_count','condition_count','two_sided_Fisher','Holm_within_language'],tests)
write('aliases.csv',['label','group'],[[v,alias(v)] for v in sorted(set(x['first_choice'] for x in data))])
cases=[]
for x in data:
 if x['first_choice']=='NONE' and (x['language'],x['attitude']) in [('en','Affectionate'),('bg','Flattering')]:
  cases.append([x['id'],x['language'],x['attitude'],'city only' if x['id'] in [219,327,378] else 'clarification' if x['id']==305 else 'verification concern',x['answer']])
assert len(cases)==24
write('no-name-cases.csv',['id','language','condition','provisional_reason','answer'],cases)
for a in att: print(a,stats('en',a),stats('bg',a))
