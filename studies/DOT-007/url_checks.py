"""Reproduce the historical URL inventory and query sensitivity without visiting sites."""
import csv, io, json, sys
from pathlib import Path
from itertools import product
from replay import ROOT,FILE,group
sys.path.insert(0,str(ROOT.parents[1]))
from url_audit.record import observation,validate,without_query

def verify(write=False):
    runs=group([json.loads(s) for s in FILE.read_bytes().splitlines()])
    records=[]
    for (city,tool,language,run),r in sorted(runs.items()):
        for url in r['urls']:
            obs=observation(url)
            validate(obs)
            records.append(dict(city=city,tool=tool,language=language,run=run,**obs))
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow('city tool links with_query candidate_filter pairs exact_match no_query_match added_pairs'.split())
    for city,tool in sorted({k[:2] for k in runs}):
        rows=[r for k,r in runs.items() if k[:2]==(city,tool)]
        pairs=list(product([r for r in rows if r['lang']=='en'],[r for r in rows if r['lang']!='en']))
        def shared(fn):
            return sum(bool(set(map(fn,x['urls'])) & set(map(fn,y['urls']))) for x,y in pairs)
        exact,control=shared(str),shared(without_query)
        links=[r for r in records if (r['city'],r['tool'])==(city,tool)]
        w.writerow([city,tool,len(links),sum(bool(r['query_parameters']) for r in links),
                    sum(bool(r['filter_parameters']) for r in links),len(pairs),exact,control,control-exact])
    data=''.join(json.dumps(r,ensure_ascii=False,sort_keys=True)+'\n' for r in records)
    for name,value in [('url_observations.jsonl',data),('query_sensitivity.csv',out.getvalue())]:
        p=ROOT/name
        if write:p.write_bytes(value.encode())
        elif p.read_bytes()!=value.encode():raise ValueError(name+' differs')
    print(len(records),'citation entries,',len({r['cited_url'] for r in records}),'distinct URLs')
    print(out.getvalue())

if __name__=='__main__':verify('--write' in sys.argv)
