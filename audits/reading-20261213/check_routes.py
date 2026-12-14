"""Read-only checks on the book profiles, existing web edition and selected examples.

Run with python3 -B audits/reading-20261213/check_routes.py from this checkout.
Counts are proxies for reading load. See the accompanying editorial review.
"""
import csv
import math
from pathlib import Path
import random
from statistics import median
import re
import sys
import urllib.parse as url

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from qa_practice import Tree
from build_practice import read_bank
import build_schelling_sequence as schelling


def sources(profile):
    config = (ROOT / f'_quarto-{profile}.yml').read_text(encoding='utf-8')
    return re.findall(r'^\s*-\s+(?:part:\s+)?(\S+\.qmd)\s*$', config, re.M)


def get_text(node, expanded):
    if isinstance(node, str):
        return node
    cls = node.attrs.get('class', '').split()
    if (node.tag in ('script', 'style', 'noscript', 'summary') or
        'screen-reader-only' in cls or 'visually-hidden' in cls or
        ('section' == node.tag and node.attrs.get('id', '').startswith(
            ('practice-c', 'references-cited', 'footnotes'))) or
        'reference' in cls or 'footnotes' in cls or 'math' in cls):
        return ''
    if not expanded and (node.tag == 'details' or
                         ('collapse' in cls and 'show' not in cls)):
        return ''
    return ' '.join(get_text(ch, expanded) for ch in node.parts)


def count(node, expanded=False):
    return len(re.findall(r"\b\w+(?:[’'\-]\w+)*\b", get_text(node, expanded)))


def numbers():
    # One trajectory, using the author's generator. Never write the output.
    *states, moves = schelling.run()
    shares = [schelling.segregation_index(grid) for grid in states]
    same = schelling.build_svg() == (ROOT / 'figures/schelling-emergence.svg').read_text()
    print('Appendix B: shares, moves, same figure text', shares, moves, same)

    # Independent calculation from the specification in Appendix D.
    rng = random.Random(20260830)
    n = 600
    counts = [sum(rng.random() < p for _ in range(n)) for p in (0.65, 0.70)]
    p0, p1 = [x/n for x in counts]
    margin = 1.96 * math.sqrt((p0*(1-p0) + p1*(1-p1))/n)
    print('Appendix D: counts, difference and 95% limits in percentage points',
          counts, [100 * (p1-p0+x) for x in (-margin, 0, margin)])

    # Recalculate the selection from estimates, without using the supplied flags.
    with (ROOT / 'figures/source/selected-literature-simulation.csv').open() as f:
        rows = list(csv.DictReader(f))
    selected = []
    for row in rows:
        estimate = float(row['estimate'])
        p = math.erfc(abs(estimate/float(row['standard_error']))/math.sqrt(2))
        assert (p < 0.05) == (row['visible_under_rule'] == 'True')
        if p < 0.05:
            selected.append(estimate)
    print('Appendix E: total, selected, mean of selected, wrong sign',
          len(rows), len(selected), sum(selected)/len(selected), sum(x < 0 for x in selected))

    print('Chapter 14: share meeting standard among passes',
          [0.8*b / (0.8*b + 0.3*(1-b)) for b in (0.2, 0.5)])
    pairs = [(p, int(i < k)) for p,k in [(0.2,20),(0.8,80)] for i in range(100)]
    print('Chapter 15 (formerly P02.10): mean squared errors',
          [sum(((0.5 if fixed else p) - obs)**2 for p,obs in pairs)/len(pairs)
           for fixed in (False, True)])
    groups = [(100, 25), (50, 35)]
    base = sum(k for n,k in groups) / sum(n for n,k in groups)
    print('Revised P02.10: overall and group delay frequencies',
          base, [k/n for n,k in groups])
    print('Chapter 18: probability of zero events in 15 draws', [p**15 for p in (0.99,0.95)])
    print('P03.09: discounted value and implied annual rate', 0.9*0.8*100, 1/0.9-1)
    print('Chapter 16: expected utility without and with cover',
          0.9*math.sqrt(100), math.sqrt(100-12))
    print('Appendix A: value before signal cost',
          sum(max(6, p*8+(1-p)*2) for p in (0.8,0.2))/2-6)


def main():
    files = sources('html')
    assert files == sources('epub') and len(files) == len(set(files))
    print(len(files), 'files in the same order across both profiles')
    chapters = [path for path in files if path.startswith('chapters/')]
    data = []
    docs = ROOT / 'docs'
    targets, links = {}, []
    for path in files:
        dest = docs / Path(path).with_suffix('.html')
        root = Tree(dest.read_text(encoding='utf-8')).root
        body, = root.all('main')
        targets[dest] = {node.attrs['id'] for node in root.all() if 'id' in node.attrs}
        for a in body.all('a'):
            href = url.urlsplit(a.attrs.get('href', ''))
            if href.scheme or href.netloc or not (href.path or href.fragment):
                continue
            if href.path and not href.path.endswith('.html'):
                continue
            target = (dest.parent / url.unquote(href.path)).resolve() if href.path else dest
            links.append((dest, target, url.unquote(href.fragment)))
        if path in chapters:
            assert len(body.all('form','book-practice')) == 1
            assert len([n for n in body.all('section')
                        if n.attrs.get('id','').startswith('practice-c')]) == 1
            data.append((int(dest.name[:2]), count(body), count(body, True)))
    unresolved = [(s.name, d.name, f) for s,d,f in links if d not in targets or
                  (f and f not in targets[d])]
    print('Main-area HTML links to pages or fragments:', len(links),
          'outside the target set or missing:', len(unresolved))
    for problem in unresolved[:20]:
        print(problem)
    print('Chapter   Initially open   Expanded')
    for num, visible, full in data:
        print(f'{num:7} {visible:16} {full:10}')
    for first, last in [(1,7),(8,15),(16,22),(23,29),(30,34),(35,38),(39,42),(1,42)]:
        area = data[first-1:last]
        print(f'{first}–{last}   open total {sum(r[1] for r in area)}, '
              f'open median {median(r[1] for r in area):g}, '
              f'expanded total {sum(r[2] for r in area)}')
    items = read_bank()
    print('Chapter and part questions:',len(items))
    print('Concept entries:',len(re.findall(r'\[\]\{#concept-', (ROOT/'concept-index.qmd').read_text())))
    numbers()


if __name__ == '__main__':
    main()
