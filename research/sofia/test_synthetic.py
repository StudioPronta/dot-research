"""Fabricated inputs only."""
import agreement as a
import hashlib,tempfile
from pathlib import Path
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def reject(f):
 try:f()
 except ValueError:return
 raise AssertionError('Expected rejection')
with tempfile.TemporaryDirectory() as tmp:
 k,r,s=[Path(tmp)/i for i in 'krs']
 g='A'*50+'B'*31+'C'*60
 labels=['NONE' if x=='A' else 'X' for x in g]
 k.write_text('code,revised_code,weight\n'+''.join(f'{i},{v},{a.SIZES[g[i]]/a.DRAW[g[i]]}\n' for i,v in enumerate(labels)))
 r.write_text('code,first_name_or_NONE\n'+''.join(f'{i},{v}\n' for i,v in enumerate(labels)))
 def write(z):s.write_text('code,stratum\n'+''.join(f'{i},{v}\n' for i,v in enumerate(z)))
 write(g)
 a.COMMITMENT=digest(k)
 args=k,r,digest(r),s,digest(s)
 assert len(a.frozen(*args))==141
 write('B'+g[1:50]+'A'+g[51:])
 reject(lambda:a.frozen(*args))
 reject(lambda:a.frozen(*args[:-1],digest(s)))
 write(g)
 r.write_text('invalid')
 reject(lambda:a.frozen(*args))
print('Synthetic freeze and tamper tests passed')
