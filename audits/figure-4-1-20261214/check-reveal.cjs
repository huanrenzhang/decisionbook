// From project root, run node audits/figure-4-1-20261214/check-reveal.cjs WORKDIR
// Optionally pass the unpacked EPUB directory (the one containing text/) as a second argument.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL, fileURLToPath } = require("node:url");
const { chromium } = require("playwright");

const work = path.resolve(process.argv[2]);
fs.mkdirSync(work, { recursive: true });
const html = pathToFileURL(path.resolve("docs/chapters/04-predictive-mind.html")).href;
const original = fs.readFileSync(path.join(__dirname, "version-b.png"));
const scene = fs.readFileSync("figures/recognition-grayscale-reveal.png");
const first = "#fig-recognition-two-tone";
const answer = "#fig-recognition-grayscale";
const panel = "details.recognition-switch";
const replay = panel + " summary > img";
const control = panel + " .reveal-action";
const screenshots = (width, mode) => ({path:path.join(work,mode+"-"+width+".png"),
  animations:"disabled",style:"#quarto-header,.quarto-secondary-nav{visibility:hidden!important}"});

async function image(page, selector, target) {
  const img = page.locator(selector);
  assert.equal(await img.count(), 1);
  const src = await img.evaluate(async i => {
    await i.decode();
    if (i.naturalWidth !== 1536 || i.naturalHeight !== 1024) throw Error("Image dimensions changed");
    return i.src;
  });
  assert(fs.readFileSync(fileURLToPath(src)).equals(target), "Wrong asset in "+selector);
  const box = await img.boundingBox();
  assert(box && box.width > 250 && box.width < page.viewportSize().width+1, selector+" not fitted");
  assert(Math.abs(box.width/box.height-1.5)<.01, selector+" aspect ratio changed");
  return box;
}

async function numbers(page) {
  for (const [id,label] of [[first,"4.1"],[answer,"4.4"]]) {
    const cap = await page.locator(id+" figcaption").textContent();
    assert(cap.trim().replace(/\s+/g," ").startsWith("Figure "+label+":"),cap);
  }
}

async function web(browser, width, js = true) {
  const page = await browser.newPage({viewport:{width,height:900},javaScriptEnabled:js,
    reducedMotion:"reduce",hasTouch:width<500});
  await page.route("**/*",route=>route.request().url().startsWith("file:")?route.continue():route.abort());
  page.setDefaultTimeout(7500);
  await page.goto(html);
  await numbers(page);
  const photo = page.locator(answer+" img");
  const checkClosed = async () => {
    assert(!await photo.isVisible(), "Unexpected grayscale image");
    assert(!await page.locator(panel).evaluate(d=>d.open));
    assert(!/\b(dog|dalmatian)\b/i.test(await page.locator("main").innerText()), "Visible answer");
    assert(await page.locator(control+" .show-scene").isVisible());
    assert(!await page.locator(control+" .show-patches").isVisible());
  };
  await checkClosed();
  await image(page,first+" img",original);
  if(js)await page.locator(first).screenshot(screenshots(width,"opening"));
  await page.locator('#patches-become-a-scene a[href="#recognition-reveal"]').click();
  await page.waitForURL(/#recognition-reveal$/);
  await page.locator(control).evaluate(el=>el.scrollIntoView({block:"center",behavior:"instant"}));
  await page.locator(control).hover();
  await checkClosed();
  const before = await image(page,replay,original);
  const yInPanel = async selector => page.locator(selector).evaluate(el =>
    el.getBoundingClientRect().top - el.closest("details").getBoundingClientRect().top);
  const top = await yInPanel(replay);
  if(js)await page.locator(panel).screenshot(screenshots(width,"closed"));
  const button = page.locator(control);
  if (width<500) await button.tap();
  else await button.click();
  assert(await photo.isVisible());
  assert(!await page.locator(replay).isVisible());
  assert(await page.locator(control+" .show-patches").isVisible());
  const after = await image(page,answer+" img",scene);
  assert(Math.abs(after.width-before.width)<2 && Math.abs(after.height-before.height)<2);
  assert(Math.abs(await yInPanel(answer+" img")-top)<2, "Image moved in the reveal");
  assert(/Dalmatian/i.test(await page.locator("main").innerText()));
  if(js)await page.locator(panel).screenshot(screenshots(width,"opened"));
  await button.click();
  await checkClosed();
  await image(page,replay,original);
  await page.locator(panel+" summary").focus();
  await page.keyboard.press("Enter");
  assert(await photo.isVisible());
  await page.keyboard.press("Space");
  await checkClosed();
  await page.locator(replay).click();
  assert(await photo.isVisible());
  await button.click();
  await checkClosed();
  if(js && width>500){
    await page.emulateMedia({media:"print"});
    assert(await photo.isVisible(), "Printed chapter should include the grayscale cue");
    assert(!await button.isVisible(), "Printed chapter should omit interactive controls");
    await page.emulateMedia({media:"screen"});
    await page.goto(html+"#recognition-reveal");
    await page.reload();
    await checkClosed();
  }
  console.log("Web",width,js?"JS":"no JS",before.width,before.height,after.width,after.height,"PASS");
  await page.close();
}

async function epub(browser, dir, width) {
  const text = path.join(path.resolve(dir),"text");
  const file = fs.readdirSync(text).find(f=>f.endsWith(".xhtml") &&
    fs.readFileSync(path.join(text,f),"utf8").includes('id="fig-recognition-two-tone"'));
  const page = await browser.newPage({viewport:{width,height:930},javaScriptEnabled:false});
  await page.route("**/*",route=>route.request().url().startsWith("file:")?route.continue():route.abort());
  await page.goto(pathToFileURL(path.join(text,file)).href);
  await numbers(page);
  assert.equal(await page.locator(panel+", "+control).count(),0);
  assert.equal(await page.locator(answer).evaluate(el=>el.closest('details')===null),true);
  const a=await image(page,first+" img",original),b=await image(page,answer+" img",scene);
  for(const [id,title] of [[first,"epub-first"],[answer,"epub-cue"]]){
    await page.locator(id).screenshot(screenshots(width,title));
  }
  console.log("EPUB",width,a.width,a.height,b.width,b.height,"PASS");
  await page.close();
}

(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"});
 try {
   await web(browser,1300);
   await web(browser,390);
   await web(browser,800,false);
   if(process.argv[3])for(const w of [720,390])await epub(browser,process.argv[3],w);
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exit(1)});
