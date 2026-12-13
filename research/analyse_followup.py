"""Private offline analysis of follow-up. Run from the folder with plan-*.json."""
import json,csv,sys
from pathlib import Path
from collections import Counter,defaultdict
from statistics import mean
if not __debug__:sys.exit('Disable -O')
def write(name,fields,rows):
 with open(name+'.csv','w',encoding='utf8') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
def summary(d,m,l):
 for a,b in [('target','alternative'),('target','neither'),('alternative','neither')]:
  used=defaultdict(list);complete=defaultdict(list);bounds=[]
  for i in range(120):
   valid=[]
   for p in '01':
    for f in '01':
     def score(label):
      v=d[m,l,i,p,f,label]
      return None if v==None else int(v=='AB'[int(f)])
     x,y=score(a),score(b)
     if None not in (x,y):valid.append(x-y)
     bounds.append(((x or 0)-(1 if y==None else y),(1 if x==None else x)-(y or 0)))
   if valid:used[i//10].append(mean(valid))
   if len(valid)==4:complete[i//10].append(mean(valid))
  def agg(g):return mean(map(mean,g.values())) if g else ''
  n=sum(map(len,complete.values()))
  yield [m,l,a,b,sum(map(len,used.values())),n,agg(used),agg(complete),*map(mean,zip(*bounds)),'diagnostic' if n<60 else 'exploratory']
if '--test' in sys.argv:
 d=defaultdict(lambda:None)
 for i in range(120):
  for p in '01':
   for f in '01':
    for lab in ['target','alternative','neither']:d[0,'fr',i,p,f,lab]='AB'[int(f)] if lab=='target' else 'N'
 assert list(summary(d,0,'fr'))[0][4:10]==[120,120,1,1,1,1]
 d[0,'fr',0,'0','0','target']=None
 assert list(summary(d,0,'fr'))[0][5]==119
 print('Synthetic tests passed');sys.exit()
d={};count=Counter();seen=set();controls=defaultdict(dict);cost=0;obs=[]
for plan in sorted(Path('.').glob('plan-*.json')):
 req={r['custom_id']:r['params'] for r in json.load(open(plan,encoding='utf8'))['requests']}
 for row in map(json.loads,open('results/'+plan.stem+'.jsonl',encoding='utf8')):
  k=row['custom_id'];q=req.pop(k);tag,m,l,i,arm=k.split('-');z=row['result'];s=z['type'];v=None
  if s=='succeeded':
   msg=z['message'];assert msg['model']==q['model'] and msg['id'] not in seen;seen.add(msg['id'])
   u=msg['usage'];cost+=(1+int(m))*(u['input_tokens']+5*u['output_tokens'])/1e6
   if msg['stop_reason']!='end_turn':s=msg['stop_reason']
   else:
    try:
     x=json.loads(''.join(t['text'] for t in msg['content'] if t['type']=='text'))['answer']
     assert x in q['output_config']['format']['schema']['properties']['answer']['enum']
     if x=='?':s='abstain'
     else:s='tie' if x=='N' else 'usable';v=x
    except Exception:s='invalid'
  count[m,l,tag,arm,s]+=1;obs.append([k,s,v])
  if tag in ['repeat','reverse']:
   lab='alternative' if tag=='reverse' else 'target' if arm[-1]=='1' else 'neither'
   d[m,l,int(i),arm[1],arm[2],lab]=v
  elif tag.startswith('control'):controls[m,l,i,arm][tag]=v
 assert not req
assert len(d)==14400 and len(obs)==17187 and len(controls)==929
rows=[r for m,l in sorted(set(k[:2] for k in d)) for r in summary(d,m,l)]
write('contrasts','model_index language first second cases complete_cases difference complete_difference lower upper status',rows)
write('outputs','custom_id status value',obs)
write('coverage','model_index language component arm status count',[(*k,v) for k,v in sorted(count.items())])
write('paired_controls','model_index language case arm cap128 cap256 changed_if_both_usable',[(*k,x,y,int(x!=y) if None not in (x,y) else '') for k,z in controls.items() for x,y in [(z['control128'],z['control256'])]])
print(len(obs),'records',len(rows),'contrasts','scenario USD at assumed Sonnet 1/5 and Opus 2/10 per million input/output tokens, not billed cost',round(cost,4))
