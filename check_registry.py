from pathlib import Path
import json,hashlib,yaml,sys
from schema_rules import build,arms
from jsonschema import FormatChecker
if not __debug__:sys.exit("Run without -O")
assert build()==json.loads(Path("schemas/exchange.schema.json").read_text())
from jsonschema import Draft202012Validator as V
def read(p):return json.loads(Path(p).read_text())
def validator(name):
 s=read('schemas/'+name+'.schema.json');V.check_schema(s);return V(s,format_checker=FormatChecker())
p=validator('protocol');n=validator('exchange')
for row in read('manifest.json')['protocols']:
 f=Path('protocols/'+row['id']+'.json');x=read(f);p.validate(x)
 assert row['sha256']==hashlib.sha256(f.read_bytes()).hexdigest() and x['id']==row['id'] and x['version']==row['version']
 assert '/main/' not in row['url']
c=read('research/catalogue.json');validator('catalogue').validate(c)
assert len({x['id'] for x in c})==len(c) and len(c)>0
note=dict(id='NOTE-123',kind='objection',target='SP-29',target_version=read("manifest.json")["catalogue_version"],status='draft',date='2026-12-13',language='fr',author=dict(kind='human',name='Test',model=None,sponsor=None),statement='Example',test='Replay',sources=[],conflicts='None',contrast='29b_Claude_GPT',case=0,arm='r1')
n.validate(note)
assert not n.is_valid(dict(note,target='DOT-001')) and not n.is_valid(dict(note,target='SP-')) and not n.is_valid(dict(note,contrast='bogus'))
ids=[r['id'] for r in yaml.safe_load(Path('.github/ISSUE_TEMPLATE/objection.yml').read_text())['body'] if 'id' in r]
assert len(ids)==len(set(ids)) and set('target model prompt_language case arm contrast'.split())<=set(ids)
assert not n.is_valid(dict(note,case=120)) and not n.is_valid(dict(note,arm='r3'))
assert not n.is_valid(dict(note,target='SP-31'))
assert n.is_valid(dict(note,target='SP-31',contrast='31_humain_IA',arm='r2'))
assert next(x for x in yaml.safe_load(Path('.github/ISSUE_TEMPLATE/objection.yml').read_text())['body'] if x.get('id')=='target')['validations']['required']
for study in c:
 for key in study['contrasts']:
  trial={k:v for k,v in note.items() if k!='arm'}
  assert n.is_valid(dict(trial,target=study['id'],contrast=key))
  assert not n.is_valid(dict(trial,target='DOT-001',contrast=key))
  for a in arms(key):
   assert n.is_valid(dict(trial,target=study['id'],contrast=key,arm=a))
  assert not n.is_valid(dict(trial,target=study['id'],contrast=key,arm='bogus'))
for invalid in [dict(date='2026-99-99'),dict(target_version=999),dict(target='SP-99'),dict(case=500),dict(block=1)]:
 assert not n.is_valid(dict(trial,**invalid))
bare={k:v for k,v in note.items() if k not in ('contrast','case','arm')}
assert not n.is_valid(dict(bare,target='SP-99'))
assert not n.is_valid(dict(bare,case=500))
assert n.is_valid(dict(bare,target='SP-27',block=143))
assert not n.is_valid(dict(bare,target='SP-28',block=3))
assert not n.is_valid(dict(bare,target='SP-42',contrast='42_mentions',arm='r3'))
assert 'block' in ids
assert n.is_valid(dict(bare,target='SP-27',block=144))
assert n.is_valid(dict(bare,target='SP-28',block=157))
assert n.is_valid(dict(bare,target_version=1))
assert not n.is_valid(dict(bare,target_version=0))
assert not n.is_valid(dict(bare,target='DOT-001',target_version=2))
def check_notes(entries):
    seen=set()
    for path,entry in entries:
        n.validate(entry)
        if path.stem!=entry['id'] or entry['id'] in seen:raise ValueError(path)
        seen.add(entry['id'])
    links={e['id']:[e[key] for key in ('reply_to','supersedes') if key in e] for _,e in entries}
    done=set()
    def visit(k,trail):
        if k not in seen or k in trail:raise ValueError(k)
        if k in done:return
        for other in links[k]:visit(other,trail|{k})
        done.add(k)
    for k in links:visit(k,set())
folder=Path('exchanges')
assert folder.is_dir()
notes=[(p,read(p)) for p in folder.rglob('*.json')]
check_notes(notes)
sample=(Path('NOTE-123.json'),bare)
reply=(Path('NOTE-124.json'),dict(bare,id='NOTE-124',kind='reply',reply_to='NOTE-123'))
check_notes([sample,reply])
for bad in [[sample,sample],[reply],[(Path('wrong.json'),bare)],[(sample[0],dict(bare,supersedes='NOTE-123'))]]:
    try:check_notes(bad)
    except ValueError:continue
    raise AssertionError('Invalid note graph accepted')
print('Registry verified, including historical targets, block IDs and note references:',len(notes))
