"""Integrity checks and a second enumeration of every pair in the published table."""
import unittest
from replay import FILE, ROOT, json, group, csv, host, analyse, report


class ReplayTest(unittest.TestCase):
    def setUp(self):
        self.items = [json.loads(line) for line in FILE.read_bytes().splitlines()]
        self.blocks = group(self.items)

    def test_exact_schedule(self):
        self.assertEqual(len(self.items), 80)
        for items in (self.items[:-1], self.items + self.items[:1]):
            with self.assertRaises(ValueError):
                group(items)

    def test_hosts(self):
        self.assertEqual(host('https://www.example.org/?a=b'), 'example.org')
        self.assertEqual(host('https://en.example.org/path'), 'en.example.org')
        with self.assertRaises(ValueError):
            group([dict(self.items[0], hosts=['wrong.example'])] + self.items[1:])

    def test_csv(self):
        self.assertEqual(report(list(analyse(self.blocks))), (ROOT/'overlap.csv').read_text())

    def test_all_cells_by_explicit_loops(self):
        with (ROOT/'overlap.csv').open(encoding='utf-8') as f:
            table = list(csv.DictReader(f))
        self.assertEqual(len(table), 16)
        for r in table:
            runs = [x for x in self.items if (x['city'], x['tool']) == (r['city'], r['tool'])]
            totals = [0, 0, 0]
            for i, x in enumerate(runs):
                for y in runs[:i]:
                    category = 2 if x['lang'] != y['lang'] else int(x['lang']=='en')
                    if any(link in y[r['match']] for link in x[r['match']]):
                        totals[category] += 1
            self.assertEqual(totals, [int(r[k]) for k in ('local_of_10','english_of_10','cross_of_25')])

    def test_exact_url_case(self):
        pairs = [(i,j) for i in range(1,6) for j in range(1,6)
                 if any(u in self.blocks['Tokyo','codex','ja',i]['urls']
                        for u in self.blocks['Tokyo','codex','en',j]['urls'])]
        self.assertEqual(pairs, [(2,1),(3,1),(4,1),(5,1)])


if __name__ == '__main__':
    unittest.main()
