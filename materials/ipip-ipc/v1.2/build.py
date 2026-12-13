"""Python 3.9+. Run within the published repository. No network or AI calls."""
from pathlib import Path
import json,csv,hashlib,sys,secrets,random,io
here=Path(__file__).resolve().parent
old=here.parent/'2026-12-13'
def read(p):return p.read_text(encoding='utf8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(old/'SHA256SUMS')=='862c010ededea9f6971753fdbb3f210dbfbec1b12c3d85d46f668fe304024f12'
for r in read(old/'SHA256SUMS').splitlines():
 h,f=r.split();assert sha(old/f)==h,f
prior=here.parent/'v1.1'
assert sha(prior/'SHA256SUMS')=='970b1dd82ae0c94b251685637c8add0542c50b2a822a09c2b555280fd49703ed'
for r in read(prior/'SHA256SUMS').splitlines():
 h,f=r.split();assert sha(prior/f)==h,f
styles=json.loads(read(old/'styles.json'))
qs=json.loads(read(old/'templates.json'))
codes=[a['code'] for a in styles]+['T01']
labels={v[0]:v for v in (r.split('|') for r in read(here/'reader.txt').splitlines())}
data={}
for r in read(here/'prompts.txt').splitlines():
 v=r.split('|')
 if len(v)==1:
  lang=v[0];assert lang not in data;data[lang]={'T00':''};continue
 assert len(v)==6 and v[0] in codes
 for j,text in enumerate(v[1:],1):
  assert text not in data[lang].values() and text==text.strip() and '  ' not in text
  assert text.endswith(('。','？') if lang=='zh' else ('.','?'))
  if lang=='zh':assert all(0x4e00<=ord(ch)<=0x9fff for ch in text[:-1])
  assert (len(text)-1==j+4 if lang=='zh' else len(text.split(" "))==j+2),(lang,text)
  assert not any(n['name'] in text.split() for n in styles)
  data[lang][v[0]+'-'+str(j)]=text
assert sorted(data)==sorted(labels)==sorted(qs['languages']) and len(data)==7
def table(rows):
 s=io.StringIO();csv.writer(s,lineterminator='\n').writerows(rows);return s.getvalue().encode('utf8')
catalog=[['language','condition','prefix','codepoints','length_unit','units','matched_control','theoretical_degrees']]
for l,items in data.items():
 assert len(items)==46 and len(labels[l])==23
 for c,t in items.items():
  ctrl='T01-'+c[-1] if c[:2] in codes[:8] else ''
  angle=next((x['degrees'] for x in styles if x['code']==c[:2]),'')
  catalog.append([l,c,t,len(t),'Han' if l=='zh' else 'ASCII_space_units',max(0,len(t)-1) if l=='zh' else len(t.split(" ")),ctrl,angle])
if sys.argv[1:]==['--catalog']:
 sys.stdout.buffer.write(table(catalog));sys.exit()
assert (here/'catalog.csv').read_bytes()==table(catalog)
for r in read(here/'SHA256SUMS').splitlines():
 h,f=r.split();assert sha(here/f)==h,f
print('322 entries verified. Versions 1.0 and 1.1 verified.')
if len(sys.argv)==1:sys.exit()
assert len(sys.argv)==3 and sys.argv[1]=='--private'
out=Path(sys.argv[2]).resolve()
assert not any((d/'.git').exists() for d in [out,*out.parents])
out.mkdir(parents=True,exist_ok=False,mode=0o700)
key=[['form','trial','language','condition','scenario_index_0','text_sha256']]
seed=secrets.token_hex(32);(out/'seed.txt').write_text(seed)
rng=random.Random(seed)
for l,items in data.items():
 folder=out/l;folder.mkdir()
 order=list(items);rng.shuffle(order)
 questions=qs['languages'][l]['questions']
 idx=[i for i in range(50) if i not in (19,29,39,49)]
 rng.shuffle(idx);seen=set()
 for r in range(46):
  form=l+'-'+('%016x'%rng.getrandbits(64));payload=[]
  for j,c in enumerate(order):
   n=idx[(j+r)%46];trial='%016x'%rng.getrandbits(64)
   text=(items[c]+' ' if items[c] else '')+questions[n][0]
   payload.append([trial,text]);seen.add((c,n))
   key.append([form,trial,l,c,n,hashlib.sha256(text.encode()).hexdigest()])
  rng.shuffle(payload)
  block=json.dumps([labels[l],form,payload],ensure_ascii=False).replace('<','\\u003c')
  (folder/(form+'.html')).write_text(read(here/'form.html').replace('LANGUAGE',l).replace('PAYLOAD',block),encoding='utf8')
 assert len(seen)==46*46
assert len(set(r[1] for r in key))==len(key)==14813
(out/'private-key.csv').write_bytes(table(key))
print('322 anonymous forms generated. 14,812 planned ratings. No participants contacted.')
