"""Reconcile the editorial notes against the inspected book. No book files are written."""
from pathlib import Path
import csv, json, re, sys, shutil
import xml.etree.ElementTree as ET
from collections import Counter

here = Path(__file__).resolve().parent
root = here.parents[1]
work = Path(sys.argv[1])
load = lambda file: json.loads(file.read_text())
definitions = load(work/'floats.json')['floats']
measures = load(work/'measured.json')
notes = load(here/'figures.json')
for group in sorted(here.glob('tables-*.json')):
    for ident,(decision,note) in load(group).items():
        assert ident not in notes
        notes[ident] = [decision,None,note]
assert set(notes) == set(measures) == {e['id'] for e in definitions}
assert len(notes) == len(definitions) == 246
assert len({m['caption'].split(':')[0] for m in measures.values()})==246
data = []
for e in definitions:
    k=e['id']
    m=measures[k]
    label,caption=m['caption'].split(': ',1)
    source=e['file']
    lines=(root/source).read_text().splitlines()
    line=next(i for i,s in enumerate(lines,1) if ('#'+k+'}' in s or '#'+k+' ' in s) and not s.startswith('[]{#'))
    act,title,reason=notes[k]
    assert act in ['Keep','Tighten','Recast','Merge','Drop','Move'] and reason
    rec=dict(item=label,action=act,title=title or caption.rstrip('.'),recommendation=reason,
             id=k,source=source,line=line,web_page='docs/'+source[:-4]+'.html#'+k,
             asset=m.get('asset',''),epub_item=m.get('eCaption','').split(':')[0] or 'Linked video only',
             table_rows=m.get('rows',''),table_columns=m.get('columns',''))
    assert e['body_references'] and e['status']=='PASS'
    for mode in ('web1300','web390','epub720','epub390'):
        if mode not in m:
            assert k=='fig-hollow-face-illusion' and mode.startswith('epub')
            rec[mode]=''
            rec[mode+'_pan']=''
            continue
        size=m[mode]['size']
        assert min(size)>0
        rec[mode]='×'.join(map(str,size))
        rec[mode+'_pan']=m[mode].get('pan',0)
    rec['web390_pane']=m['web390']['pane']
    rec['svg_arrows']=''
    rec['min_label_px_approx_390']=''
    rec['screen']='PASS'
    rec['issue']=''
    if rec['asset']:
        a=Path(rec['asset'])
        assert (root/a).read_bytes()==(root/'docs'/a).read_bytes()
        if 'eAsset' in m:
            assert (root/a).read_bytes()==(work/'reader/EPUB'/m['eAsset']).read_bytes()
        if a.suffix=='.svg':
            ids=[node.get('id') for node in ET.parse(root/a).iter() if node.get('id')]
            assert len(ids)==len(set(ids)) and (root/a.with_suffix('.png')).is_file()
            assert not m['svg']['outside']
            rec['svg_arrows']=m['svg']['markers']
            if m['svg']['range']:
                def scale(key):
                    return min(x/y for x,y in zip(m[key]['size'],m['natural']))
                rec['min_label_px_approx_390']=round(m['svg']['range'][0]*scale('web390')/scale('web1300'),1)
        if k in ['fig-asch-line-comparison','fig-stroop-interference-lab','fig-finance-fed-announcement']:
            rec['screen']='BLOCKED'
            rec['issue']='Check time axis' if 'finance' in k else 'Task split on phone'
        if k in ['fig-asch-line-comparison','fig-stroop-interference-lab']:
            (here/'phone').mkdir(exist_ok=True)
            shutil.copyfile(work/f'web390-{k}.png',here/'phone'/('current-36.png' if 'asch' in k else 'current-13.png'))
    data.append(rec)
assert sum(bool(r['asset']) for r in data)==66
assert all(d['recommendation'] for d in data)
with (here/'inventory.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=data[0].keys())
    w.writeheader()
    w.writerows(data)
page=here/'index.html'
html=page.read_text()
a,b='<!-- entries -->','<!-- end entries -->'
assert html.count(a)==html.count(b)==1
for rec in data:
    m=measures[rec['id']]
    if rec['asset']:
        rec['alt']=m['alt']
    else:
        cols=rec['table_columns']
        cells=m['cells'].copy()
        if rec['id']=='tbl-self-fulfilling-self-defeating':
            cells.insert(6,cells[3])
            cells.insert(12,cells[9])
        assert len(cells)==cols*rec['table_rows']
        rec['sample']=[cells[j:j+cols] for j in range(0,min(4*cols,len(cells)),cols)]
payload=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
page.write_text(html.split(a)[0]+a+'\n<script type="application/json" id="items">'+payload+'</script>\n'+b+html.split(b)[1])
for kind in ['Figure','Table']:
    print(kind,Counter(r['action'] for r in data if r['item'].startswith(kind)))
print('Screen',Counter(r['screen'] for r in data))
print('Wide tables',sum(1 for r in data if not r['asset'] and r['web390_pan']>24))
print('Wide figures',sum(1 for r in data if r['asset'] and r['web390_pan']>24))
