"""Generate the 50 displayed comparisons directly from the citation records."""
from replay import FILE, ROOT, group, json

blocks = group([json.loads(s) for s in FILE.read_bytes().splitlines()])
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img" aria-labelledby="title description">',
       '<title id="title">Tokyo, Codex. Comparing ramen citations across languages</title>',
       '<desc id="description">Rows are Japanese runs and columns are English runs. An orange square marks a match. Only Japanese runs 2 to 5 paired with English run 1 share an exact URL. All pairs share a host.</desc>',
       '<rect width="1200" height="630" rx="22" fill="#121318"/>',
       '<g font-family="Arial, Helvetica, sans-serif">']
gold = '#ff934d'
white = '#faf6ee'
grey = '#c9cbd3'


def label(x, y, words, size, colour=white, weight=400, align='start'):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{colour}" font-weight="{weight}">{words}</text>')


label(48, 52, 'DOT RESEARCH    /    007', 21, gold, 700)
label(1150, 52, 'TOKYO     ·     CODEX     ·     OCT 2026', 19, grey, 600, 'end')
label(48, 122, 'Same ramen search. Which sources carry over?', 47, white, 700)
label(50, 165, 'One square pairs a Japanese answer with an English answer. Orange means they share a citation at the level shown.', 20, grey)
for x, key, heading in [(50, 'hosts', 'Same host'), (631, 'urls', 'Exact URL')]:
    hits = 0
    px = x + 281
    label(px+100, 222, 'English run', 20, grey, 600, 'middle')
    for j in range(5):
        label(px+42*j+18, 253, j+1, 18, grey, 400, 'middle')
    for i in range(5):
        label(px-16, 290+42*i, f'JA {i+1}', 17, grey, 400, 'end')
        for j in range(5):
            first = blocks['Tokyo','codex','ja',i+1][key]
            second = blocks['Tokyo','codex','en',j+1][key]
            hit = bool(set(first) & set(second))
            hits += hit
            colour = gold if hit else '#393e49'
            svg.append(f'<rect x="{px+42*j}" y="{266+42*i}" width="36" height="36" rx="6" fill="{colour}"/>')
    label(x, 309, heading, 30, white, 600)
    label(x-2, 389, f'{hits}/25', 68, gold, 700)
    label(x, 432, 'pairs match', 22, grey)
svg.append('<path d="M585 204V490 M50 514H1150" stroke="#42444f"/>')
label(50, 558, 'Five runs in each language produce 25 comparisons. They reuse the same ten answers.', 24, white, 600)
label(50, 600, 'TokenSave v3   /   Original analysis by Studio Pronta   /   Exploratory draft', 19, grey)
svg.append('</g></svg>')
if __name__ == '__main__':
    (ROOT/'tokyo.svg').write_text('\n'.join(svg)+'\n', encoding='utf-8')
