"""Private verification only. No network, identifiers or raw text in output."""
import csv,json,sys,hashlib
from pathlib import Path
from collections import Counter
if not __debug__:raise SystemExit('Do not use -O')
root=Path(__file__).parent
src=Path(sys.argv[1])
prompts={r['id']:r['prompt'] for r in map(json.loads,open(root/'data/prompts.jsonl',encoding='utf8'))}
expected={(x['model'],x['language'],int(x['case']),x['arm']):(x['status'],x['value']) for x in csv.DictReader(open(root/'data/responses.csv',encoding='utf8'))}
counts=Counter();seen=set();ids=set();out=[]
for file in sorted((src/'results').glob('*.jsonl')):
 reqs={x['custom_id']:x['params'] for x in json.load(open(src/'batches'/file.with_suffix('.json').name,encoding='utf8'))['requests']}
 for row in map(json.loads,open(file,encoding='utf8')):
  cid=row['custom_id'];q=reqs.pop(cid);msg=row['result']['message']
  assert msg['id'] not in ids
  ids.add(msg['id'])
  _,lang,i,arm=cid.split('-');key=(msg['model'],lang,int(i),arm)
  assert key not in seen and q['model']==msg['model'] and q['max_tokens']==128 and 'system' not in q
  seen.add(key)
  assert q['messages']==[dict(role='user',content=prompts[cid[2:]])]
  stop=msg['stop_reason'];assert stop in ('end_turn','max_tokens')
  value='' if stop=='max_tokens' else str(json.loads(''.join(x['text'] for x in msg['content'] if x['type']=='text'))['answer'])
  state='cut' if stop=='max_tokens' else 'abstain' if value=='?' else 'succeeded'
  assert (state,value)==expected[key],(key,state,value,expected[key])
  counts[msg['model'],stop]+=1
  out.append([*key,stop,msg['usage']['input_tokens'],msg['usage']['output_tokens']])
 assert not reqs
assert len(seen)==len(expected)==30000
print(counts)
if '--metadata' in sys.argv:
 with open(root/'data/stop_counts.csv','w',encoding='utf8') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('model language case arm stop_reason input_tokens output_tokens'.split());w.writerows(sorted(out))
