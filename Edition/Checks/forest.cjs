/* Offline integration test. Set NODE_PATH for Playwright and optionally CHROMIUM. */
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const root = path.resolve(__dirname, '../../../Build');
const out = path.resolve(process.env.PRIMORIAL_SCREENSHOTS || root);
const reader = path.resolve(process.env.PRIMORIAL_READERS || root);
const file = pathToFileURL(path.join(reader, 'Primorial_Theory.html')).href;
(async () => {
  const b = await chromium.launch({headless:true, executablePath:process.env.CHROMIUM});
  try {
    const page = await b.newPage({offline:true,viewport:{width:1280,height:940}});
    const problems = [];
    page.on('pageerror', e => problems.push(e.message));
    page.on('request', r => {if (/^https?:/.test(r.url())) problems.push(r.url())});
    await page.goto(file+'#toc-IX', {timeout:120000});
    const toc=page.locator('#toc-IX .ax-forest-toc');
    assert.match(await toc.textContent(), /Primorial adapter.*k-multiperfect numbers/i);
    assert.deepEqual(await toc.evaluate(row=>[row.previousElementSibling,row.nextElementSibling]
      .map(li=>li.querySelector('a').hash)),['#CH25','#CH26']);
    await toc.locator('a[href="#forest-adapter"]').click();
    await page.waitForURL(/#forest-adapter$/);
    assert.match(await page.locator('#forest-adapter').textContent(),/primorial adapter/i);
    await toc.locator('a[href="#forest"]').click();
    await page.waitForURL(/#forest$/);
    const section = page.locator('#forest');
    assert.equal(await section.locator('img').count(),8);
    assert.equal(await section.locator('[id^="MF."]').count(),58);
    assert.equal(await section.locator('#forest-charts ~ .ax-tbl tbody tr').count(),68);
    assert.equal(await page.locator('[id^="chart-forest-"]').count(),68);
    assert.equal(await page.locator('#mf-tests').innerText(),'60');
    assert.equal(await page.locator('#mf-power').innerText(),'−60');
    await page.locator('#forest-lab').screenshot({path:path.join(out,'forest-interactive.png')});
    const settings = await page.evaluate(() => {
      const byId = id => document.getElementById('mf-'+id);
      let checks = 0;
      for(let t=1;t<=3;t++) for(let w=2;w<=3;w++) for(let d=1;d<=4;d++){
        byId('roots').value=t;
        byId('width').value=w;
        byId('depth').value=d;
        byId('depth').dispatchEvent(new Event('input'));
        const edges=t*w*(w**d-1)/(w-1);
        if (+byId('tests').textContent!==edges || +byId('mean').textContent!==edges/2 ||
          +byId('excess').textContent!==edges/2 || byId('power').textContent!=='−'+edges ||
          byId('trees').querySelectorAll('line').length!==edges ||
          byId('trees').querySelectorAll('circle').length!==edges+t) throw new Error([t,w,d].join('/'));
        checks++;
      }
      return checks;
    });
    assert.equal(settings,24);
    const spectrumChecks=await page.evaluate(()=>{
      const el=name=>document.getElementById('ms-'+name);
      const primes=[7,31,127], cores=[1,3,5,9,15,45];
      const masks=Array.from({length:8},(_,h)=>h.toString(2).padStart(3,'0'));
      const value=(d,w)=>primes.reduce((x,r,i)=>x*(w[i]==='1'?r:1),d);
      let checks=0;
      for(const A of [8,16,27559]) for(const d of cores) for(const w of masks){
        el('core').value=String(d);el('mod').value=String(A);
        el('grid').querySelector('[data-mask="'+w+'"]').click();
        const n=value(d,w), residue=n%A;
        const matches=cores.flatMap(k=>masks.map(b=>value(k,b)%A)).filter(x=>x===residue).length;
        const orbit=new Set([[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]]
          .filter(p=>p.every((j,i)=>primes[j]%A===primes[i]%A)).map(p=>p.map(i=>w[i]).join('')));
        const expected={mask:w,value:n,residue,matches,size:orbit.size,bin:w==='000'?'Divides 45':'Outside 45'};
        for(const [id,x] of Object.entries(expected)) if(el(id).textContent!==String(x))throw new Error([id,d,w,A,x].join('/'));
        for(const tile of el('grid').children){
          const b=tile.dataset.mask;
          if(tile.dataset.orbit!==String(orbit.has(b))||tile.dataset.same!==String(value(d,b)%A===residue))throw new Error('mask '+b);
        }
        checks++;
      }
      el('orbits').click();if(el('grid').dataset.show!=='false')throw new Error('orbit toggle');
      el('orbits').click();
      return checks;
    });
    assert.equal(spectrumChecks,144);
    const reportCount=await page.evaluate(()=>{
      const elt=key=>document.getElementById('ma-'+key);
      let count=0;
      // Independent word count. The number of replies of each kind
      // determines the probability of one word, then count its orders.
      function compare(N,report,w,h){
        const p=[16,1,1],q=N===117?[132,22,2]:[20,0,0];
        const total=p.reduce((x,y)=>x+y)*q.reduce((x,y)=>x+y);
        const symbol=i=>report==='both'?i:Number(i>=(report==='val'?1:2));
        let ways=1;
        const words=new Map(), joint=new Map();
        const add=(m,key,n)=>m.set(key,(m.get(key)||0)+n);
        for(let i=0;i<3;i++)for(let j=0;j<3;j++){
          const diff=p[i]*q[j]-q[i]*p[j],u=symbol(i),v=symbol(j);
          add(joint,u+' '+v,diff);
          ways=1;
          for(let t=0;t<=h;t++){
            let hist=[0,0,0];hist[u]+=t;hist[v]+=h-t;
            add(words,hist.join(','),diff*ways*w**t*(4-w)**(h-t));
            ways=ways*(h-t)/(t+1);
          }
        }
        const norm=table=>[...table.values()].reduce((acc,v)=>acc+Math.abs(v),0)/2;
        const ref=(n,d)=>{
          if(n===0)return '0';
          let a=n,b=d;
          while(b)[a,b]=[b,a%b];
          return (n/a)+'/'+(d/a);
        };
        return [ref(norm(joint),total),ref(norm(words),total*4**h)];
      }
      for(const N of [45,117])for(const rule of ['both','val','unit'])for(let w=0;w<=4;w++)for(let h=1;h<=12;h++){
        elt('number').value=String(N);elt('rule').value=rule;
        elt('weight').value=String(w);elt('count').value=String(h);
        elt('count').dispatchEvent(new Event('change'));
        const [full,obs]=compare(N,rule,w,h);
        if(elt('total').textContent!==full||elt('word').textContent!==obs)throw Error([N,rule,w,h,full,obs].join('/'));
        const t=parseFloat(elt('fullbar').style.width), v=parseFloat(elt('wordbar').style.width);
        if(!(v>=0&&v<=t+1e-5&&t<=100))throw Error('bars');
        count++;
      }
      for(const [key,value] of [['number','117'],['rule','both'],['weight','3'],['count','3']]){
        elt(key).value=value; elt(key).dispatchEvent(new Event('change'));
      }
      return count;
    });
    assert.equal(reportCount,360);
    await page.locator('[id="MF.EX004"] ~ img, [id="MF.EX004"] ~ p img, [id="MF.EX004"] ~ figure img').first().screenshot({path:path.join(out,'forest-swap.png')});
    await page.locator('#forest-answers').screenshot({path:path.join(out,'forest-answers.png')});
    const routed=await page.evaluate(()=>{
      for(let i=1;i<=68;i++){
        const key='chart-forest-'+i;
        const forward=document.querySelector('#'+key+' a[href^="#MF."]');
        if(!forward)throw Error('missing chart input '+key);
        const id=forward.getAttribute('href').slice(1);
        const target=document.getElementById(id);
        if(!target||!target.nextElementSibling.querySelector('a[href="#'+key+'"]'))throw Error('missing return '+key);
      }
      return 68;
    });
    assert.equal(routed,68);
    if(!process.argv.includes('--static-links')){
      await page.locator('#ax-key').fill('Odd k-multiperfect witness');
      // Word search finds both the odd-witness price and the bounded decision rule.
      assert.deepEqual(await page.locator('.ax-set tbody:visible').evaluateAll(ns=>ns.map(n=>n.id)),
        ['chart-forest-5','chart-forest-68']);
      await page.locator('#chart-forest-5 a[href="#MF.THM004"]').click();
      await page.waitForURL(/#MF\.THM004$/);
      await page.locator('[id="MF.THM004"] + nav a[href="#chart-forest-5"]').click();
      await page.waitForURL(/#chart-forest-5$/);
      await page.locator('#ax-key').fill('Unit after cancellation');
      await page.locator('#chart-forest-12 a[href="#MF.THM006"]').click();
      await page.waitForURL(/#MF\.THM006$/);
      await page.locator('[id="MF.THM006"] + nav a[href="#chart-forest-12"]').click();
      await page.waitForURL(/#chart-forest-12$/);
      await page.locator('#ax-key').fill('Sharpness without 3');
      await page.locator('#chart-forest-16 a[href="#MF.THM008"]').click();
      await page.waitForURL(/#MF\.THM008$/);
      await page.locator('[id="MF.THM008"] + nav a[href="#chart-forest-16"]').click();
      await page.waitForURL(/#chart-forest-16$/);
      for(const [row,id,term] of [[21,'MF.THM009','A repeated length'],[22,'MF.THM010','Actual orders in mixed lengths'],[25,'MF.THM011','Unbounded donor lengths'],[28,'MF.LEM006','Donor colours at one receiver'],[31,'MF.THM014','Frozen CRT readings'],[34,'MF.COR006','Finite additive criterion'],[35,'MF.THM016','Infinite anonymous price'],[41,'MF.LEM007','Next factor of a product'],[42,'MF.THM017','Arbitrary lengths on a small exceptional set'],[44,'MF.COR007','A relative length cutoff'],
        [45,'MF.THM018','Optimal anonymous questions'],[46,'MF.LEM008','Missing prime and receiver capacity'],
        [47,'MF.THM019','Several frequent lengths'],[48,'MF.COR008','Shorter anonymous horizon'],
        [49,'MF.COR008','Horizon at the log size'],[50,'MF.COR008','Critical shortening on abstract bits'],
        [51,'MF.EX004','Two tests on one tuple'],[52,'MF.EX004','Two reports under exchange'],
        [53,'MF.LEM009','Largest loss for nested tests'],[54,'MF.PROP006','Sharp arithmetic ratio'],
        [55,'MF.THM020','Repeated reports without names'],[56,'MF.THM021','Exchange seen through a divisor'],
        [57,'MF.THM021','A third prime hides an exchange'],[58,'MF.COR009','Limiting counts by colour'],
        [59,'MF.COR009','Repeated divisor success'],[60,'MF.LEM010','Complementary divisors per exception'],
        [61,'MF.THM022','Explicit count with no length limit'],[62,'MF.THM022','Larger exceptional set'],
        [63,'MF.LEM011','Two counts of one receiver'],[64,'MF.THM023','Cost of distinct lengths'],
        [65,'MF.THM024','Entropy of the length bound'],[66,'MF.THM024','Many lengths at small maximum'],
        [67,'MF.COR010','Anonymous questions after the new bounds'],
        [68,'MF.COR001','Bounded existence of k-multiperfect numbers']]){
        await page.locator('#ax-key').fill(term);
        await page.locator('#chart-forest-'+row+' a[href="#'+id+'"]').click();
        await page.waitForURL(u=>u.hash==='#'+id);
        await page.locator('[id="'+id+'"] + nav a[href="#chart-forest-'+row+'"]').click();
        await page.waitForURL(u=>u.hash==='#chart-forest-'+row);
      }
    }
    for(const width of [1280,768,375,320]){
      await page.setViewportSize({width,height:820});
      const report = await page.evaluate(() => {
        const node=document.getElementById('forest');
        return [document.documentElement.scrollWidth,node.scrollWidth-node.clientWidth,
          document.getElementById('forest-lab').scrollWidth-document.getElementById('forest-lab').clientWidth,
          document.getElementById('forest-spectrum').scrollWidth-document.getElementById('forest-spectrum').clientWidth,
          document.getElementById('forest-answers').scrollWidth-document.getElementById('forest-answers').clientWidth];
      });
      console.log(width,report);
      assert.ok(report[0]<=width+2 && report[1]<=2 && report[2]<=2 && report[3]<=2 && report[4]<=2);
      if(width===320){
        await page.setViewportSize({width,height:1180});
        const card=page.locator('#forest-answers');
        await card.evaluate(async el=>{
          for(let n=0;n<3;n++){
            el.scrollIntoView({block:'center',behavior:'instant'});
            await new Promise(resolve=>requestAnimationFrame(resolve));
          }
        });
        const box=await card.boundingBox();
        assert.ok(box && box.x>=0 && box.x+box.width<=width+1 && box.y>=0 && box.y+box.height<=1180);
        await page.screenshot({path:path.join(out,'forest-answers-phone.png'),clip:box,timeout:90000});
      }
    }
    await page.emulateMedia({media:'print'});
    assert.equal(await page.locator('#forest-answers').isVisible(),false);
    assert.deepEqual(problems,[]);
    await page.close();
    const passive=await b.newPage({offline:true,javaScriptEnabled:false});
    await passive.goto(file+'#forest-charts',{timeout:120000});
    assert.equal(await passive.locator('#forest-lab').isVisible(),false);
    assert.equal(await passive.locator('#forest-charts ~ .ax-tbl tbody tr').count(),68);
    assert.equal(await passive.locator('#forest-spectrum').isVisible(),false);
    assert.equal(await passive.locator('#forest-answers').isVisible(),false);
    console.log('PASS 360 anonymous report settings, 24 forests, 144 divisor settings, 68 chart rows, links in both directions, responsive layout, print and script-free chapter.');
  }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
