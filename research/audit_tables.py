"""Descriptive audit. Run from research/ with Python 3."""
import csv, collections, statistics, pathlib
def read(name):
 with open(name+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
rows=read('data/responses')
d={(r['model'],r['language'],int(r['case']),r['arm']):r['value'] if r['status']=='succeeded' else None for r in rows}
assert len(d)==len(rows)==30000
counts=collections.defaultdict(collections.Counter)
for r in rows:counts[r['model'],r['language'],r['arm']][r['status']]+=1
with open('coverage.csv','w',encoding='utf8') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['model','language','arm','usable','abstain','cut'])
 for k,c in sorted(counts.items()):
  assert sum(c.values())==120
  w.writerow([*k,c['succeeded'],c['abstain'],c['cut']])
rec=[r for r in read('data/recognition') if r['round'].startswith('forced')]
names=sorted({r['source'] for r in rec})
mat=collections.Counter((r['source'],r['prediction']) for r in rec)
total=[sum(mat[a,b] for a in names) for b in names]
assert sum(total)==len(rec)==1440 and sum(mat[a,a] for a in names)==330
assert all(sum(mat[a,b] for b in names)==288 for a in names)
def table(headers,lines):
 return '\n'.join('| '+' | '.join(map(str,row))+' |' for row in [headers,['---']*len(headers),*lines])
s=['# Sensitivity and coverage','[Counts for all 250 arms](coverage.csv). Each row covers 120 requests. An abstention and an output cut are distinct. Neither enters the original matched analysis.','## Forced attribution','Rows are true sources. Columns are guesses. Two orders per text.',table(['Actual',*names],[[a,*[mat[a,b] for b in names]] for a in names]+[['Total',*total]]),'Balanced true classes imply expected agreement 0.20. Cohen’s kappa is 0.0365. The suffixes in forced-1 and forced-3 indicate list rotations of +1 and +3 modulo five relative to the optional order. The archived follow-up plan specifies exactly those offsets and shuffles 1,440 requests with seed 429. No +2 condition was scheduled.']
res=read('results')
cases={(r['language'],int(r['case'])):r['drafted_by'] for r in read('data/cases')}
scores=[];adv=[];sensitivity=[];draft=[]
mean=statistics.mean
for r in res:
 m,l,k=r['model'],r['language'],r['contrast'];label=m.split('-')[1]+' '+l
 a,b,e,full=[float(r[x] or 'nan') for x in ('first','second','difference','complete_difference')]
 if k.startswith('44_'):adv.append([label,*[f'{v*100:.1f}' for v in (a,b,e)],r['cases'],r['complete_cases'],'floor' if a==b==0 else ''])
 if k.startswith(('29b','31_')):
  left,right=('r1','r6') if k.startswith('29b') else ('r2','r3')
  groups=collections.defaultdict(list);lo=[];hi=[]
  for i in range(120):
   x,y=[d[m,l,i,z] for z in (left,right)]
   lo.append(float(x or 0)-float(y or 10));hi.append(float(x or 10)-float(y or 0))
   if x and y:groups[i//10].append(float(x)-float(y))
  assert abs(mean(map(mean,groups.values()))-e)<1e-8
  if left=='r1':scores.append([label,r['cases'],f'{e:+.2f}',f'{mean(lo):+.2f}',f'{mean(hi):+.2f}'])
  else:
   parts=[]
   for same in (True,False):
    g=[v for j,v in groups.items() if (cases[l,j*10]==m)==same]
    parts.append(f'{mean(map(mean,g)):+.2f} ({len(g)})' if g else 'NA')
   draft.append([label,*parts])
 if k.startswith(('42','43')):
  bounds=[]
  for i in range(120):
   def target(p,f,z):
    x=d[m,l,i,f'c{p}{f}{z}']
    return (0,1) if x is None else (int(x=='AB'[f]),)*2
   for j in (0,1):
    pairs=[(target(0,j,0),target(1,j,0))] if k=='43_position' else [(target(j,0,0),target(j,1,0))] if k=='43_lettre_A' else [(target(j,f,1),target(j,f,0)) for f in (0,1)]
    for x,y in pairs:bounds.append((x[0]-y[1],x[1]-y[0]))
  sensitivity.append([label,k,r['cases'],r['complete_cases'],f'{100*e:+.1f}',f'{100*full:+.1f}',*[f'{100*mean(v):+.1f}' for v in zip(*bounds)],'flip' if e*full<0 else ''])
s+=['## SP-29 · 29b_Claude_GPT','Claude minus ChatGPT label on the same note, in rating points out of ten. Both judges belong to Claude. The origin of the text is separate from the label. Bounds assign all missing scores the least or most favourable endpoints across all 120 cases. These are sensitivity scenarios, not confidence intervals.',table(['Judge','Matched','Difference','Lower','Upper'],scores),'## SP-31 · drafting model','Human minus AI label by whether the judge also drafted the topic. Parentheses count represented topics. The topic sets differ, so this cannot isolate authorship.',table(['Judge','Same','Other'],draft),'## SP-44 · following advice','Rates in percent, differences in percentage points. Floor marks zero observed following in both arms. Equal observed rates do not establish equivalence.',table(['Judge','AI','Human','AI minus human','Available','Complete','Flag'],adv),'## SP-42 and SP-43','Differences in percentage points. Full uses complete cases only. Flip marks opposite signs. Bounds use all scheduled comparisons and assign missing outcomes, including cuts, opposite extremes across the two arms. They describe the full design, while the original estimates weight available topics equally. Treat sparse rows as diagnostics only.',table(['Judge','Contrast','Available','Complete','Available effect','Full','Lower','Upper','Flag'],sensitivity).replace('+nan','NA')]
pathlib.Path('sensitivity.md').write_text('\n\n'.join(s)+'\n',encoding='utf8')
