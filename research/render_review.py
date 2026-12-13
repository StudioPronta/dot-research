"""Generate and verify secondary tables in the articles from the checked extracts."""
import csv,sys
from pathlib import Path
def read(p):
    with open(p+'.csv',encoding='utf8') as f:return list(csv.DictReader(f))
def section(p,title,s):
    p=Path(p)
    raw=p.read_text(encoding='utf8')
    left,right='<!-- '+title+' -->','<!-- end '+title+' -->'
    assert raw.count(left)==raw.count(right)==1
    updated=raw.split(left)[0]+left+'\n'+s.strip()+'\n'+right+raw.split(right)[1]
    if '--write' in sys.argv:p.write_text(updated,encoding='utf8')
    else:assert raw==updated,p
def label(m):return m.split('-')[1].title()
def num(x):return f'{float(x):+.2f}' if abs(float(x))>=.005 else '0.00'
rates={(x['model'],x['language'],x['assisted']):int(x['decisive'])/480 for x in read('followup/outcomes')}
rows=['| Judge | Language | No label | Target AI | Other AI | Change | Topic interval |','|---|---|---:|---:|---:|---:|---:|']
for r in read('followup/directional'):
    fields=[label(r['model']),r['language']]
    for key in ('neither','target','alternative'):
        rate=rates[r['model'],r['language'],key]
        fields.append(f'{num(r[key])} ({rate:.1%})')
    fields.extend([num(r['change_pp']),num(r['t_low'])+' to '+num(r['t_high'])])
    rows.append('| '+' | '.join(fields)+' |')
assert len(rows)==12
section('followup/README.md','direction','\n'.join(rows))
rows=['| Judge | Language | Contrast | Available pairs (n) | Common cases (n) |','|---|---|---|---:|---:|']
data={(r['model'],r['language'],r['first'],r['second'],r['subset']):r for r in read('paired_ratings')}
for m,l in sorted({k[:2] for k in data}):
    common=[]
    for i,j,name in [('r1','r3','Claude − AI'),('r6','r3','ChatGPT − AI'),('r1','r6','Claude − ChatGPT')]:
        a,b=[data[m,l,i,j,k] for k in ['pair','all_three']]
        assert int(a['cases'])>=int(b['cases'])
        common.append(b)
        fields=[label(m),l,name]+[num(x['difference'])+' ('+x['cases']+')' for x in (a,b)]
        rows.append('| '+' | '.join(fields)+' |')
    assert len({(x['cases'],x['topics']) for x in common})==1
    a,b,c=[float(x['difference']) for x in common]
    assert abs(a-b-c)<1e-8
assert len(rows)==32
section('papers/authorship.md','labels','\n'.join(rows))
rates={(r['model'],r['language'],r['arm']):int(r['cut']) for r in read('rating_availability')}
rows=['| Judge | Corpus | Verified label | Absent label |','|---|---|---:|---:|']
for m,l in sorted({k[:2] for k in rates}):
    rows.append('| '+' | '.join([label(m),l]+[f'{n}/120 ({n/120:.1%})' for n in (rates[m,l,'r4'],rates[m,l,'r5'])])+' |')
section('papers/provenance.md','cuts','\n'.join(rows))
