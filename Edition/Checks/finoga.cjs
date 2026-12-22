/* Offline inspection of the seven chapters and their printed and live examples. */
const assert=require('node:assert/strict');
const path=require('node:path');
const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const readers=path.resolve(process.env.PRIMORIAL_READERS || path.join(__dirname,'../../../Build'));
const out=process.env.PRIMORIAL_SCREENSHOTS || readers;
const file=pathToFileURL(path.join(readers,'FINOGA.html')).href;
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM});
 try {
  const issues=[];
  for(const javaScriptEnabled of [true,false]){
   const page=await browser.newPage({offline:true,javaScriptEnabled, viewport:{width:1250,height:925}});
   page.on('pageerror',e=>issues.push(e.message));
   page.on('request',r=>{if(/^https?:/.test(r.url()))issues.push(r.url())});
   await page.goto(file);
   assert.equal(await page.locator('article.ax-text').count(),7);
   const credit=page.locator('#giants p').filter({hasText:'Levent Alpöge'});
   assert.match(await credit.innerText(),/Claude.*Lean/);
   for(const url of ['https://alpo.ge/remark.pdf','https://leanprover-community.github.io/blog/posts/riemann-hypothesis/'])
     assert.equal(await credit.locator('a[href="'+url+'"]').count(),1);
   assert.equal(await page.locator('#chart-robin .ax-status').innerText().then(s=>s.toLowerCase()),'proved');
   assert.equal(await page.locator('h3[id^="FINOGA."]').count(),11);
   assert.equal(await page.locator('h3[id^="FTR."]').count(),9);
   assert.equal(await page.locator('h3[id^="GIANT."]').count(),3);
   assert.equal(await page.locator('h3[id^="PREC."]').count(),3);
   assert.equal(await page.locator('h3[id^="WIDE."]').count(),5);
   assert.equal(await page.locator('h3[id^="PIVOT."]').count(),5);
   assert.ok(await page.locator('img').evaluateAll(nodes=>nodes.length>=4&&nodes.every(i=>i.complete&&i.naturalWidth>0)));
   for(const width of javaScriptEnabled?[1250,800,375,320]:[375]){
    await page.setViewportSize({width,height:925});
    const layout=await page.evaluate(()=>({
      width:document.documentElement.scrollWidth,
      errors:[...document.querySelectorAll('h1,h2,h3,p,.fg-row,.wf-select,.wf-key,.wf-stats,#wf-grid,#wf-lab select,.ax-set tr,.ax-set td,figure,nav,.ax-uses,.ax-text li')].filter(n=>!n.closest('thead')&&n.clientWidth&&n.scrollWidth>n.clientWidth+3).slice(0,5).map(n=>n.innerText.slice(0,68))
    }));
    assert.deepEqual(layout,{width,errors:[]});
    if(width===1250){
     await page.screenshot({path:path.join(out,'finoga-opening.png')});
     await page.locator('#finoga img[alt^="Two lists pass"]').screenshot({path:path.join(out,'envelopes.png')});
     for(const [key,selector] of [['mirrors','#finoga figure'],['giants','#giants figure:has(img[alt^="Offsets"])'],['mixtures','#transport figure'],['joint','#transport figure:last-of-type'],['pivots','#pivots figure'],['wide','#wide figure'],['precision','#precision figure'],['clock','#finoga-lab']]){
       await page.locator(selector).first().screenshot({path:path.join(out,'finoga-'+key+'.png')});
     }
    }
    if(javaScriptEnabled && (width===320||width===1250)){
     await page.locator('#wf-lab').screenshot({path:path.join(out,'matching-'+width+'.png')});
    }
    if(width===375&&javaScriptEnabled){
      await page.locator('#finoga-lab').evaluate(el=>el.scrollIntoView({block:'start',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'finoga-phone.png')});
    }
   }
   if(javaScriptEnabled){
    const read=async n=>page.locator('#fg-'+n).textContent();
    assert.equal(await read('hits'),'0');
    assert.equal(await read('eta'),'0');
    assert.equal(await read('avg'),'5/7');
    assert.match(await read('cost'),/16\/7/);
    await page.locator('#fg-pivot').focus();
    await page.keyboard.press('ArrowRight');
    assert.equal(await read('eta'),'1/2');
    await page.selectOption('#fg-order','7');
    assert.match(await read('cost'),/64\/35/);
    await page.selectOption('#fg-stage','0');
    assert.equal(await read('avg'),'4/7');
    for(const [choice,expect] of [['72,30','1'],['8,40','4'],['0,210','15']]){
     await page.locator('[data-fg="'+choice+'"]').click();
     assert.equal(await read('hits'),expect);
    }
    assert.equal(await read('avg'),'0');
    assert.equal(await read('eta'),'0');
    await page.locator('[data-fg="72,18"]').click();
    const rows=await page.evaluate(()=>{
      const fg=n=>document.getElementById('fg-'+n);
      const change=(n,v)=>{fg(n).value=String(v);fg(n).dispatchEvent(new Event('input'))};
      const nums=[];
      for(let i=0;i<210;i++){
        change('start',i);
        const actual=Array.from({length:18},(_,j)=>i+j).filter(n=>[2,3,5,7].every(p=>n%p&&(n+2)%p)).length;
        if(+fg('hits').textContent!==actual)throw new Error('start '+i);
        nums.push(actual);
      }
      return nums;
    });
    assert.equal(rows.filter(n=>!n).length,24);
    const controls = await page.evaluate(()=>{
      // Sum the individual joint counts independently of the displayed bit masks.
      const tests = [2,3,5,7];
      const input = k=>document.getElementById('wf-'+k);
      const choose=(k,x)=>{input(k).value=String(x);input(k).dispatchEvent(new Event('change'))};
      let cases=0;
      for(const op of input('target').options){
        choose('target',op.value);
        const [u,h]=op.value.split(',').map(Number);
        const sets=[[],[2],[3],[5],[7],[2,3],[2,5],[2,7],[3,5],[3,7],[5,7],
                    [2,3,5],[2,3,7],[2,5,7],[3,5,7],tests];
        const rows=Array.from({length:210},(_,a)=>sets.map(s=>
          Array.from({length:h},(_,j)=>a+j+1).filter(x=>s.every(p=>(x*x-1)%p!==0)).length));
        for(let k=0;k<=4;k++){
          choose('depth',k);
          const match=rows.map((r,i)=>sets.every((s,j)=>s.length>k||r[j]===rows[u][j]));
          const values=rows.filter((_,i)=>match[i]).map(row=>row[15]);
          const ans=['size','min','max'].map(id=>Number(input(id).textContent));
          if(ans.join()!==[values.length,Math.min(...values),Math.max(...values)].join())throw Error('wrong class');
          const cells=[...input('grid').children];
          if(cells.length!==210||cells.some((cell,i)=>cell.className!==(i===u?'wf-mark':match[i]?'wf-hit':'')))throw Error('wrong phase');
          const keys=[...new Set(values)].sort((a,b)=>a-b);
          const expect=keys.map(n=>n+(n===1?' survivor at ':' survivors at ')+rows.map((_,i)=>i).filter(i=>match[i]&&rows[i][15]===n).join(', '));
          if(JSON.stringify([...input('counts').children].map(el=>el.textContent))!==JSON.stringify(expect)) throw Error('list');
          cases++;
        }
      }
      return cases;
    });
    assert.equal(controls,20);
    await page.selectOption('#wf-target','8,40');
    await page.selectOption('#wf-depth','2');
    assert.match(await page.locator('#wf-finding').textContent(),/8, 23, 146, 161, 188, 191/);
    await page.locator('#wf-lab summary').click();
    await page.setViewportSize({width:320,height:1540});
    const panel=page.locator('#wf-lab');
    await panel.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    const box=await panel.boundingBox();
    assert.ok(box && box.y>0 && box.y+box.height<1540);
    await page.screenshot({path:path.join(out,'matching-forty.png'),clip:box});
    await page.setViewportSize({width:320,height:925});
    await page.locator('#finoga a[href="#chart-finoga-forty"]').first().click();
    await page.waitForURL(/#chart-finoga-forty$/);
    await page.locator('#chart-finoga-forty a[href="#FINOGA.EX002"]').click();
    await page.waitForURL(/#FINOGA\.EX002$/);
    await page.locator('#finoga a[href="#chart-finoga-two"]').first().click();
    await page.waitForURL(/#chart-finoga-two$/);
    await page.locator('#chart-finoga-two a[href="#FINOGA.THM001"]').click();
    await page.waitForURL(/#FINOGA.THM001$/);
    await page.locator('#ax-key').fill('mirror');
    assert.ok(await page.locator('#atlas tbody:visible').count()>0);
   } else {
    assert.equal(await page.locator('#finoga-lab').isVisible(),false);
   }
   if(!javaScriptEnabled)assert.equal(await page.locator('#wf-lab').isVisible(),false);
   await page.emulateMedia({media:'print'});
   assert.equal(await page.locator('#wf-lab').isVisible(),false);
   assert.ok(await page.locator('#finoga img[alt^="Two lists pass"]').isVisible());
   assert.ok(await page.locator('#finoga figure').first().isVisible());
   assert.equal(await page.locator('#finoga-lab').isVisible(),false);
   await page.close();
  }
  if(process.argv.includes('--ranking')){
   const page=await browser.newPage({offline:true,viewport:{width:1290,height:900}});
   page.on('pageerror',e=>issues.push(e.message));
   page.on('request',r=>{if(/^https?:/.test(r.url()))issues.push(r.url())});
   await page.goto(pathToFileURL(path.join(readers,'Ranking.html')).href);
   const count=async()=>Number((await page.locator('#results').textContent()).match(/of (\d+)/)[1]);
   const all=await count();
   await page.selectOption('#kind','lemma');
   const lemmas=await count();
   await page.selectOption('#kind','theorem');
   const theorems=await count();
   assert.equal(all,lemmas+theorems);
   await page.selectOption('#sort','p');
   await page.locator('#next').click();
   await page.locator('#clear').click();
   await page.locator('#plane button').first().click();
   assert.ok(await count()<all);
   await page.locator('#query').fill('PREC.THM001');
   const target=page.locator('a[href$="#PREC.THM001"]:visible').first();
   assert.ok(await target.isVisible());
   await page.locator('#clear').click();
   for(const width of [1290,375,320]){
     await page.setViewportSize({width,height:900});
     assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
     if(width===1290)await page.screenshot({path:path.join(out,'finoga-ranking.png')});
   }
   await page.close();
   console.log('PASS | proof ranking,',lemmas,'lemmas,',theorems,'theorems, search, filters, scores, paging, 3 widths');
  }
  assert.deepEqual(issues,[]);
  console.log('PASS | FINOGA, 7 chapters, 36 entries, 20 window records, 210 starts, both orders, 4 widths, chart, static and print');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1;});
