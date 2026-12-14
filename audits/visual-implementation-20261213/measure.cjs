// From the book root, run node audits/visual-implementation-20261213/measure.cjs WORKDIR.
// WORKDIR must contain floats.json from qa_float_references.py and reader/EPUB (unpacked book).
// Requires Playwright and Chrome or Chromium. No network requests are permitted.
const fs=require('node:fs'),path=require('node:path'),{chromium}=require('playwright');
const tmp=path.resolve(process.argv[2]),root=process.cwd();
const defs=JSON.parse(fs.readFileSync(path.join(tmp,'floats.json'))).floats;
const config=fs.readFileSync('_quarto-html.yml','utf8');
const sources=[...config.matchAll(/^\s*-\s+(?:part:\s+)?(\S+\.qmd)\s*$/gm)].map(m=>m[1]);
const results=Object.fromEntries(defs.map(e=>[e.id,{}]));
const chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const openBook=async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||(fs.existsSync(chrome)?chrome:undefined)});
 try{
 const ctx=await browser.newContext({reducedMotion:'reduce'}),web=path.join(root,'docs'),epub=path.join(tmp,'reader','EPUB');
 await ctx.route('**/*',r=>{
   const u=new URL(r.request().url()),base=u.host==='epub.test'?epub:u.host==='web.test'?web:null;
   if(!base)return r.abort();
   const file=path.resolve(base,'.'+decodeURIComponent(u.pathname));
   if(!file.startsWith(base+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile())return r.abort();
   return r.fulfill({path:file,...(file.endsWith('.xhtml')?{contentType:'application/xhtml+xml'}:{})});
 });
 const page=await ctx.newPage(), sheet=await ctx.newPage();
 const transient='#quarto-header,.quarto-secondary-nav,.quarto-title-block .quarto-title-banner {visibility:hidden!important}';
 page.setDefaultTimeout(7000);
 for(const mode of ['web','epub']){
   for(const [si,src] of sources.entries()){
    const ids=defs.filter(d=>d.file===src).map(d=>d.id).filter(k=>!(mode==='epub'&&k==='fig-hollow-face-illusion'));
    if(!ids.length)continue;
    const url=mode==='web'?'http://web.test/'+src.replace('.qmd','.html'):'http://epub.test/text/ch'+String(si+1).padStart(3,'0')+'.xhtml';
    await page.goto(url,{waitUntil:'load'});
    await page.evaluate(async()=>{
      for(const d of document.querySelectorAll('details'))d.open=true;
      for(const d of document.querySelectorAll('main .collapse'))d.classList.add('show');
      for(const i of document.images)i.loading='eager';
      await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));
      await document.fonts.ready;
    });
    for(const width of (mode==='web'?[1300,390]:[720,390])){
      await page.setViewportSize({width,height:900});
      const data=await page.evaluate(async ids=>{
        await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
        const read=t=>t?.textContent?.trim().replace(/\s+/g,' '),sz=e=>[e.offsetWidth,e.offsetHeight];
        return ids.map(id=>{
          const el=document.getElementById(id);
          if(!el)throw Error(id);
          const isFig=id.startsWith('fig-'), obj=el.querySelector(isFig?'img':'table'),box=el.querySelector('[aria-describedby]')||el;
          if(!obj)throw Error(id+' missing media');
          const cells=[...obj.querySelectorAll('th,td')],rows=[...obj.querySelectorAll('tr')],tc=el.querySelector('figcaption')||el.querySelector('caption');
          const scrollers=[box,obj,...[...el.querySelectorAll('div')]].filter(e=>e.clientWidth>0&&e.scrollWidth-e.clientWidth>2&&/scroll|auto/.test(getComputedStyle(e).overflowX));
          return {id,caption:read(tc),size:sz(obj),pane:box.clientWidth,
           ...(scrollers.length?{pan:Math.max(...scrollers.map(e=>e.scrollWidth-e.clientWidth))}:{}),
           ...(isFig?{url:obj.src,alt:obj.getAttribute('alt'),natural:[obj.naturalWidth,obj.naturalHeight]}:
            {rows:rows.length,columns:Math.max(...rows.map(t=>t.cells.length)),cells:cells.map(t=>read(t)),maxCell:Math.max(...cells.map(t=>t.offsetHeight)),overflow:cells.filter(t=>t.scrollWidth>t.clientWidth+3&&getComputedStyle(t.closest('thead')||t).position!=='absolute').length, minCol:Math.min(...cells.map(t=>t.clientWidth)),stackedNarrow:cells.filter(t=>t.tagName.toLowerCase()==="td"&&getComputedStyle(t).display==="block"&&t.clientWidth<obj.clientWidth*.85).length})};
        });
      },ids);
      for(const d of data){
        const {id,caption,alt,url:asset,natural,rows,columns,cells,...dims}=d;
        if(!dims.size[0]||!dims.size[1]||(natural&&!natural[0]))console.log('Dimension issue',mode,width,id);
        const rec=results[id];rec[mode+width]=dims;
        if(mode==='web'&&width===1300)Object.assign(rec,{caption,alt,asset:asset?.replace('http://web.test/',''),natural,rows,columns,cells});
        if(mode==='epub'&&width===720)Object.assign(rec,{eAsset:asset?.replace('http://epub.test/',''),eCaption:caption});
        if((mode==='web'&&width===1300&&asset)||(width===390&&["tbl-evidence-designs","tbl-beauty-contest-groups","tbl-finance-anomalies","tbl-mpharm-packages","fig-sensory-windows", "fig-sensory-orientation", "fig-framing-three-windows", "fig-street-reveal", "tbl-monty-hall-rules", "tbl-subscription-menus", "tbl-discount-preference", "tbl-ai-rain-losses", "tbl-21-1", "tbl-tactic-diagnostic", "tbl-hygiene-process-outcome-response", "tbl-27-claim-evidence", "tbl-hiring-committee-record", "tbl-example-part-1", "tbl-34-deeper-questions", "fig-context-b13-demonstration", "fig-reward-prediction-error-shift", "fig-schelling-emergence", "fig-stroop-interference-lab", "fig-asch-line-comparison", "fig-perception-context-lab", "fig-lie-cues-belief-gap", "fig-discount-factor-functions", "fig-hotel-elevator-numbering", "fig-personal-mimicry-crossed-arms", "fig-daughter-finger-counting", "fig-offer-ranges", "fig-asset-bubble-feedback"].includes(id))){
          const el=page.locator('#'+id);await el.evaluate(e=>e.scrollIntoView({block:'center',behavior:'instant'}));
          await el.screenshot({path:path.join(tmp,mode+width+'-'+id+'.png'),animations:'disabled',timeout:12000,style:transient});
        }
      }
    }
   }
   console.log(mode,'finished');fs.writeFileSync(path.join(tmp,'measured.json'),JSON.stringify(results,null,1));
 }
 for(let i=0;i<defs.filter(d=>d.type==='fig').length;i+=24){
   const ids=defs.filter(d=>d.type==='fig').slice(i,i+24);
   await sheet.setViewportSize({width:1250,height:1440});
   await sheet.setContent('<style>body{display:grid;grid-template-columns:repeat(4,1fr);margin:0;font:14px Arial;}section{padding:10px;border:1px solid #bbb;height:214px}img{width:100%;height:187px;object-fit:contain;display:block}</style>'+ids.map(({id})=>'<section><img src="http://web.test/'+results[id].asset+'">'+results[id].caption.split(':')[0]+' · '+id.slice(4,29)+'</section>').join(''));
   await sheet.screenshot({path:path.join(tmp,'sheet-'+i+'.png'),fullPage:true});
 }
 for(const [id,d] of Object.entries(results)){
   if(!d.asset?.endsWith('.svg'))continue;
   await sheet.setViewportSize({width:d.web1300.size[0],height:d.web1300.size[1]});
   await sheet.goto('http://web.test/'+d.asset);
   d.svg=await sheet.evaluate(async({w,h})=>{
     const root=document.documentElement;
     root.style.width=w+'px';root.style.height=h+'px';await document.fonts.ready;
     const labels=[...root.querySelectorAll('text')].filter(e=>e.getBoundingClientRect().width);
     const outside=[],sz=[],bounds=root.getBoundingClientRect();
     for(const el of labels){
       const b=el.getBoundingClientRect(),m=el.getScreenCTM();
       if(b.left<bounds.left-1||b.right>bounds.right+1||b.top<bounds.top-1||b.bottom>bounds.bottom+1)outside.push(el.textContent.slice(0,60));
       sz.push(+(parseFloat(getComputedStyle(el).fontSize)*Math.hypot(m.a,m.b)).toFixed(1));
     }
     return {outside,n:sz.length,range:sz.length?[Math.min(...sz),Math.max(...sz)]:[],markers:root.querySelectorAll('[marker-end]').length};
   },{w:d.web1300.size[0],h:d.web1300.size[1]});
 }
 fs.writeFileSync(path.join(tmp,'measured.json'),JSON.stringify(results,null,1));
 }finally{await browser.close()}
};
openBook().catch(e=>{console.error(e);process.exit(1)});
