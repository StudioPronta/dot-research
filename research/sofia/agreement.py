"""Private, post-freeze run only. Default invocation uses fabricated examples."""
import csv, hashlib, math, sys, random
from collections import Counter
from pathlib import Path
from statistics import quantiles

COMMITMENT = '0b1899ef3d588b49b62217ad39b7f2daab9c3f83da395348cab1df2039f3ec9a'
SIZES = {'A':50, 'B':31, 'C':399}
DRAW = {'A':50, 'B':31, 'C':60}

def ratio(a,b):
    return a/b if b else None

def wilson(k,n):
    if not n:
        return None
    z=1.959963984540054
    centre=(k+z*z/2)/(n+z*z)
    half=z*math.sqrt(k*(n-k)/n+z*z/4)/(n+z*z)
    return max(0,centre-half),min(1,centre+half)

def metrics(rows,weighted=True):
    counts=Counter()
    exact=0
    for group,a,b in rows:
        w=SIZES[group]/DRAW[group] if weighted else 1
        counts[a!='NONE', b!='NONE']+=w
        if a==b and a!='NONE':
            exact+=w
    t,f,g,h=[counts[i,j] for i,j in [(0,0),(0,1),(1,0),(1,1)]]
    n=t+f+g+h
    po=(t+h)/n
    pe=((t+f)*(t+g)+(g+h)*(f+h))/n**2
    p=(2*h+f+g)/(2*n)
    chance=2*p*(1-p)
    return dict(tn=t,fp=f,fn=g,tp=h,observed=po,
                positive=ratio(2*h,2*h+f+g),negative=ratio(2*t,2*t+f+g),
                named_row=ratio(h,h+g),none_row=ratio(t,t+f),
                exact_joint=ratio(exact,h),exact_all=(t+exact)/n,
                AC1=(po-chance)/(1-chance),PABAK=2*po-1,
                kappa=ratio(po-pe,1-pe) if abs(1-pe)>1e-12 else None)

def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    data={x['code']:x for x in rows}
    if len(rows)!=141 or len(data)!=141 or any(not x or x.strip()!=x for x in data):
        raise ValueError('Expected 141 unique codes')
    return data

def frozen(key,answers,digest,strata,strata_digest):
    if hashlib.sha256(Path(strata).read_bytes()).hexdigest()!=strata_digest:
        raise ValueError('Strata commitment mismatch')
    design=read(strata)
    if Counter(x.get('stratum') for x in design.values())!=DRAW:
        raise ValueError('Invalid draw')

    if hashlib.sha256(Path(answers).read_bytes()).hexdigest()!=digest:
        raise ValueError('Check the frozen review digest')
    rev=read(answers)
    if not all(v['first_name_or_NONE'].strip() for v in rev.values()):
        raise ValueError('Incomplete review')
    if hashlib.sha256(Path(key).read_bytes()).hexdigest()!=COMMITMENT:
        raise ValueError('Key commitment mismatch')
    labels=read(key)
    if not labels.keys()==rev.keys()==design.keys():
        raise ValueError('Unmatched codes')
    rows=[]
    for code,x in labels.items():
        a=x['revised_code'].strip()
        w=float(x['weight'])
        group=design[code]['stratum']
        if (group=='A')!=(a=='NONE'):
            raise ValueError('Frozen NONE stratum and reference differ. Stop for review.')
        if not a or not math.isclose(w,SIZES[group]/DRAW[group],abs_tol=1e-6):
            raise ValueError('Invalid stratum')
        rows.append((group,a,rev[code]['first_name_or_NONE'].strip()))
    if Counter(x[0] for x in rows)!=DRAW:
        raise ValueError('Strata differ from v0.4')
    return rows

def report(rows):
    groups={s:[x for x in rows if x[0]==s] for s in DRAW}
    print('Sample',metrics(rows,False))
    print('Weighted',metrics(rows))
    for group,items in groups.items():
        k=sum((a=='NONE')==(b=='NONE') for _,a,b in items)
        ci=wilson(k,len(items))
        print(group,k,len(items),ci)
        if group=='A':
            print('NONE screen', 'pass' if ci[0]>=.80 else 'revise')
    rng=random.Random(434412)
    draws=[metrics([row for items in groups.values() for row in rng.choices(items,k=len(items))]) for _ in range(10000)]
    for name in ('observed','positive','negative','named_row','none_row','exact_joint','AC1','PABAK','kappa'):
        values=[x[name] for x in draws if x[name] is not None]
        q=quantiles(values,n=40,method='inclusive') if len(values)>=2 else None
        print(name,(q[0],q[-1]) if q else None,'undefined',len(draws)-len(values))

if __name__=='__main__':
    if len(sys.argv)==1:
        assert wilson(45,50)[0]<.8<=wilson(46,50)[0]
        assert metrics([('A','NONE','NONE')])['kappa'] is None
        assert metrics([('B','Foo','Bar')])['exact_joint']==0
        print('Synthetic examples only. No private files loaded.')
        for fp in range(4):
            rows=[('A','NONE','X' if j<fp else 'NONE') for j in range(6)]
            rows+=[('B','X','NONE' if j<3-fp else 'X') for j in range(90)]
            x=metrics(rows,False)
            print(fp,x['observed'],x['kappa'],x['AC1'])
    elif len(sys.argv)==6:
        report(frozen(*sys.argv[1:]))
    else:
        sys.exit('Usage after freeze: agreement.py KEY REVIEW SHA256_OF_REVIEW STRATA SHA256_OF_STRATA')
