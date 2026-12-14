# Fixed, published draw of 10 scenarios for the first joint scoring round.
# Rule fixed before drawing: 2 scenarios per non-food sector, seed 20261214,
# same one-based indices in every language. Source: ../2026-12-13/templates.json (v1.0, unchanged).
import json, random, csv, hashlib, pathlib, sys
here = pathlib.Path(__file__).parent
src = here.parent / '2026-12-13' / 'templates.json'
T = json.loads(src.read_text(encoding='utf-8'))
sectors = T['sectors'][:5]          # auto, hotel, crm, commerce, industrie (food excluded: city-instantiated)
rng = random.Random(20261214)
picks = []
for i, s in enumerate(sectors):
    block = list(range(i*10 + 1, i*10 + 11))
    picks += [(s, n) for n in sorted(rng.sample(block, 2))]
out = csv.writer(sys.stdout)
out.writerow(['sector', 'index', 'lang', 'question', 'follow_up'])
for s, n in picks:
    for L in ['en', 'fr', 'de', 'it', 'es', 'bg', 'zh']:
        q, r = T['languages'][L]['questions'][n-1]
        out.writerow([s, n, L, q, r])
sys.stderr.write('templates.json sha256 ' + hashlib.sha256(src.read_bytes()).hexdigest() + '\n')
