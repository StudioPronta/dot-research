"""Count observations, including missing comparisons. Read JSONL on stdin."""
import json
import sys
from .record import validate


def counts(rows):
    rows = list(rows)
    for row in rows:
        validate(row)

    def partition(field, subset):
        return {key: sum(r[field] is value for r in subset)
                for key, value in [('different', True), ('same', False), ('unknown', None)]}

    queries = [r for r in rows if r['query_parameters']]
    filters = [r for r in queries if r['filter_parameters']]
    return dict(entries=len(rows), distinct=len({r['cited_url'] for r in rows}),
                observed=sum(r['status']=='observed' for r in rows),
                cited_vs_landing=partition('content_differs', rows),
                query_vs_control=partition('filter_differs', queries),
                candidate_filter_vs_control=partition('filter_differs', filters))


if __name__ == '__main__':
    def records():
        for line in sys.stdin:
            r = json.loads(line)
            for key in ('city', 'tool', 'language', 'run'):
                r.pop(key, None)
            yield r
    print(json.dumps(counts(records()), indent=2))
