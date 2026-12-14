#!/usr/bin/env python3
"""Build the reading-column figures from retained book sources. Run at project root.
The original drawings, arbitrary teaching coordinates and simulated CSV stay intact.
Run build_finance_reading.py separately, then render_svg_png_fallbacks.cjs.
"""
import csv
import json
import math
import re
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

assets = Path('figures')
ink, muted, blue, warm, grid = '#17324d','#405c71','#176889','#b44b25','#d6e0e6'
elements = []
add = elements.append

def source(name):
    return (assets / (name+'.svg')).read_text()

def save(name, height, title, alt, width=360):
    path = assets / (name+('' if name == 'offer-ranges' else '-reading')+'.svg')
    content = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width*2}" height="{height*2}" viewBox="0 0 {width} {height}" data-layout="compact" role="img" aria-labelledby="title desc" font-family="Arial, Helvetica, sans-serif">\n'
               f'<title id="title">{escape(title)}</title><desc id="desc">{escape(alt)}</desc>\n'
               '<rect width="100%" height="100%" fill="white"/>\n'+'\n'.join(elements)+'\n</svg>\n')
    ET.fromstring(content)
    path.write_text(content)
    elements.clear()

def label(x,y,t,size=15,align='middle',color=ink,bold=False):
    add(f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" text-anchor="{align}" font-weight="{700 if bold else 400}">{escape(str(t))}</text>')

def line(x,y,r,b,color=grid,w=1,dash='none'):
    add(f'<line x1="{x:g}" y1="{y:g}" x2="{r:g}" y2="{b:g}" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}"/>')

def dot(x,y,c=blue,r=4,edge='white',w=1):
    add(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="{w}"/>')

def bar(x,y,w,h,c):
    add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{c}"/>')

def curve(points,c=blue,w=2.6,dash='none'):
    pts = ' '.join(f'{x:.3f},{y:.3f}' for x,y in points)
    add(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linejoin="round"/>')

def key(x,y,c,t,dash='none'):
    line(x,y-5,x+20,y-5,c,3,dash)
    label(x+26,y,t,14,'start')

def axes(x,y,xticks,yticks,xf=str,yf=str):
    for v in yticks:
        line(x(0),y(v),x(xticks[-1]),y(v),grid if v else muted)
        label(x(0)-7,y(v)+5,yf(v),14,'end',muted)
    line(x(0),y(0),x(0),y(yticks[-1]),muted)
    for v in xticks:
        line(x(v),y(0),x(v),y(0)+4,muted)
        label(x(v),y(0)+20,xf(v),14,color=muted)

# Retain the original outlines. The two central marks reference one glyph.
name = 'context-b13-demonstration'
raw = source(name)
add(re.search(r'<defs>.*?</defs>',raw,re.S)[0])
for i,item in enumerate(re.findall('<use class="sequence".*?/>',raw)):
    add(f'<g transform="translate(-240 {-147-(i//3)*33}) scale(.7)">{item}</g>')
save(name,210,'Read each row','The middle symbol has a separate vertical stroke beside two joined curves. Its neighbors are 12 and 14 above, A and C below.')

name = 'perception-context-lab'
parts = re.split(r'<text [^>]+class="panel-title".*?</text>',source(name))[1:]
for i,(dx,dy) in enumerate([(-41,-248),(-420,-4),(-799,226)]):
    art = re.split('<rect [^>]+y="132"|</svg>',parts[i])[0].strip()
    add(f'<g transform="translate({dx} {dy})">{art}</g>')
    if i<2: line(22,206+i*244,338,206+i*244)
save(name,682,'Three visual comparisons','Two red shafts have different fins. Blue circles have small or large neighbors. Gray rectangles appear on dark and light fields.')

name = 'choice-blindness-swap'
defs = re.search(r'<defs>.*?</defs>',source(name),re.S)[0]
add(re.sub('<marker .*?</marker>','',defs,flags=re.S))
for x,k,caption in [(25,'a','A   Chosen'),(205,'b','B   Returned')]:
    add(f'<use href="#face-{k}" x="{x}" y="12"/>')
    label(x+65,193,caption,16,bold=True)
save(name,210,'A covert switch','The participant chose portrait A. After a covert switch the experimenter returned portrait B for explanation. Both are illustrations.')

for i,c in enumerate(['#c0392b','#2779a7','#2c824e','#c77900']):
    for j,t in enumerate(['XXXX',['BLUE','GREEN','RED','BLUE'][i]]):
        label(43+i*91,42+j*56,t,22,color=c,bold=True)
save('stroop-interference-lab',121,'Name the ink colors','Both rows use red, blue, green and orange in order. The first shows Xs. The second spells BLUE, GREEN, RED, BLUE.')

label(12,24,'1   How fast were the cars going?',17,'start',bold=True)
label(12,46,'Mean speed in mph · 9 students per verb',15,'start',muted)
label(12,270,'2   Did you see broken glass?',17,'start',bold=True)
label(12,292,'Yes one week later · 50 students per group',15,'start',muted)
for top,rows,scale,unit in [(74,[('Smashed',40.8),('Collided',39.3),('Bumped',38.1),('Hit',34),('Contacted',31.8)],4.55,''),(321,[('Smashed',32),('Hit',14),('No speed question',12)],5.65,'%')]:
    for j,(t,v) in enumerate(rows):
        yy=top+j*36
        if t=='No speed question':
            label(104,yy-3,'No speed',15,'end')
            label(104,yy+13,'question',15,'end')
        else:
            label(104,yy+5,t,15,'end')
        bar(112,yy-9,v*scale,18,blue if j<2 or not unit else '#647784')
        label(119+v*scale,yy+5,f'{v:g}{unit}',15,'start',bold=True)
    line(112,top-16,112,yy+16,ink)
line(12,242,348,242)
label(12,435,'The film showed no broken glass.',15,'start',bold=True)
save('wording-memory-study-redraw',452,'Speed estimates and later reports','Mean mph by verb ranged from 31.8 to 40.8. Later reports of glass in a separate experiment were 32% for smashed, 14% for hit and 12% without a speed question.')

for x,c,s in [(14,blue,'Meets standard'),(201,'#647784','Doesn’t')]:
    bar(x,15,14,14,c)
    label(x+20,28,s,15,'start')
for yy,t,a,b in [(81,'Broad pool',1600,2400),(157,'Preselected pool',4000,1500)]:
    label(14,yy-11,t,16,'start',bold=True)
    for start,v,c in [(0,a,blue),(a,b,'#647784')]:
        bar(14+start*.05,yy,v*.05,34,c)
        label(14+(start+v/2)*.05,yy+22,f'{v:,}',15,color='white',bold=True)
    label(21+(a+b)*.05,yy+22,f'{a+b:,}',16,'start',bold=True)
for k in range(6):
    x=14+k*50
    line(x,204,x,209,muted)
    label(x,227,f'{k*1000:,}',14,color=muted)
line(14,204,289,204,muted)
label(152,251,'Applicants who pass',15)
save('hiring-screen-positive-pools',266,'Who passes the hiring screen?','Of 4,000 passes in the broad pool, 1,600 meet the standard and 2,400 do not. In the preselected pool 4,000 of 5,500 meet it and 1,500 do not.')

x=lambda v: 37+3*v
y=lambda v: 258-21*v
label(37,25,'Utility',16,'start',bold=True)
axes(x,y,range(0,101,25),range(0,11,2))
line(x(0),y(0),x(100),y(10),muted,2,'5 4')
curve([(x(i/5),y(math.sqrt(i/5))) for i in range(501)])
for v in [25,50]:
    line(x(v),y(5),x(v),y(0),muted,1,'4 3')
line(x(25),y(5),x(50),y(5),warm,3)
for v in [25,50]:
    dot(x(v),y(5),warm,5)
    line(x(v),223,x(v),237,warm,1.7)
line(x(25),230,x(50),230,warm,1.7)
label(103,143,'Sure 25',15,'end',blue,True)
label(199,160,'Average utility 5',15,'start',ink,True)
bar(116,204,67,17,'white')
label(149,218,'25 units',15,color=warm,bold=True)
label(187,307,'Final wealth',16)
save('expected-utility-wealth',322,'The certainty equivalent','A chord joins (0,0) and (100,10). Its midpoint at wealth 50 gives utility 5, the same as sure wealth 25 on the square-root curve.')

x=lambda v: 52+2.86*v
y=lambda v: 295-2.27*v
label(12,23,'Chance of missing the event',17,'start',bold=True)
key(20,48,blue,'1% per draw')
key(195,48,warm,'5% per draw','6 3')
axes(x,y,range(0,101,20),range(0,101,20),yf=lambda v:f'{v}%')
for n in [7,15]:
    line(x(n),y(100),x(n),y(0)-24,muted,1,'2 4')
    label(x(n),y(0)-9,n,14,bold=True)
for p,c,d in [(.01,blue,'none'),(.05,warm,'6 3')]:
    points=[(x(n),y(100*(1-p)**n)) for n in range(101)]
    curve(points,c,2.6,d)
    for n in [7,15]:
        dot(*points[n],c,4.2)
label(87,145,'70%',15,'start',warm,True)
label(195,343,'Independent draws from the risky option',15)
save('experience-rare-event-sampling',361,'Rare events can be absent','The chance of no event in n independent draws is (1 − p) raised to n. Dots show seven and fifteen draws for one and five percent event rates.')

x=lambda v: 42+22.6*v
y=lambda v: 310-2.25*v
label(12,22,'Discount factor',17,'start',bold=True)
key(12,45,blue,'Exponential')
key(177,45,muted,'Hyperbolic','6 3')
key(12,66,warm,'Quasi-hyperbolic')
axes(x,y,[0,3,6,9,12],range(0,101,20),yf=lambda v:f'{v/100:g}')
for yy in range(0,101,20):
    line(x(12),y(yy),x(13),y(yy),grid if yy else muted)
for f,c,d in [(lambda v:.95**v,blue,'none'),(lambda v:1/(1+.15*v),muted,'6 3'),(lambda v:.70*.95**v,warm,'none')]:
    curve([(x(i/20),y(100*f(i/20))) for i in range(261)],c,2.5,d)
dot(x(0),y(100),warm,5)
dot(x(0),y(70),'white',4.5,warm,2)
label(190,358,'Months until payment',16)
save('discount-model-crossover',375,'Delay and the weight on a payment','All three factors equal one today. For a positive delay approaching zero the quasi-hyperbolic factor approaches 0.70. The other curves are continuous.')

panels=json.loads(Path('figures-src/dopamine-schematics.json').read_text())['panels']
for i,(k,t) in enumerate(zip('ABCD',['Unexpected reward','Predicted reward','Reward omitted','Reward delayed'])):
    z=panels[k]
    pts=list(zip(z['xVal'],z['yVal']))
    baseline=81+128*i
    label(12,baseline-55,f'{k}   {t}',17,'start',bold=True)
    line(32,baseline,337,baseline,'#98aebd')
    for s,off in [('+',-26),('0',5),('−',36)]:
        label(16,baseline+off,s,14,color=muted)
    for v,txt in [(1,'Cue'),(4,'Reward' if i<2 else 'Due')]+([(5,'Late')] if i==3 else []):
        line(32+50*v,baseline-41,32+50*v,baseline+37,muted,1,'3 3')
        label(32+50*v,baseline+51,txt,14,color=muted)
    if i==3:
        # Delay the omission segment alone by .4 to align the expected time.
        # Only zero-valued points are removed between that segment and delivery.
        assert all(v==0 for t,v in pts if 4.1<t<=4.5)
        pts=[(t+(.4 if 3.6<=t<=4.1 else 0),v) for t,v in pts if not 4.1<t<=4.5]
    assert all(a[0]<b[0] for a,b in zip(pts,pts[1:]))
    curve([(32+50*t,baseline-36*v) for t,v in pts])
label(180,546,'Time from the start of each trial',15)
save('reward-prediction-error-abcd',563,'Schematic firing relative to baseline','With learning the burst shifts to the cue. Omission causes a dip at the expected time. A late reward follows that dip with a burst. Amplitudes are illustrative.')


label(12,23,'Judged unfair or very unfair',17,'start',bold=True)
label(12,56,'Same $200 increase on a scarce car',16,'start',bold=True)
label(12,220,'Other transactions',16,'start',bold=True)
line(12,194,348,194)
for yy,s,p in [(82,'List price to $200 above list  (n = 130)',71),(141,'$200 below list to list price  (n = 123)',42),(246,'Shovel after a storm, $15 to $20  (n = 107)',82),(305,'Lettuce, cost and price up $0.30  (n = 101)',21)]:
    label(12,yy,s,15,'start')
    bar(12,yy+9,280,14,'#e7edf1')
    bar(12,yy+9,2.8*p,14,blue)
    label(347,yy+22,f'{p}%',16,'end',bold=True)
save('fairness-entitlements-redraw',348,'Fairness judgments in separate samples','A car surcharge was rated unfair by 71% versus 42% for ending a discount. Responses in two other settings were 82% for a snow shovel and 21% for lettuce.')

for x,t,y0,y1 in [(49,'Target',55,140),(130,'A',75,140),(202,'B',45,145),(274,'C',55,140)]:
    line(x,y0,x,y1,ink,4)
    label(x,170,t,16,bold=True)
save('asch-line-comparison',188,'Choose a comparison line','In drawing units the target measures 85, A measures 65, B measures 100 and C measures 85.',320)

def paired(name,title,groups,cats,values,start,maxval,unit,desc):
    label(12,24,title,17,'start',bold=True)
    for i,group in enumerate(groups):
        top=58+i*115
        label(12,top,group,16,'start',bold=True)
        for j,t in enumerate(cats):
            yy=top+28+34*j
            v=values[i][j]
            label(start-9,yy+5,t,14,'end')
            w=(300-start)*v/maxval
            bar(start,yy-9,w,18,[blue,warm][j])
            label(start+w+6,yy+5,f'{v:g}{unit}',15,'start',bold=True)
        line(start,top+14,start,top+76,ink)
        if i==0: line(12,top+88,348,top+88)
    save(name,265,title,desc)

paired('mimicry-study-redraw','Participant actions per minute',['Participant rubs face','Participant shakes foot'],['Partner rubs face','Partner shakes foot'],[(.57,.35),(.45,.73)],157,.8,'','With a face-rubbing versus foot-shaking partner, face rubs per minute average 0.57 versus 0.35 and foot shakes 0.45 versus 0.73.')
paired('culture-honor-study-redraw','Mean change in cortisol',['Raised in the U.S. South','Raised in the U.S. North'],['Control','Insult'],[(42,79),(39,33)],90,80,'%','Control and insult group means are 42% and 79% in the South and 39% and 33% in the North. Upbringing was measured.')

label(180,30,'Price rises',18,bold=True)
label(274,166,'Buyers expect',16,bold=True)
label(274,186,'resale gains',16,bold=True)
label(80,166,'More buyers',16,bold=True)
label(80,186,'place orders',16,bold=True)
add(f'<path fill="none" stroke="{blue}" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" d="M239 27 Q304 48 281 134 M275 121 L281 134 L293 125 M239 202 Q180 243 121 202 M135 199 L121 202 L125 216 M79 134 Q56 48 121 27 M107 22 L121 27 L114 41"/>')
save('asset-bubble-feedback',241,'A possible price feedback loop','Higher prices may raise expected resale gains, prompting additional buying that can raise prices again.')

label(15,24,'Motivation to examine the proposal',16,'start',bold=True)
line(53,50,53,274,ink,1.8)
line(53,274,340,274,ink,1.8)
label(46,57,'High',14,'end',muted)
label(46,273,'Low',14,'end',muted)
label(53,295,'Low',14,color=muted)
label(332,295,'High',14,color=muted)
label(193,321,'Ability to evaluate it now',16,bold=True)
for x,y,c in [(90,86,blue),(299,232,warm)]:
    dot(x,y,c,6)
label(102,83,'Interested specialist',15,'start',blue,True)
label(102,102,'with little time',15,'start',blue)
label(286,227,'Expert with little',15,'end',warm,True)
label(286,246,'at stake',15,'end',warm)
save('elaboration-quadrant',337,'Two listeners in the same meeting','The rushed specialist has high motivation and little opportunity to evaluate the proposal. A well-informed colleague has ample ability but little incentive.')

label(12,24,'Tone identified correctly',17,'start',bold=True)
x=lambda v: 152+1.6*v
for v in [0,50,100]:
    if v!=100: line(x(v),72,x(v),326,muted if v==50 else grid,1.3,'4 3' if v==50 else 'none')
    label(x(v),58,'50% chance' if v==50 else f'{v}%',14,color=muted)
for i,(s,vals) in enumerate([('Email',[78,89,56]),('Voice',[78,91,73])]):
    y=90+130*i
    label(12,y,s,16,'start',bold=True)
    for j,t in enumerate(['Sender forecast','Receiver estimate','Actual accuracy']):
        yy=y+25+31*j
        label(143,yy+5,t,15,'end')
        line(152,yy,x(vals[j]),yy,blue if j<2 else warm,3)
        dot(x(vals[j]),yy,blue if j<2 else warm,5)
        label(x(vals[j])+10,yy+5,f'{vals[j]}%',15,'start',bold=j==2)
save('tone-decoding-estimates',340,'Estimated and actual accuracy','Sender, receiver and actual percentages are about 78, 89 and 56 for email and 78, 91 and 73 for voice. Chance accuracy is 50%.')

# Preserve x coordinates by a common affine transformation. Separate the symbols vertically.
name='lie-cues-belief-gap'
raw=source(name)
observed=re.findall(r'<circle cx="(\d+)" cy="\d+" r="9"',raw)
students=re.findall(r'<path d="M (\d+) \d+ L \d+ \d+ L \d+ \d+ L \d+ \d+ Z"',raw)[1:]
professionals=re.findall(r'<rect x="(\d+)" y="\d+" width="18" height="18" rx="2"/>',raw)
assert len(observed)==9 and len(students)==len(professionals)==7
def marker(x,y,i):
    if i==0: dot(x,y,ink,4.7)
    if i==1: add(f'<path d="M{x:g} {y-5.8:g}l5.8 5.8 -5.8 5.8 -5.8 -5.8Z" fill="{warm}"/>')
    if i==2: bar(x-4.4,y-4.4,8.8,8.8,blue)
for i,(xx,s) in enumerate([(12,'Observed r'),(122,'Students'),(220,'Professionals')]):
    marker(xx,19,i)
    label(xx+11,24,s,14,'start',bold=True)
x=lambda v: 21+(int(v)-195)*.55
for v,t in [(195,'−.2'),(300,'0'),(404,'.2'),(509,'.4'),(613,'.6'),(718,'.8')]:
    line(x(v),53,x(v),505,'#8195a3' if v==300 else grid,1,'4 3')
    for yy in (47,525): label(x(v),yy,t,14,color=muted)
for j,t in enumerate(re.findall('<text x="177".*?>([^<]+)</text>',raw)):
    y=92+j*50
    line(x(195),y,x(770),y,grid)
    add(f'<rect x="14" y="{y-34}" width="205" height="20" fill="white"/>')
    label(17,y-18,t,15,'start')
    marker(x(observed[j]),y,0)
    if j<7:
        marker(x(students[j]),y-6,1)
        marker(x(int(professionals[j])+9),y+6,2)
    else:
        label(333,y-4,'Beliefs unavailable',14,'end',muted)
label(180,552,'Effect size on the source scale',15)
save(name,567,'Observed associations and beliefs','Nine observed correlations and seven pairs of beliefs. Student and professional estimates on foot and leg movements coincide horizontally. No beliefs were reported for nodding or hand movements.')

x=lambda v: 136+(v-80)*4.85
for v in range(80,121,10):
    line(x(v),42,x(v),252,muted if v==100 else grid,1.2,'4 3' if v==100 else 'none')
    label(x(v),29,'$'+str(v),14,bold=v==100)
for i,(t,a,b) in enumerate([('Point offer',100,100),('Backdown',80,100),('Bracketing',90,110),('Bolstering',100,120),('Higher point',120,120)]):
    yy=64+42*i
    label(11,yy+5,t,15,'start')
    line(x(a),yy,x(b),yy,blue,4)
    for v in set([a,b]): dot(x(v),yy,blue if a!=b else warm,6)
label(233,277,'Offer per person',15,bold=True)
save('offer-ranges',293,'Opening offers relative to $100','A $100 point, ranges of $80 to $100, $90 to $110 and $100 to $120, and a $120 point offer.')

for i,t in enumerate(['Low bias','High bias']):
    label(117+i*158,25,t,16,bold=True)
for j,t in enumerate(['Low noise','High noise']):
    cy=107+j*159
    add(f'<g transform="translate(21 {cy}) rotate(-90)">')
    label(0,0,t,16,bold=True)
    add('</g>')
    for i in [0,1]:
        cx=117+i*158
        for r in [71,49,26]:
            dot(cx,cy,'#f9fbfc' if r!=49 else '#eef3f6',r,'#8ca5b5',1)
        line(cx-9,cy,cx+9,cy,ink,1.8)
        line(cx,cy-9,cx,cy+9,ink,1.8)
        for dx,dy in [(10,2),(-10,-2),(6,-9),(-6,9),(-5,-7),(5,7)]:
            k=1 if not j else 3.5
            dot(cx+24*i+dx*k,cy-12*i+dy*k,blue,4.1)
save('bias-and-noise',350,'Average error and dispersion','Columns change the displacement of the mean from the benchmark. Rows change the spread of repeated judgments around that mean.')

x=lambda v: 23+3.12*v
label(x(30),29,'30% forecast',16,color=warm,bold=True)
line(x(30),40,x(30),81,warm,2)
for v,t in [(20,'A · 20%'),(60,'B · 60%')]:
    line(x(v),62,x(v),130,blue,2.5)
    label(x(v),152,t,16,color=blue,bold=True)
line(23,81,335,81,ink,2)
for v in range(0,101,10):
    line(x(v),76,x(v),86,ink)
for v in [0,40,80,100]:
    label(x(v),108,f'{v}%',14,color=muted)
dot(x(30),81,warm,6)
label(180,185,'Probability of rain',16,bold=True)
save('ai-same-forecast-different-values',201,'Two thresholds for moving indoors','A has a 20 percent cutoff. B has a 60 percent cutoff. A dot marks the shared forecast of 30 percent.')

name='schelling-emergence'
raw=source(name)
for i,(t,c) in enumerate([('Group A','#236b8e'),('Group B','#c44e52'),('Vacant','white')]):
    dot(25+118*i,21,c,6,'#8b9dab')
    label(36+118*i,26,t,14,'start')
for i,(pos,t,s) in enumerate([(45,'1   Random start','0.48'),(505,'2   One sweep · 36 moves','0.64'),(965,'3   Four sweeps · 44 moves','0.68')]):
    yy=57+280*i
    label(16,yy,t,15,'start',bold=True)
    label(343,yy,s,16,'end',blue,True)
    fragment=raw.split(f'id="panel-{pos}"')[1].split('</g>')[0]
    circles=re.findall('<circle .*?/>',fragment)
    assert len(circles)==252
    add(f'<g transform="translate({-pos-15} {yy+24-244})">')
    elements.extend(circles)
    add('</g>')
save(name,880,'Mean share of same-group neighbors','The original 18 by 14 grids show the same run in successive sweeps. The mean share of same-group neighbors rises from .48 to .64 and .68.')

with (assets/'source/selected-literature-simulation.csv').open() as f:
    rows=list(csv.DictReader(f))
all_values=[float(r['estimate']) for r in rows]
selected=[float(r['estimate']) for r in rows if r['visible_under_rule']=='True']
assert (len(all_values),len(selected),sum(v<0 for v in selected))==(2000,328,4)
x=lambda v: 49+(v+.8)*147
label(x(.2),24,'True effect +0.20',15,color=warm,bold=True)
bins=[-.8+.08*i for i in range(26)]
for i,vs in enumerate([all_values,selected]):
    y=224+214*i
    label(10,y-166,['All 2,000 studies','328 with p < .05'][i],16,'start',bold=True)
    label(346,y-166,f'Mean {sum(vs)/len(vs):.3f}',15,'end',muted)
    for p in (0,25,50):
        line(49,y-2.85*p,343,y-2.85*p,grid if p else muted)
        label(42,y-2.85*p+5,f'{p}%',14,'end',muted)
    counts=[sum(a<=v<b for v in vs) for a,b in zip(bins,bins[1:])]
    assert sum(counts)==len(vs)
    for a,b,n in zip(bins,bins[1:],counts):
        h=n/len(vs)*285
        if n: bar(x(a)+.4,y-h,x(b)-x(a)-.8,h,blue)
    if i:
        for v in (-.8,-.4,0,.4,.8,1.2):
            label(x(v),y+21,f'{v:g}'.replace('-','−'),14,color=muted)
        label(112,y-49,'4 negative',14)
        label(112,y-32,'estimates',14)
        line(112,y-25,x(sum(v for v in selected if v<0)/4),y-9,ink,1.3)
line(x(.20),33,x(.20),438,warm,2,'5 4')
label(193,489,'Estimated effect in standard deviations',15)
save('selected-literature-simulation',505,'Study shares within each set','Same bins and percentage scales for all 2,000 simulated estimates and the 328 selected studies. Four selected estimates were negative. The true effect is 0.20.')
