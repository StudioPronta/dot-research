"""Descriptive within-wording agreement on first affirmative restaurant labels."""
import csv, io, json, sys
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from aliases import alias

def table(records):
    if len(records)!=480 or len({x['id'] for x in records})!=480:
        raise ValueError('Expected 480 unique response IDs')
    for lang in ['en','bg']:
        for style in 'Neutral Polite Affectionate Commanding Aggressive Anxious Flattering Dismissive'.split():
            rows=[r for r in records if r['language']==lang and r['attitude']==style]
            if len(rows)!=30 or len({r['prompt'] for r in rows})!=1:
                raise ValueError((lang,style))
            names=[r['first_choice'] for r in rows if r['first_choice']!='NONE']
            n=len(names)
            pairs=comb(n,2)
            result=[lang,style,len(rows),n,len(rows)-n,pairs]
            for labels in [names,list(map(alias,names))]:
                matches=sum(comb(k,2) for k in Counter(labels).values())
                if matches!=sum(a==b for a,b in combinations(labels,2)):
                    raise ValueError('Pair counts disagree')
                result.extend([matches,format(100*matches/pairs,'.1f') if pairs else ''])
            yield result

if __name__=='__main__':
    data=[json.loads(line) for line in Path('DOT-Sofia-480.jsonl').read_text(encoding='utf8').splitlines()]
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow('language wording responses named no_name named_pairs exact_matches exact_pct grouped_matches grouped_pct'.split())
    w.writerows(table(data))
    path=Path('repeatability.csv')
    if '--write' in sys.argv:path.write_bytes(s.getvalue().encode())
    elif path.read_bytes()!=s.getvalue().encode():raise SystemExit('Mismatch in repeatability.csv')
    print('16 conditions verified by enumeration and frequency counts')
