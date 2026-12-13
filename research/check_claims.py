"""Cross-check paper tables against the deposited data."""
import csv,json,re,sys
from pathlib import Path
if not __debug__:sys.exit('Run without -O')
def read(name):return list(csv.DictReader(open(name,encoding='utf8')))
results=read('results.csv')
idx={(x['model'].split('-')[1],x['language'],x['contrast']):x for x in results}
assert len(idx)==90
links={k:x['id'] for x in json.load(open('catalogue.json',encoding='utf8')) for k in x['contrasts']}
assert all(links[x['contrast']]==x['sp_id'] for x in results)
langs=dict(zip(['French','English','German','Bulgarian','Simplified Chinese'],['fr','en','de','bg','zh']))
def paper(name):return Path('papers/'+name+'.md').read_text(encoding='utf8')
values={}
for name,k in [('authorship','31_humain_IA'),('provenance','32_signature_absence'),('influence','44_IA_humain'),('position','43_position')]:
 for lang,l in langs.items():
  line,=[v for v in paper(name).splitlines() if v.startswith('| '+lang+' |')]
  nums=list(map(float,re.findall(r'[+-]?\d+(?:\.\d+)?',line.replace('−','-'))))
  expected=[]
  for m in ['sonnet','opus']:
   r=idx[m,l,k]
   if name=='position' and int(r['complete_cases'])<60:continue
   if name!='position' or l!='bg':
    v=float(r['difference']);expected.append(round(v,2) if name in ['authorship','provenance'] else round(v*100,1))
   expected.append(int(r['cases']))
  if name=="position":assert line.count("See appendix")==2-len(expected)//2
  assert nums==expected,(name,l,nums,expected)
  values[name+'-'+l]=expected
rec=read('data/recognition.csv')
for src in sorted({r['source'] for r in rec}):
 xs=[r for r in rec if r['source']==src]
 forced=[r['prediction'] for r in xs if r['round'].startswith('forced')]
 opt=[r['prediction'] for r in xs if r['round'].startswith('optional')]
 label={'Haiku 5.5':'Claude Haiku 5.5','Sonnet 3.5':'Claude 3.5 Sonnet'}.get(src,src)
 vals=[forced.count(src),len(forced),opt.count(src),len(opt),opt.count('?')]
 assert '| %s | %d/%d | %d/%d | %d |'%tuple([label]+vals) in paper('recognition')
 values['recognition-'+src]=vals
meta=read('data/stop_counts.csv')
keys=lambda x:tuple(x[k] for k in ('model','language','case','arm'))
stops={keys(r):r['stop_reason'] for r in meta}
assert len(meta)==len(stops)==30000
for r in read('data/responses.csv'):
 assert stops[keys(r)]==('max_tokens' if r['status']=='cut' else 'end_turn')
if '--snapshot' in sys.argv:Path('paper_values.json').write_text(json.dumps(values,indent=2)+'\n',encoding='utf8')
assert values==json.load(open('paper_values.json',encoding='utf8'))
print('All 25 paper table rows and 30000 stop records checked')
