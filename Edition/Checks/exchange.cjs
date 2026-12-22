/* Playwright check of the short chapter, including the handoff to the assembled reader. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const file=require('node:url').pathToFileURL(path.resolve(__dirname,'../../../Build/Twin_Wheel.html')).href;
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM});
try{
 const requests=[];
 for (const useJS of [true,false]){
 const pg=await browser.newPage({viewport:{width:1250,height:940},offline:true,javaScriptEnabled:useJS});
 pg.on('pageerror',e=>requests.push(e.message));
 pg.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
 await pg.goto(file,{timeout:145000});
 const art=pg.locator('#exchange');
 assert.equal(await art.locator('img').count(),1);
 assert.ok(await art.locator('img').evaluate(i=>i.complete&&i.naturalHeight>0));
 await pg.locator('body>nav a[href="#EXCH.EX001"]').click();
 if(useJS){
  const count=async()=>pg.locator('#ex-grid .ex-pass').count();
  assert.equal(await count(),15);
  assert.match(await pg.locator('#ex-score').innerText(),/15 twin pairs.*9/);
  await pg.locator('#ex-least').click();
  assert.equal(await count(),7);
  assert.match(await pg.locator('#ex-score').innerText(),/Shifted mask/);
  await pg.locator('#ex-origin').click();
  assert.equal(await count(),15);
  await pg.locator('#ex-phase-17').selectOption({index:1});
  assert.equal(await count(),12);
  await pg.locator('#ex-origin').click();
  // Compare each displayed count with a separate direct modular calculation.
  const bins=await pg.evaluate(()=>{
    let counts={};
    const controls=Array.from(document.querySelectorAll('#ex-controls select'));
    const centres=Array.from({length:270},(_,i)=>i+19).filter(x=>x%6===0&&![1,4].includes(x%5));
    const primes=[7,11,13,17];
    for(let i=0;i<17017;i+=53){
      let r=i;
      const t=primes.map((p,j)=>{const a=r%p;r=Math.floor(r/p);controls[j].value=String(a);return a});
      controls[0].dispatchEvent(new Event('change'));
      const actual=Array.from(document.querySelectorAll('#ex-grid .ex-pass'),it=>Number(it.firstChild.nodeValue));
      const expected=centres.filter(x=>primes.every((p,j)=>(x-t[j]-1)%p!==0&&(x-t[j]+1)%p!==0));
      if(actual.join()!=expected.join())throw new Error('Mismatch at '+i);
      counts[i]=actual.length;
    }
    return Object.keys(counts).length;
  });
  assert.equal(bins,322);
  await pg.locator('#ex-origin').click();
 } else assert.equal(await pg.locator('#ex-wheel').isVisible(),false);
 for(const width of (useJS?[1250,800,375,320]:[375])){
  await pg.setViewportSize({width,height:900});
  assert.equal(await pg.evaluate(()=>document.documentElement.scrollWidth),width);
  const over=await art.evaluate(a=>Array.from(a.querySelectorAll('h1,h2,h3,p,img,figcaption,figure,nav,button,select')).filter(x=>x.scrollWidth>x.clientWidth+2||x.getBoundingClientRect().right>innerWidth+3).map(x=>[x.localName,x.innerText?.slice(0,35)]));
  console.log('overflows',width,over);assert.equal(over.length,0);
  if(useJS&&[1250,375].includes(width))await pg.locator('#ex-wheel').screenshot({path:path.resolve(__dirname,'../../../Build/exchange-'+width+'.png')});
 }
 await pg.emulateMedia({media:'print'});
 assert.ok(!await pg.locator('#ex-wheel').isVisible());
 await pg.emulateMedia({media:'screen'});
 if(useJS){
    await pg.setViewportSize({width:1250,height:940});
    await pg.locator('a[href$="#chart-wheel-seventeen"]').first().click({timeout:135000});
    await pg.waitForURL(/#chart-wheel-seventeen$/);
    await pg.locator('#chart-wheel-seventeen a[href="#EXCH.EX001"]').first().click();
    await pg.waitForURL(/#EXCH.EX001$/);
    assert.equal(await pg.locator('#ex-grid .ex-pass').count(),15);
    await pg.locator('#ex-least').click();
    assert.equal(await pg.locator('#ex-grid .ex-pass').count(),7);
    await pg.locator('#giants a[href="#exchange"]').first().click();
    await pg.waitForURL(/#exchange$/);
 }
 await pg.close();
 }
 assert.deepEqual(requests,[]);
 console.log('PASS site action, prime controls, 322 placements, four widths, printed and static reading, integrated chart handoff.');
}finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1;});
