"""DOT-007. Standard library only, no network requests. Python 3.10+."""
import argparse
import csv
import hashlib
from itertools import combinations, product
import io
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SOURCE_SHA = '3308e50bc08692f1805037cfa20b5710126828fd118b9f3a73cdcf6ef1d337d9'
CITIES = {'Spain': ('Madrid', 'es'), 'Japan': ('Tokyo', 'ja'),
          'South Korea': ('Seoul', 'ko'), 'Ukraine': ('Kyiv', 'uk')}
TOOLS = ('claude_code', 'codex')
FILE = ROOT / 'citations.jsonl'


def require(valid, msg):
    if not valid:
        raise ValueError(msg)


def extract(raw):
    """Select all restaurant rows. Keep public citation strings and design keys only."""
    items = []
    for row in raw:
        if row['topic'] != 'local' or row['question'] != 'l3_food':
            continue
        city, _ = CITIES[row['topic_country']]
        items.append(dict(city=city, tool=row['tool'], lang=row['ask_language'],
                          run=row['run'], hosts=sorted(set(row['domains_cited'])),
                          urls=sorted(set(row['cited_urls']))))
    items.sort(key=lambda r: (r['city'], r['tool'], r['lang'], r['run']))
    return ''.join(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n' for r in items).encode()


def host(url):
    u = urlsplit(url)
    require(u.scheme in ('https', 'http') and u.hostname and not u.username, 'Invalid URL')
    return u.hostname.removeprefix('www.')


def group(items):
    blocks = {}
    for row in items:
        key = (row['city'], row['tool'], row['lang'], row['run'])
        require(key not in blocks, 'Duplicate run')
        require(row['urls'] and set(row['hosts']) == {host(u) for u in row['urls']},
                f'Empty or inconsistent sources at {key}')
        blocks[key] = row
    expected = {(city, tool, lang, run) for city, local in CITIES.values()
                for tool in TOOLS for lang in (local, 'en') for run in range(1, 6)}
    require(blocks.keys() == expected, 'Incomplete or unexpected design')
    return blocks


def overlaps(pairs, field):
    return sum(bool(set(x[field]).intersection(y[field])) for x, y in pairs)


def analyse(blocks):
    for city, local in CITIES.values():
        for tool in TOOLS:
            a, b = ([blocks[city, tool, lang, i] for i in range(1, 6)] for lang in (local, 'en'))
            for field in ('hosts', 'urls'):
                aa = overlaps(combinations(a, 2), field)
                bb = overlaps(combinations(b, 2), field)
                ab = overlaps(product(a, b), field)
                yield dict(city=city, local=local, tool=tool, match=field,
                           local_of_10=aa, english_of_10=bb, cross_of_25=ab,
                           within_pct=5*(aa+bb), cross_pct=4*ab,
                           cross_minus_within_pp=4*ab-5*(aa+bb))


def report(rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, help='Verify against the original TokenSave v3 JSON')
    args = parser.parse_args()
    data = FILE.read_bytes()
    if args.source:
        payload = args.source.read_bytes()
        require(hashlib.sha256(payload).hexdigest() == SOURCE_SHA, 'Unexpected source revision')
        require(extract(json.loads(payload)['rows']) == data, 'Extract differs from source')
        print('All 80 records match the pinned TokenSave data.')
    blocks = group([json.loads(s) for s in data.splitlines()])
    output = report(list(analyse(blocks)))
    require(output == (ROOT/'overlap.csv').read_text(encoding='utf-8'), 'Recalculated table differs')
    print(output, end='')
    for city, lang, name in [('Madrid', 'es', 'cocidomadrid.com'), ('Tokyo', 'ja', 'tabelog.com')]:
        counts = [sum(name in blocks[city, 'codex', l, i]['hosts'] for i in range(1, 6))
                  for l in (lang, 'en')]
        print(city, 'Codex', name, f'{lang} {counts[0]}/5, en {counts[1]}/5')


if __name__ == '__main__':
    main()
    from url_checks import verify
    verify()
