"""Fixed regression checks only. Independent computations run separately."""
import hashlib,json,csv
from pathlib import Path
if not __debug__:raise SystemExit('Run without -O')
snap=json.loads(Path('review_baseline.json').read_text(encoding='utf8'))
for file,digest in snap['hashes'].items():
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==digest,file
with open('results.csv',encoding='utf8') as f:
    rows=[x for x in csv.DictReader(f) if x['sp_id']=='SP-41' and float(x['second'])]
assert len(rows)==1
r=rows[0]
assert r['language']=='bg' and 'opus' in r['model']
assert format(float(r['second']),'.2%') in Path('papers/influence.md').read_text(encoding='utf8')
print('Frozen baseline',snap['baseline'],'verified separately')
