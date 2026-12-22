/* Offline layout and chart round trip for the compact chapter. */
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const dir = path.resolve(__dirname,'../../../Build');
const file = require('node:url').pathToFileURL(path.join(dir,'Alignment.html')).href;
(async () => {
 const browser = await chromium.launch({headless:true,executablePath:process.env.CHROMIUM});
 try {
  const issues=[];
  for (const javaScriptEnabled of [true,false]){
   const page = await browser.newPage({offline:true,javaScriptEnabled,viewport:{width:1250,height:910}});
   page.on('pageerror', e=>issues.push(e.message));
   page.on('request', r=>{if(/^https?:/.test(r.url()))issues.push(r.url())});
   await page.goto(file);
   const article=page.locator('#alignment');
   assert.equal(await article.locator('tbody tr').count(),12);
   assert.equal(await article.locator('h3[id^="ALIGN."]').count(),9);
   assert.equal(await article.locator('img').count(),1);
   assert.ok(await article.locator('img').evaluate(i=>i.complete && i.naturalWidth===912));
   for(const width of (javaScriptEnabled ? [1250,800,375,320] : [375])){
    await page.setViewportSize({width,height:900});
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
    const over=await article.evaluate(a=>[...a.querySelectorAll('h1,h2,h3,p,figure,nav')].filter(n=>n.scrollWidth>n.clientWidth+2||n.getBoundingClientRect().right>innerWidth+3).map(n=>n.innerText.slice(0,40)));
    assert.deepEqual(over,[]);
    if(width===1250) await article.locator('figure').screenshot({path:path.join(dir,'alignment-example.png')});
   }
   await page.locator('body>nav a[href="#ALIGN.THM002"]').click();
   await page.waitForURL(/#ALIGN.THM002$/);
   await page.emulateMedia({media:'print'});
   assert.ok(await article.locator('img').isVisible());
   await page.emulateMedia({media:'screen'});
   if(javaScriptEnabled){
    await page.setViewportSize({width:1250,height:910});
    await page.locator('a[href$="#chart-align-replace"]').first().click({timeout:145000});
    await page.waitForURL(/#chart-align-replace$/);
    await page.locator('#chart-align-replace a[href="#ALIGN.THM002"]').first().click();
    await page.waitForURL(/#ALIGN.THM002$/);
    assert.equal(await page.locator('#alignment tbody tr').count(),12);
   }
   await page.close();
  }
  assert.deepEqual(issues,[]);
  console.log('PASS | 9 results, 12 layers, 4 widths, static and print reads, diagram and chart round trip');
 } finally {await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1;});
