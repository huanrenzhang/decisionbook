"""Build the edition crosswalk after measure.cjs. Run from the book root."""
import csv
import json
import re
import sys
from pathlib import Path
from html import escape

here = Path(__file__).resolve().parent
old = here.parent/'visual-review-20261213'/'inventory.csv'
work = Path(sys.argv[1])
rows = list(csv.DictReader(old.open(encoding='utf-8-sig')))
measurements = json.loads((work/'measured.json').read_text())
report = json.loads((work/'floats.json').read_text())
assert report['status'].lower()=='pass',report['issues']
live = {e['id']:e for e in report['floats']}
legacy = {e['id']:e for e in report['legacy_anchors']}
assert set(live)==set(measurements)
assert len(rows)==246 and len(live)==193
archive = {r['id'] for r in rows}
assert len(archive) == len(rows) and archive <= set(live)|set(legacy)
moved = {
    'fig-sensory-windows':['fig-sensory-windows','fig-sensory-orientation'],
    'fig-framing-three-windows':['fig-framing-three-windows','fig-street-reveal'],
    'fig-monty-hall-two-hosts':['tbl-monty-hall-rules'],
    'fig-subscription-decoy':['tbl-subscription-menus'],
    'fig-discount-model-crossover':['tbl-discount-preference'],
    'tbl-negotiation-range-offers':['fig-offer-ranges'],
    'tbl-36-proportionality':['tbl-judgment-safeguards'],
    'tbl-extended-example-index':['tbl-example-part-'+str(i) for i in range(1,8)]+['tbl-example-appendices'],
    'tbl-rationalization-detector':['tool-decision-audit-studio'],
}
assert set(live)-archive=={k for seq in moved.values() for k in seq if k in live and k not in archive}
def url(k):
    if k=='tool-decision-audit-studio':
        return 'docs/appendices/appendix-c-portable-course-tools.html#'+k
    return 'docs/'+Path((live.get(k) or legacy[k])['file']).with_suffix('.html').as_posix()+'#'+k

def number(k):
    if k not in live:
        return 'Appendix F exercise' if k.startswith('tool-') else 'In text'
    m=re.match(r'(Figure|Table)\s+([A-Z0-9.]+)',measurements[k]['caption'])
    assert m, (k,measurements[k]['caption'][:45])
    return ' '.join(m.groups())

def write_csv(name,data):
    with (here/name).open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.DictWriter(f,fieldnames=data[0].keys())
        out.writeheader()
        out.writerows(data)

def size(d):
    return '×'.join(map(str,d['size']))
dimensions=[]
for k,v in measurements.items():
    record={'current':number(k),'id':k,'source':live[k]['file'],'line':live[k]['line'],'asset':v.get('asset',''),'caption':v['caption']}
    for mode in ('web1300','web390','epub720','epub390'):
        if mode not in v:
            assert k=='fig-hollow-face-illusion' and mode.startswith('epub')
            record[mode]='Web only'
            record[mode+'_pan']=''
            continue
        d=v[mode]
        assert min(d['size'])>0,(k,d)
        record[mode]=size(d)
        record[mode+'_pan']=d.get('pan',0)
    record['issue']=''
    if v.get('svg',{}).get('outside'):record['issue']='Label outside canvas'
    if v.get('asset') and (not v['alt'] or min(v['natural'])<1):record['issue']='Check image'
    if any(v.get(q,{}).get('overflow') for q in ('web1300','web390','epub720','epub390')):record['issue']='Cell overflow'
    if any(v.get(q,{}).get('stackedNarrow') for q in ('web390','epub390')):record['issue']='Stacked data cells are too narrow'
    record['review']='CHECK' if record['issue'] else 'REVISED' if k not in archive or next(row['action'] for row in rows if row['id']==k)!='Keep' else 'PASS'
    dimensions.append(record)
write_csv('dimensions.csv',dimensions)
changes=[]
body=[]
cache={}
for row in rows:
    k=row['id']
    ids=moved.get(k,[k])
    for key in [k]+ids:
        page,anchor=url(key).split('#')
        if page not in cache:cache[page]=Path(page).read_text()
        assert 'id="'+anchor+'"' in cache[page],(page,anchor)
    targets=[number(d) for d in ids]
    if len(targets)>2:targets=[targets[0]+'–'+targets[-1].split()[-1]]
    verb=row['action']
    if verb=='Keep':continue
    dest=' / '.join(targets)
    if dest=='In text':dest={'Merge':'Merged into text','Recast':'Exercise or prose','Drop':'Standalone display removed'}.get(verb,dest)
    if k=='tbl-34-deeper-questions': dest+=' · Optional bank'
    if k=='fig-random-sampling-vs-assignment':dest='Two clinic designs'
    if k=='tbl-extended-example-index':dest+=' · Eight sections'
    changes.append(dict(original=row['item'],title=row['title'],decision=verb,current=dest,original_id=k,original_anchor=url(k),current_links=' | '.join(url(d) for d in ids),brief=row['recommendation']))
    body.append('<tr data-kind="'+row['item'].split()[0]+'" data-action="'+verb+'"><td>'+row['item']+'</td><td>'+escape(row['title'])+'</td><td>'+verb+'</td><td><a href="../../'+url(ids[0])+'">'+escape(dest)+'</a></td></tr>')
assert len(changes)==176
write_csv('changes.csv',changes)
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Figure and table revisions · Decision in the Making</title><style>
*{box-sizing:border-box}body{max-width:1100px;margin:3rem auto;padding:0 1rem 5rem;font:16px/1.53 system-ui;color:#172e42}
h1{font:600 clamp(2.1rem,5vw,3.8rem)/1.07 Georgia;letter-spacing:-.03em;margin:1.6rem 0 1rem}a{color:#0a5d77;text-underline-offset:.2em}
p{max-width:51em}nav{font-size:.92em;color:#3b5f6b}section{display:flex;gap:.6em;align-items:center;flex-wrap:wrap;margin:2em 0 1em}
input,select{padding:.7em;border:1px solid #8199a7;background:white;font:inherit;max-width:100%;border-radius:.3em;color:inherit}input{flex:1}
table{width:100%;border-collapse:collapse;font-size:.94rem}th,td{text-align:left;vertical-align:top;padding:.75em;border-bottom:1px solid #d6e0e5}td:first-child{white-space:nowrap}th{background:#e8f0f3}
@media(max-width:670px){thead{position:absolute;clip-path:inset(50%)}tr{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid #9faeba;padding:.75em 0}td{border:0;padding:.1em}td:nth-child(2),td:last-child{grid-column:span 2}td:nth-child(3){grid-column:2;grid-row:1;text-align:right}td:first-child,td:nth-child(3){font-size:.9em;color:#58717c}td:nth-child(2){font-weight:600}}
</style><nav>DECISION IN THE MAKING &nbsp; / &nbsp; 13 December 2026</nav>
<h1>Figure and table revisions</h1>
<p>44 figures and 132 tables changed. The book now has <b>59 figures and 134 tables</b>. Follow a link in the last column to see the revision. The original number matches the editorial review. A retained number can refer to a revised caption, exercise or layout.</p>
<nav><a href="../../docs/index.html">Read the book</a> · <a href="../../docs/Decision-in-the-Making.epub">EPUB</a> · <a href="changes.csv">All changes</a> · <a href="dimensions.csv">Layout checks</a> · <a href="../visual-review-20261213/overview.html">Original overview</a></nav>
<section><input type="search" aria-label="Search by topic or number" placeholder="Find a topic or number"><select aria-label="Material"><option value="">All material</option><option>Figure</option><option>Table</option></select><select aria-label="Original decision"><option value="">All decisions</option><option>Drop</option><option>Recast</option><option>Tighten</option><option>Merge</option><option>Move</option></select><output>176 items</output></section>
<table><thead><tr><th>Original</th><th>Topic</th><th>Decision</th><th>Revised edition</th></tr></thead><tbody>"""+''.join(body)+"""</tbody></table>
<script>
const [kind,action]=document.querySelectorAll('select'),input=document.querySelector('input'),out=document.querySelector('output');
function filter(){let n=0;for(const row of document.querySelectorAll('tbody tr')){
row.hidden=!!((kind.value&&row.dataset.kind!==kind.value)||(action.value&&row.dataset.action!==action.value)||!row.textContent.toLowerCase().includes(input.value.toLowerCase()));if(!row.hidden)n++}out.textContent=n+(n===1?' item':' items')}
document.addEventListener('input',filter);filter()
</script></html>"""
(here/'index.html').write_text(page.replace('*{box-sizing','[hidden]{display:none!important}*{box-sizing'))
print(len(changes),'changes,',len(dimensions),'active displays,',len(archive),'original anchors')
print([(r['id'],r['issue']) for r in dimensions if r['issue']])
