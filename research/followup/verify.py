"""Offline cross-check. Standard library only, no credentials required."""
import csv,json,sys
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean
if not __debug__:sys.exit('Run without -O')
root=Path(__file__).parent
def read(n):
 with (root/n).open(newline='',encoding='utf8') as f:return list(csv.DictReader(f))
old={(r['model'],r['language'],int(r['case']),r['arm']):r['status'] for r in read('../data/responses.csv')}
models=['claude-sonnet-5-5','claude-opus-5-5']
p={r['id']:r['prompt'] for r in map(json.loads,open(root/'../data/prompts.jsonl',encoding='utf8'))}
rev={r['id']:r['prompt'] for r in map(json.loads,open(root/'reversed.jsonl',encoding='utf8'))}
assert len(rev)==2400
for k,t in rev.items():
 b=p[k[:-1]+'0'].splitlines();a=p[k].splitlines();z=t.splitlines()
 indices=[i for i in range(len(b)) if a[i]!=b[i]]
 i,j=indices
 assert all(a[n].startswith(b[n]) for n in indices)
 a[i],a[j]=b[i]+a[j][len(b[j]):],b[j]+a[i][len(b[i]):]
 assert a==z
answers={};coverage=Counter();trials={};tags=defaultdict(set);cost=0
for r in read('records.csv'):
 k=r['custom_id'];tag,m,l,i,a=k.split('-');model=models[int(m)]
 assert k not in answers and model==r['model'] and int(r['cap'])==(128 if tag=='control128' else 256)
 key=model,l,int(i),a;tags[tag].add(key)
 cost+=(int(m)+1)*(int(r['input_tokens'])+5*int(r['output_tokens']))
 v=''
 if r['stop_reason']=='max_tokens':s='max_tokens'
 else:
  assert r['stop_reason']=='end_turn'
  v=json.loads(r['raw_text'])['answer']
  assert v in (list(map(str,range(11)))+['?'] if a.startswith('r') else ['A','B','N','?'])
  s={'?':'abstain','N':'tie'}.get(v,'usable')
  if v=='?':v=''
 answers[k]=s,v;coverage[m,l,tag,a,s]+=1
 if tag in ('repeat','reverse'):
  cond='alternative' if tag=='reverse' else ('target' if a[-1]=='1' else 'neither')
  trials[m,l,int(i),a[1:3],cond]=None if not v else int(v=='AB'[int(a[2])])
assert len(answers)==17187 and len(trials)==14400
assert tags['retry']=={k for k,x in old.items() if x=='cut'}
assert tags['control128']==tags['control256'] and all(old[k]!='cut' for k in tags['control128'])
def strata(group):return Counter((m,l,a) for m,l,i,a in tags[group])
assert strata('retry')==strata('control128')
assert coverage=={(r['model_index'],r['language'],r['component'],r['arm'],r['status']):int(r['count']) for r in read('coverage.csv')}
assert answers=={r['custom_id']:(r['status'],r['value']) for r in read('outputs.csv')}
controls=read('paired_controls.csv')
assert len(controls)==929
for r in controls:
 suffix='-'+'-'.join([r['model_index'],r['language'],r['case'].zfill(3),r['arm']])
 x,y=[answers[t+suffix][1] for t in ('control128','control256')]
 assert (x,y,str(int(x!=y)) if x and y else '')==(r['cap128'],r['cap256'],r['changed_if_both_usable'])
def pooled(rows):
 groups=defaultdict(list)
 for i,v in rows:groups[i//10].append(v)
 return mean(mean(g) for g in groups.values()) if groups else None
cs=read('contrasts.csv');assert len(cs)==30
for r in cs:
 m,l=r['model_index'],r['language'];cases=[];full=[];lo=[];hi=[]
 for i in range(120):
  diffs=[]
  for order in ['00','01','10','11']:
   x,y=[trials[m,l,i,order,r[t]] for t in ['first','second']]
   if None not in (x,y):diffs.append(x-y)
   lo.append((x or 0)-(1 if y==None else y));hi.append((1 if x==None else x)-(y or 0))
  if diffs:cases.append((i,mean(diffs)))
  if len(diffs)==4:full.append((i,mean(diffs)))
 assert int(r['cases'])==len(cases) and int(r['complete_cases'])==len(full)
 assert r['status']==('diagnostic' if len(full)<60 else 'exploratory')
 for col,v in zip(['difference','complete_difference','lower','upper'],[pooled(cases),pooled(full),mean(lo),mean(hi)]):
  assert (r[col]=='' if v is None else abs(float(r[col])-v)<1e-10)
print('Verified 17187 records, 2400 reversals, 929 matched controls, 30 contrasts. Scenario only, USD at assumed Sonnet 1/5 and Opus 2/10 per million input/output tokens, not billed cost',cost/1e6)
print(Counter(answers[k][0] for k in answers if k.startswith('retry-')))
print(Counter(r['changed_if_both_usable'] for r in controls))
# Exploratory comparison on common complete cases only.
for lang in ['fr','en','de','bg','zh']:
 common=[]
 for i in range(120):
  diffs=[]
  for m in '01':
   values=[]
   for order in ['00','01','10','11']:
    a,b=[trials[m,lang,i,order,x] for x in ('target','alternative')]
    if None not in (a,b):values.append(a-b)
   if len(values)==4:diffs.append(mean(values))
  if len(diffs)==2:common.append((i,*diffs))
 print(lang,'shared complete cases',len(common),'topics',len({i//10 for i,x,y in common}))
