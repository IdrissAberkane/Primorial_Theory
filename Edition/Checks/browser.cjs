/* Run against a local build with the Playwright package on NODE_PATH. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const readers=path.resolve(process.env.PRIMORIAL_READERS || path.join(__dirname,'../../../Build'));
const out=process.env.PRIMORIAL_SCREENSHOTS || readers;
const file=pathToFileURL(path.join(readers,'Primorial_Theory.html')).href;
(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM});
  try {
    const errors=[];
    // Use fresh rendering processes for the long interaction sequences.
    // Every pass loads the complete standalone reader with networking disabled.
    async function openReader(hash=''){
      const tab=await browser.newPage({viewport:{width:1366,height:920},offline:true});
      tab.on('pageerror',e=>errors.push(e.message));
      tab.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
      await tab.goto(file+hash,{timeout:140000});
      return tab;
    }
    const value=k=>page.locator('#'+k).textContent();
    // Release the previous renderer before loading each large section.
    // Individual groups can also run in separate processes on a small machine.
    let page;
    const groups=['opening','prices','proofs','layout','static','digits','rates','records','profiles','scans','signs','labels','choices','widths','factors','partners','indices'];
    const selected=process.argv.slice(2);
    assert.ok(selected.every(g=>groups.includes(g)), 'Unknown browser check group');
    const run=g=>!selected.length||selected.includes(g);
    if(run('opening')){
      page=await openReader();
      await page.screenshot({path:path.join(out,'title.png')});
      assert.equal(await page.locator('.ed-chapter > .ax-route').count(),
                   await page.locator('.ed-chapter').count());
      await page.locator('.ed-title a[href="#census"]').click();
      await page.waitForURL(/#census$/);
      assert.equal(await value('lab-void'),'24 / 210');
      assert.equal(await value('lab-count'),'0');
      assert.match(await value('lab-max'),/8\/7  on  2 · 3 · 7/);
      assert.match(await value('lab-overlap'),/77, 89.*83.*0 starts/);
      assert.match(await value('lab-trace'),/24 give.*2 minimize.*minimum is 8\/7.*window gives 8\/7/);
      await page.locator('button[data-start="73"]').click();
      assert.match(await value('lab-trace'),/24 give.*2 minimize.*minimum is 8\/7.*window gives 12\/7/);
      await page.locator('button[data-start="72"]').click();
      await page.locator('#lab a[href="#shuttles"]').click();
      await page.locator('#census a[href="#chart-quiet-void"]').click();
      await page.locator('#chart-quiet-void a[href="#shuttles"]').click();
      await page.waitForURL(/#shuttles$/);
      await page.locator('#lab-faces summary').click();
      assert.equal(await page.locator('#lab-projections meter:visible').count(),14);
      await page.locator('#lab-faces').screenshot({path:path.join(out,'faces.png')});
      await page.locator('#lab-faces summary').click();
      await page.locator('#lab').evaluate(el=>el.scrollIntoView({block:'start',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'wheel.png')});
      await page.locator('button[data-start="8"]').click();
      assert.equal(await value('lab-count'),'4');
      assert.match(await value('lab-overlap'),/4 starts/);
      assert.equal(await value('lab-void'),'0 / 210');
      assert.equal(await value('lab-def'),'8/7');
      await page.locator('#ax-key').fill('Goldbach');
      const gold=await page.locator('.ax-set tbody:visible').evaluateAll(nodes=>nodes.map(el=>el.id));
      assert.ok(gold.includes('chart-goldbach') && gold.some(k=>k.startsWith('chart-ch25-')));
      assert.ok(!gold.includes('chart-twins'));
      await page.locator('#ax-key').fill('FACE.THM002');
      const faces=await page.locator('.ax-set tbody:visible').evaluateAll(nodes=>nodes.map(el=>el.id).sort());
      assert.deepEqual(faces,['chart-pivot-joint','chart-three-faces']);
      await page.locator('#chart-three-faces a[href="#FACE.THM002"]').click();
      await page.waitForURL(/#FACE\.THM002$/);
      await page.locator('[id="FACE.THM002"] + nav a[href="#chart-three-faces"]').click();
      await page.waitForURL(/#chart-three-faces$/);
      await page.locator('#ax-key').fill('semicircle bounded');
      assert.equal(await page.locator('.ax-set tbody:visible').count(),1);
      await page.locator('#ax-key').fill('FLOW.COR001');
      await page.locator('#chart-ch14-62 a[href="#FLOW.COR001"]').click();
      await page.waitForURL(/#FLOW\.COR001$/);
      const flow=page.locator('.ax-supp img[alt^="The eighteen missing"]');
      await flow.scrollIntoViewIfNeeded();
      assert.ok(await flow.evaluate(img=>img.complete && img.naturalWidth>0 && img.src.startsWith('data:image/svg+xml')));
      await flow.screenshot({path:path.join(out,'current.png')});
      await page.locator('[id="FLOW.COR001"] + div + nav a[href="#chart-ch14-62"]').click();
      await page.waitForURL(/#chart-ch14-62$/);
      await page.locator('#ax-key').fill('TILT.COR001');
      await page.locator('#chart-ch15-83 a[href="#TILT.COR001"]').click();
      await page.waitForURL(/#TILT\.COR001$/);
      await page.locator('#ax-reset').click();
      await page.locator('#chart-visible-cost a[href="#GAP.THM002"]').first().click();
      await page.waitForURL(/#GAP\.THM002$/);
      assert.equal(await value('gap-cost'),'1 / 18269');
      await page.locator('[data-gap="42"]').click();
      assert.equal(await value('gap-cost'),'0');
      assert.deepEqual(await page.locator('#gap-faces b').allTextContents(),['0','0','0','0']);
      await page.locator('[data-gap="105"]').click();
      assert.equal(await value('gap-cost'),'201 / 2249');
      await page.locator('[data-gap="209"]').click();
      assert.equal(await value('gap-cost'),'161');
      const gapPrices=await page.evaluate(()=>{
        const input=document.getElementById('gap-size');
        return Array.from({length:210},(_,i)=>{
          input.value=String(i);
          input.dispatchEvent(new Event('input'));
          return document.getElementById('gap-cost').textContent.replaceAll(' ','');
        });
      });
      assert.ok(gapPrices.slice(0,43).every(x=>x==='0'));
      assert.ok(gapPrices.slice(43).every(x=>x!=='0'));
      await page.locator('[data-gap="43"]').click();
      await page.locator('#gap-lab').screenshot({path:path.join(out,'gap.png')});
      await page.locator('#gap-lab summary').click();
      assert.match(await value('gap-verify'),/36538.*36540/);
      assert.equal((await value('gap-weights')).split(', ').length,167);
      await page.locator('#gap-lab summary').click();
      await page.locator('[id="GAP.THM002"] + div + nav a[href="#chart-visible-cost"]').click();
      await page.waitForURL(/#chart-visible-cost$/);
      console.log('PASS wheel, faces, flow and gap.');
      await page.close();
      page=await openReader('#fig-F.2');
      assert.equal(await page.locator('.fw-band .fw-kicker').textContent(),'The primorial matrix');
      await page.locator('#fw-11').click();
      assert.equal(await value('fw-total'),'6,240 coprime to 2,310');
      await page.locator('#fw-13').click();
      assert.equal(await value('fw-total'),'5,760 coprime to 30,030');
      await page.locator('#fw-value').fill('17');
      await page.locator('#fw-value').press('Enter');
      assert.equal(await page.locator('#fw-row-3 code').textContent(),'122');
      assert.equal(await page.locator('#fw-band-3 td').nth(5).textContent(),'2');
      await page.locator('#fw-next').click();
      assert.equal(await page.locator('#fw-row-3 code').textContent(),'200');
      assert.equal(await page.locator('#fw-band-3 td').nth(5).textContent(),'0');
      await page.locator('.fw-band').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'matrix.png'),timeout:90000});
      await page.locator('#fw-middle').click();
      console.log('PASS primorial tensor, matrix and carry at 18.');
      await page.evaluate(()=>location.hash='SEAT.THM001');
      const settings=page.locator('#seat-board input');
      const values=()=>settings.evaluateAll(sliders=>sliders.map(sl=>sl.valueAsNumber));
      assert.equal(await value('seat-phase'),'37,538,946');
      await settings.nth(2).press('ArrowRight');
      assert.equal(await value('seat-phase'),'22,100,913');
      assert.match(await value('seat-note'),/place 8/);
      await page.locator('#seat-lab').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'seats.png'),timeout:90000});
      await page.locator('#seat-goal button').click();
      assert.equal(await value('seat-phase'),'0');
      assert.deepEqual(await values(),[63,14,34,13]);
      await page.locator('#seat-letter').selectOption('C');
      await page.locator('#seat-goal button').click();
      assert.deepEqual(await values(),[34,21,36,35]);
      await page.locator('#seat-target').fill('43046720');
      await page.locator('#seat-target').press('Enter');
      assert.deepEqual(await values(),[30,73,4,65]);
      assert.equal(await value('seat-phase'),'43,046,720');
      await page.setViewportSize({width:320,height:820});
      await page.locator('#seat-reset').click();
      assert.equal(await value('seat-phase'),'3,201,638');
      assert.ok(await page.locator('#seat-lab').evaluate(el=>el.scrollWidth<=el.clientWidth+1));
      await page.locator('#seat-lab').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'seats-small.png'),timeout:90000});
      console.log('PASS exact schedule replay, digit inversion and compact controls.');
      await page.close();
      page=await openReader('#HORIZON.THM001');
      await page.waitForURL(/#HORIZON\.THM001$/);
      await page.locator('#hz-lab').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      assert.equal(await value('hz-d'),'0');
      assert.equal(await value('hz-fixed'),'33');
      assert.equal(await value('hz-moving'),'33');
      for(const [phase,delta] of [[6928,1],[101,11],[61,7]]){
        await page.locator('[data-hz="'+phase+'"]').click();
        assert.equal(await value('hz-d'),String(delta));
      }
      await page.locator('#hz-lab').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'horizon.png')});
      for(let d=0;d<12;d++){
        await page.locator('#hz-bars button').nth(d).click();
        assert.equal(await value('hz-d'),String(d));
      }
      await page.locator('[data-hz="0"]').click();
      assert.equal(await value('hz-shift'),'0');
      console.log('PASS horizon.');
      // A fresh renderer keeps the 30,030-phase census separate from the
      // interactive two-menu experiment above at full book resolution.
      await page.close();
      page=await openReader('#SIEVE.EX001');
      await page.waitForURL(/#SIEVE\.EX001$/);
      const laws=await page.evaluate(()=>{
        const sample=()=>{
          const rows=[...document.querySelectorAll('#sv-rows button')];
          return rows.map((button,i)=>{
            const n=Number(button.lastChild.textContent.replaceAll(',',''));
            if(button.disabled!==(n===0))throw Error('wrong state for count '+i);
            if(n){
              button.click();
              if(document.getElementById('sv-grid').querySelectorAll('.sv-first').length!==10-i ||
                 document.getElementById('sv-grid').querySelectorAll('.sv-pass').length!==i ||
                 document.getElementById('sv-count').textContent!==i+' / 10')throw Error('sieve census '+i);
            }
            return n;
          });
        };
        const lock=document.getElementById('sv-lock');
        return [...document.querySelectorAll('[data-sv]')].map(b=>{
          b.click();
          const all=sample();
          lock.click();
          const restricted=sample();
          lock.click();
          return [all,restricted];
        });
      });
      assert.deepEqual(laws,[
        [[768,7848,14868,6168,378],[112,924,1254,524,189]],
        [[754,8807,14283,5558,628],[256,1278,945,484,40]],
        [[4,246,1176,784,0],[0,24,120,77,0]]
      ]);
      await page.locator('#sv-rows button').first().click();
      assert.equal(await value('sv-shift'),'835');
      await page.locator('#sv-lab').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'sieve.png')});
      await page.locator('#sv-phase').press('ArrowRight');
      assert.equal(await value('sv-shift'),'836');
      await page.locator('#sv-lock').check();
      assert.equal(await value('sv-cost'),'∞');
      await page.locator('#sv-lock').uncheck();
      console.log('PASS three sieve laws and the conditioned votes.');
      await page.close();
    }
    if(run('prices')){
      page=await openReader('#PRICE.EX001');
      await page.waitForURL(/#PRICE\.EX001$/);
      assert.equal(await value('pr-void'),'12 / 30,030');
      assert.equal(await value('pr-mean'),'3.214');
      const lateRows=()=>page.locator('#pr-late b').allTextContents();
      assert.deepEqual(await lateRows(),['12','1,322','7,257','9,976','7,246','3,545','652','20']);
      await page.locator('#pr-early button[value="2"]').click();
      assert.deepEqual(await lateRows(),['8','72','63']);
      assert.match(await value('pr-example'),/3,852/);
      assert.equal(await value('pr-sites'),'3,881 → 113,887 → 13');
      await page.locator('#pr-lab').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'prices.png')});
      await page.locator('#pr-early button[value="3"]').click();
      assert.equal((await lateRows())[0],'4');
      await page.locator('#pr-length').press('ArrowRight');
      assert.equal(await value('pr-h'),'66');
      assert.equal(await value('pr-cost'),'∞');
      for(const [h,empty] of [[18,'8,592'],[40,'880'],[65,'12'],[66,'0']]){
        await page.locator('[data-pr="'+h+'"]').click();
        assert.equal(await value('pr-void'),empty+' / 30,030');
      }
      console.log('PASS twin windows by prefix and final count.');
      await page.close();
      page=await openReader('#PLANE.EX001');
      assert.equal(await value('fp-chosen'),'7, 11, 13, 17');
      assert.equal(await value('fp-peak'),'1/8');
      assert.equal(await value('fp-total'),'5/8');
      await page.locator('#fp-lab').evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
      await page.screenshot({path:path.join(out,'plane.png')});
      await page.locator('[data-fp="7"]').click();
      assert.equal(await value('fp-peak'),'0');
      assert.equal(await value('fp-total'),'0');
      await page.locator('[data-fp="11"]').click();
      assert.equal(await value('fp-peak'),'1/15');
      assert.equal(await value('fp-total'),'4/15');
      await page.locator('[data-fp="127"]').click();
      assert.equal(await value('fp-total'),'1');
      await page.locator('#fp-law').selectOption('2');
      await page.locator('#fp-points button').last().press('Space');
      assert.equal(await value('fp-peak'),'3/17');
      assert.equal(await value('fp-total'),'15/17');
      await page.locator('[data-fp="127"]').click();
      await page.locator('#fp-law').selectOption('3');
      assert.equal(await value('fp-peak'),'2/9');
      assert.equal(await value('fp-total'),'1');
      await page.locator('[data-fp="120"]').click();
      console.log('PASS Fano cells, distinction of prices and residue selections.');
      await page.close();
      page=await openReader('#tariffs');
      await page.locator('#tariffs td a[href="#chart-mask-eds"]').click();
      await page.waitForURL(/#chart-mask-eds$/);
      await page.locator('#chart-mask-eds a[href="#TARIFF.COR002"]').click();
      await page.waitForURL(/#TARIFF\.COR002$/);

      assert.equal(await value('bg-paid'),'17');
      assert.equal(await value('bg-share'),'8 / 385');
      assert.equal(await value('bg-limit'),'217 sites');
      assert.deepEqual(await page.locator('#bg-strips span').allTextContents(),['217 empty','98 empty']);
      await page.locator('#bg-lab').screenshot({path:path.join(out,'budget.png')});
      const profiles=await page.evaluate(()=>{
        const keys=[5,7,11], get=k=>document.getElementById('bg-'+k);
        let count=0;
        for(let a=1;a<=5;a++)for(let b=1;b<=7;b++)for(let c=1;c<=11;c++){
          const u=[a,b,c];
          keys.forEach((q,i)=>get(q).value=u[i]);
          get(11).dispatchEvent(new Event('change'));
          const gaps=[true,false].map(scaled=>{
            const sums=[];
            for(let i=0;i<a;i++)for(let j=0;j<b;j++)for(let k=0;k<c;k++)
              sums.push((scaled?77*i+55*j+35*k:231*i+330*j+210*k)%385);
            sums.sort((x,y)=>x-y);
            return Math.max(...sums.map((n,i)=>(sums[i+1]??385)-n-1));
          });
          // The inverse of 35 on clock 11 is 6. The physical CRT weights
          // above are 1 on their own clock and 0 on both others.
          const actual=[...get('strips').querySelectorAll('span')].map(e=>Number.parseInt(e.textContent));
          if(actual.some((n,i)=>n!==gaps[i])||+get('paid').textContent!==23-a-b-c)
            throw new Error([a,b,c,gaps,actual].join('/'));
          count++;
        }
        return count;
      });
      assert.equal(profiles,385);
      await page.locator('#bg-reset').click();
      assert.equal(await value('bg-limit'),'217 sites');
      await page.locator('#budget td a[href="#chart-budget-dense"]').click();
      await page.waitForURL(/#chart-budget-dense$/);
      await page.locator('#chart-budget-dense a[href="#BUDGET.THM004"]').click();
      await page.waitForURL(/#BUDGET\.THM004$/);
      await page.close();
    }
    if(run('proofs')){
      page=await openReader('#wf-lab');
      assert.equal(await value('wf-size'),'4');
      await page.selectOption('#wf-target','8,40');
      assert.equal(await value('wf-size'),'6');
      assert.equal(await value('wf-min'),'3');
      await page.selectOption('#wf-depth','3');
      assert.equal(await value('wf-size'),'2');
      assert.equal(await value('wf-min'),'4');
      assert.equal(await value('wf-max'),'4');
      assert.equal(await page.locator('#wf-grid .wf-hit').count(),1);
      await page.locator('#wf-lab').screenshot({path:path.join(out,'two-windows.png')});
      const visit=async (from,to)=>{
        await page.locator(from+' a[href="#'+to+'"]').first().click({timeout:60000});
        await page.waitForURL(u=>u.hash==='#'+to);
      };
      await visit('[data-proof="FINOGA.EX003"]','FINOGA.THM004');
      await visit('[id="FINOGA.THM004"] + nav','chart-finoga-near');
      await visit('#chart-finoga-near','FINOGA.THM004');
      await visit('#census','LAUNCH.THM001');
      await visit('[id="LAUNCH.THM001"] + div + nav','chart-launch-limit');
      await visit('#chart-launch-limit','LAUNCH.THM001');
      await visit('[data-proof="LAUNCH.THM001"]','CH08.THM011');
      console.log('PASS matching windows, two proof inputs, two chart round trips and the height route.');
      await page.close();
      page=await openReader('#FOLD.THM001');
      const pathImage=page.locator('img[alt^="On the seven-clock the path"]');
      const spinImage=page.locator('img[alt^="The entrance tent exceeds"]');
      for(const [graphic,name] of [[pathImage,'mirrors'],[spinImage,'old-clocks']]){
        assert.equal(await graphic.count(),1);
        assert.ok(await graphic.evaluate(el=>el.complete && el.naturalWidth===828));
        await graphic.screenshot({path:path.join(out,name+'.png'),timeout:60000});
      }
      await visit('[data-proof="VOTE.COR001"]','VOTE.EX002');
      await visit('[id="VOTE.EX002"] + div + nav','chart-spin-name');
      await visit('#chart-spin-name','VOTE.EX002');
      await visit('#census','FOLD.EX001');
      const table23=page.locator('[id="FOLD.EX001"] ~ div > table').nth(1);
      const costs=await table23.locator('tbody tr').evaluateAll(rows=>
        rows.map(row=>Array.from(row.cells,cell=>Number(cell.textContent))));
      assert.deepEqual(costs,[[23,84,120,154,72],[17,77,72,64,60],[13,69,64,66,46],
          [11,60,50,25,36],[19,49,184,126,26],[5,46,4,2,16],[7,28,28,21,9]]);
      let guaranteed=84;
      for(const [q,n,a,b,g] of costs){
        assert.ok(guaranteed<=n);
        guaranteed=Math.ceil(((q-2)*guaranteed-Math.min(a,b))/q);
        assert.equal(guaranteed,g);
      }
      await table23.screenshot({path:path.join(out,'order-23.png'),timeout:60000});
      await visit('[data-proof="FOLD.EX001"]','FOLD.THM001');
      await visit('[id="FOLD.THM001"] + div + nav','chart-fold-bound');
      await visit('#chart-fold-bound','FOLD.THM001');
      for (const [k,d] of [['GAIN.THM001','CH10.THM002'],['MASS.PROP001','MASS.COR001'],
           ['VOTE.PROP001','CH12.PROP008'],['VOTE.EX001','FLOW.THM001']]){
        assert.equal(await page.locator('[data-proof="'+k+'"] a[href="#'+d+'"]').count(),1);
      }
      await page.setViewportSize({width:320,height:900});
      for (const [graphic,name] of [[pathImage,'mirrors'],[spinImage,'old-clocks']]){
        const bounds=await graphic.boundingBox();
        assert.ok(bounds && bounds.x>=0 && bounds.width>200 && bounds.x+bounds.width<=321);
        await graphic.screenshot({path:path.join(out,name+'-small.png'),timeout:60000});
      }
      console.log('PASS odd-clock path, spin triangle, four other exchanges and two chart returns.');
      await page.close();
      page=await openReader('#terminal');
      assert.equal(await value('term-loss'),'424');
      await page.locator('#term-all').uncheck();
      assert.equal(await value('term-loss'),'0');
      await page.locator('#term-z').selectOption('5000');
      assert.equal(await value('term-loss'),'1');
      await page.locator('#term-all').check();
      assert.equal(await value('term-loss'),'21');
      await page.locator('#term-k').selectOption('2');
      assert.equal(await value('term-loss'),'0');
      await page.locator('#term-k').selectOption('1');
      await page.locator('#term-all').uncheck();
      await page.locator('#term-lab').screenshot({path:path.join(out,'terminal.png')});
      for (const [z,q,alternative] of [['1000','983','452'],['8192','8161','4742']]){
        await page.locator('#term-z').selectOption(z);
        assert.equal(await value('term-loss'),'1');
        await page.locator('#term-'+q).selectOption(alternative);
        assert.equal(await value('term-loss'),'0');
      }
      await page.locator('#terminal td a[href="#chart-term-grid-131040"]').click();
      await page.waitForURL(/#chart-term-grid-131040$/);
      await page.locator('#chart-term-grid-131040 a[href="#TERM.EX001"]').click();
      await page.waitForURL(/#TERM\.EX001$/);
      await page.close();
      page=await openReader('#moments');
      assert.equal(await value('mom-safe'),'17,878');
      await page.locator('#mom-r').fill('131');
      assert.equal(await value('mom-safe'),'0');
      await page.locator('#mom-l').fill('1.5');
      assert.equal(await value('mom-safe'),'—');
      await page.locator('#mom-reset').click();
      assert.equal(await value('mom-safe'),'17,878');
      await page.locator('#mom-lab').screenshot({path:path.join(out,'moments.png')});
      await page.locator('#moments td a[href="#chart-moment-two"]').click();
      await page.waitForURL(/#chart-moment-two$/);
      await page.locator('#chart-moment-two a[href="#MOMENT.THM003"]').click();
      await page.waitForURL(/#MOMENT\.THM003$/);
      // The local number 94 has two different mathematical owners.
      for(const id of ['CH25-eq-94','CH26-eq-94','ax-eq-CH26-R5','ax-eq-Budget-B5','ax-eq-Moments-M8','ax-eq-Forest-13aa']){
        const link=page.locator('a.ax-cite[href="#'+id+'"]').last();
        await link.click({timeout:60000});
        await page.waitForURL(u=>u.hash==='#'+id);
        await page.locator('[id="'+id+'"]').waitFor({state:'visible'});
      }
      await page.close();
      page=await openReader('#CH23.THM044');
      for(const [src,ref,n] of [['CH23.THM044','CH07-eq-9',1],['CH25.LEM002','CH22-eq-26',2]]){
        const links=page.locator('article[id="'+src+'"] a[href="#'+ref+'"]');
        assert.equal(await links.count(),n);
        await links.last().click();
        await page.waitForURL(u=>u.hash==='#'+ref);
      }
      for(const [src,ref] of [['MF.THM009','MF.THM001'],['MF.THM011','MF.THM010'],['MF.THM015','MF.THM013'],
        ['MF.THM020','MF.LEM009'],['MF.COR009','MF.THM021'],['MF.THM022','MF.LEM010'],
        ['MF.THM024','MF.LEM011'],['MF.COR010','MF.THM024']]){
        const input=page.locator('[data-proof="'+src+'"] a[href="#'+ref+'"]');
        assert.equal(await input.count(),1);
      }
      await page.locator('[data-proof="DETECT.PROP002"] a[href="#CH24-eq-65"]').click();
      await page.waitForURL(/#CH24-eq-65$/);
      await page.locator('[data-proof="MF.THM017"] a[href="#MF.LEM007"]').click();
      await page.waitForURL(/#MF\.LEM007$/);
      await page.locator('[data-proof="BUDGET.THM006"] a[href="#BUDGET.PROP003"]').click();
      await page.waitForURL(/#BUDGET\.PROP003$/);
      await page.locator('#budget img[alt^="Two intervals"]').screenshot({path:path.join(out,'repeated.png')});
      await page.locator('#budget td a[href="#chart-budget-return-cost"]').click();
      await page.waitForURL(/#chart-budget-return-cost$/);
      await page.locator('#chart-budget-return-cost a[href="#BUDGET.THM006"]').click();
      await page.waitForURL(/#BUDGET\.THM006$/);
      await page.screenshot({path:path.join(out,'returns.png')});
      console.log('PASS proof routes, local equations and the repeated-window chart.');
      await page.close();
    }
    if(run('static')){
      page=await openReader('#STOP.EX001');
      for(const [section,key,claim,number] of [
        ['static','stop-grid-131040','STOP.EX001','0.217496'],
        ['terminal','term-price-131040','TERM.EX002','0.124062'],
        ['orders','rotor-jump','ROTATE.EX001','13'],
        ['shifts','shift-complete','SHIFT.THM003','3']]){
        const toChart=page.locator('#'+section+' td a[href="#chart-'+key+'"]');
        assert.ok((await toChart.locator('xpath=../..').textContent()).includes(number));
        await toChart.click();
        await page.waitForURL(u=>u.hash==='#chart-'+key);
        await page.locator('#chart-'+key+' a[href="#'+claim+'"]').click();
        await page.waitForURL(u=>u.hash==='#'+claim);
      }
      await page.setViewportSize({width:320,height:1000});
      await page.locator('#term-lab').scrollIntoViewIfNeeded();
      await page.locator('#term-all').uncheck();
      assert.equal(await value('term-loss'),'0');
      await page.locator('#term-z').selectOption('5000');
      assert.equal(await value('term-loss'),'1');
      await page.locator('#term-lab').screenshot({path:path.join(out,'terminal-phone.png')});
      const box=await page.locator('#term-lab').boundingBox();
      assert.ok(box && box.x>=0 && box.x+box.width<=321);
      console.log('PASS four stopped-window chart round trips and mobile phase selection.');
      await page.close();
    }
    if(run('digits')){
      page=await openReader('#digits-lab');
      const panel=page.locator('#digits-lab');
      await panel.waitFor();
      assert.equal(await value('dig-loss'),'10 of 30');
      assert.equal(await value('dig-pairs'),'3 of 3');
      assert.equal(await value('dig-peak'),'2');
      assert.match(await value('dig-trace'),/No input/);
      const positions=panel.locator('#dig-grid button');
      await positions.first().click();
      assert.match(await value('dig-trace'),/Inputs 0, 1$/);
      await panel.screenshot({path:path.join(out,'digits.png')});
      const diagram=page.locator('#digits img[alt^="Equal digit words"]');
      await diagram.screenshot({path:path.join(out,'digit-circles.png'),timeout:90000});
      const plot=page.locator('#dig-windows');
      await plot.waitFor();
      const checkWindows=await plot.evaluate(el=>{
        const node=id=>el.querySelector('#win-'+id);
        const sweep=[];
        const set=(key,v)=>{
          node(key).value=v;
          node(key).dispatchEvent(new Event('input'));
        };
        for(const mode of ['reverse','cycle','paired','matrix']){
          set('mode',mode);
          for(const origin of [0,11,29]){
            set('a',origin);
            for(const l of [1,8,11,12,14,28,30,31,42,60,78,90]){
              set('l',l);
              const v=['now','mean','bound'].map(id=>Number(node(id).textContent));
              sweep.push([mode,origin,l,...v]);
            }
          }
        }
        node('reset').click();
        return sweep;
      });
      const round=x=>Number(x.toFixed(3));
      for(const [mode,start,t,observed,avg,upper] of checkWindows){
        assert.ok(observed<=upper && avg<=upper);
        const s=t%30;
        if(mode==='matrix'){
          assert.equal(avg,round(s*(30-s)/30));
          assert.equal(observed,avg);
        }else if(t>=30){
          assert.equal(avg,round(t/3+s*(30-s)/90));
        }else{
          const wide=mode==='reverse'?11:13;
          const norm=mode==='paired' ? [[1,10],[29,10]] :
                                     [[1,8],[wide,2],[30-wide,2],[29,8]];
          const duplicates=norm.reduce((n,[d,w])=>n+w*Math.max(0,t-d),0);
          assert.equal(avg,round(t*(30-t+duplicates/30)/30));
        }
        if(mode==='paired' && start===0)assert.equal(observed,upper);
      }
      assert.equal(checkWindows.length,144);
      assert.equal(await value('win-now'),'6.4');
      assert.equal(await value('win-mean'),'6.364');
      assert.equal(await value('win-bound'),'6.933');
      await plot.screenshot({path:path.join(out,'digit-windows.png'),timeout:90000});
      for(const div of ['1,1,1','1,2,6']){
        await panel.locator('[data-divisions="'+div+'"]').click();
        assert.equal(await value('dig-loss'),'0 of 30');
        assert.equal(await value('dig-peak'),'1');
      }
      const variants=await panel.evaluate(el=>{
        const picks=[...el.querySelectorAll('select')];
        const records=[];
        for(const a of picks[0].options)for(const b of picks[1].options)for(const c of picks[2].options){
          const divisors=[a,b,c].map(x=>Number(x.value));
          picks.forEach((s,i)=>s.value=divisors[i]);
          picks[0].dispatchEvent(new Event('change'));
          const counts=[...el.querySelectorAll('#dig-grid button')].map(x=>Number(x.textContent));
          records.push({divisors,counts,pairs:el.querySelector('#dig-pairs').textContent});
        }
        return records;
      });
      assert.equal(variants.length,64);
      for(const {divisors,counts,pairs} of variants){
        const answer=[];
        let balanced=0;
        for(let x=0;x<2;x++)for(let y=0;y<3;y++)for(let z=0;z<5;z++){
          let n=0;
          for(let t=0;t<30;t++)if([2,3,5].every((p,i)=>
            (t%(p*divisors[i]))-divisors[i]*[x,y,z][i]>=0 &&
            (t%(p*divisors[i]))-divisors[i]*[x,y,z][i]<divisors[i]))n++;
          answer.push(n);
        }
        assert.deepEqual(counts,answer);
        for(const [p,step] of [[2,15],[3,5],[5,1]]){
          const margin=counts.map((n,i)=>Math.floor(i/step)%p===0 ?
            Array.from({length:p},(_,j)=>counts[i+j*step]).reduce((u,v)=>u+v) : p);
          if(margin.every(n=>n===p))balanced++;
        }
        assert.equal(pairs,balanced+' of 3');
      }
      await panel.locator('[data-divisions="5,2,3"]').click();
      for(const width of [1366,768,375,320]){
        await page.setViewportSize({width,height:width===320 ? 1450 : 920});
        const gap=await panel.evaluate(el=>el.scrollWidth-el.clientWidth);
        assert.ok(gap<=1,'Overflow '+gap+' at '+width);
        assert.ok(await plot.evaluate(el=>el.scrollWidth-el.clientWidth<=1));
        if(width===320){
          await panel.evaluate(async el=>{
            for(let i=0;i<3;i++){
              el.scrollIntoView({block:'center',behavior:'instant'});
              await new Promise(resolve=>requestAnimationFrame(resolve));
            }
          });
          const bounds=await panel.boundingBox();
          assert.ok(bounds && bounds.x>=0 && bounds.x+bounds.width<=width+1 &&
                    bounds.y<725 && bounds.y+bounds.height>725);
          await page.screenshot({path:path.join(out,'digits-small.png'),timeout:90000});
        }
      }
      await page.setViewportSize({width:1366,height:920});
      await panel.locator('a[href="#chart-digit-thirty"]').click();
      await page.waitForURL(/#chart-digit-thirty$/);
      for(const [section,key,claim] of [
        ['digits','digit-max','DIGIT.THM005'],['stride','step-select','STEP.LEM001'],
        ['law','law-maxima','LAW.THM002'],['encoding','code-depth','CODE.LEM001']]){
        await page.locator('#'+section+' td a[href="#chart-'+key+'"]').click();
        await page.waitForURL(u=>u.hash==='#chart-'+key);
        await page.locator('#chart-'+key+' a[href="#'+claim+'"]').click();
        await page.waitForURL(u=>u.hash==='#'+claim);
      }
      await page.close();
      console.log('PASS 64 digit tables, 192 pair tests, 144 windows, cell tracing, four widths and four chart routes.');
    }
    if(run('rates')){
      page=await openReader('#rates-lab');
      const panel=page.locator('#rates-lab');
      await panel.waitFor();
      assert.equal(await value('rates-void'),'7');
      assert.equal(await value('rates-left'),'0');
      await panel.screenshot({path:path.join(out,'rates.png')});
      // Independently enumerated by progressions.py, retaining all active subsets.
      const trials=await panel.evaluate(el=>{
        const site=el.querySelector('#rates-sites'), floor=el.querySelector('#rates-floor');
        const text=id=>el.querySelector('#rates-'+id).textContent;
        const cases=[];
        for(const opt of floor.options){
          floor.value=opt.value;
          const values=[],counts=[],gaps=[];
          for(let l=1;l<=8;l++){
            site.value=String(l);site.dispatchEvent(new Event('change',{bubbles:true}));
            const kept=el.querySelectorAll('.kept').length;
            if(kept!==Number(text('left')))throw Error('Missing survivor');
            const cells=[...el.querySelectorAll('#rates-grid span')];
            const active=[3,7,31,127,2047].filter((m,i)=>{
              const row=cells.slice((l+1)*(i+1)+1,(l+1)*(i+2));
              const hit=row.findIndex(c=>c.className==='strike');
              if(hit>=0&&row.some((c,j)=>(c.className==='strike')!==(j%m===hit)))
                throw Error('Inconsistent residue');
              return hit>=0;
            });
            const share=active.reduce((a,m)=>a*(m-1)/m,100);
            if(share.toFixed(2)+'%'!==text('share'))throw Error('Wrong density');
            values.push(kept);counts.push(active.length);gaps.push(text('void'));
          }
          if(gaps.some(g=>Number(g)!==values.filter(n=>!n).length))throw Error('Wrong gap');
          cases.push([values.join(''),counts.join('')]);
        }
        return cases;
      });
      assert.deepEqual(trials,[
        ['00000001','12334555'],['00000001','12334555'],['00000112','12334444'],
        ['00001223','12333333'],['00001233','12344444'],['00001233','12344444'],
        ['00012345','12333333'],['00123456','12222222'],['01234567','11111111'],
        ['12345678','00000000']]);
      await page.selectOption('#rates-floor','2/3');
      assert.equal(await value('rates-void'),'4');
      const img=page.locator('#fluctuations img[alt^="Two square means"]');
      await img.scrollIntoViewIfNeeded();
      assert.ok(await img.evaluate(async e=>{await e.decode();return e.naturalWidth===880;}));
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:width===320 ? 1450 : 820});
        assert.ok(await panel.evaluate(el=>[el,...el.querySelectorAll('div,span')].every(
          n=>n.scrollWidth<=n.clientWidth+2)));
        if(width===320){
          await panel.evaluate(async el=>{
            for(let i=0;i<3;i++){
              el.scrollIntoView({block:'center',behavior:'instant'});
              await new Promise(resolve=>requestAnimationFrame(resolve));
            }
          });
          const bounds=await panel.boundingBox();
          assert.ok(bounds && bounds.x>=0 && bounds.x+bounds.width<=width+1 &&
                    bounds.y<725 && bounds.y+bounds.height>725);
          await page.screenshot({path:path.join(out,'rates-small.png'),timeout:90000});
        }
      }
      await page.setViewportSize({width:1366,height:920});
      for(const [section,key,claim] of [
        ['progressions','rate-four','RATE.EX001'],['fluctuations','noise-typical','NOISE.THM001'],
        ['witness','wit-price','WIT.THM003'],['weights','weight-every','WEIGHT.COR003'],
        ['powers','power-radical','POWER.COR002']]){
        await page.locator('#'+section+' td a[href="#chart-'+key+'"]').click();
        await page.waitForURL(u=>u.hash==='#chart-'+key);
        await page.locator('#chart-'+key+' a[href="#'+claim+'"]').click();
        await page.waitForURL(u=>u.hash==='#'+claim);
      }
      await page.close();
      console.log('PASS 80 five-clock configurations, two noise curves, four widths and five chart routes.');
    }
    if(run('records')){
      page=await openReader('#records-lab');
      const panel=page.locator('#records-lab');
      await panel.waitFor();
      const rank=async()=>Number(await page.inputValue('#rec-rank'));
      const packed=await panel.evaluate(el=>{
        const [primes,tails,order,abc]=JSON.parse(el.querySelector('#records-data').textContent);
        const starts=tails.map(row=>row[1]),jumps=[0,0,0,0,0];
        let last=0;
        for(let i=0;i<order.length;i+=2){
          const idx=abc.indexOf(order[i])*64+abc.indexOf(order[i+1]);
          const k=starts[idx]++;
          if(i)jumps[k-last+2]++;
          last=k;
        }
        return [primes.length,tails.length,order.length/2,jumps,starts.every((w,i)=>w===tails[i][2]+1)];
      });
      assert.deepEqual(packed,[2584,741,79161,[676,17414,39906,21003,161],true]);
      assert.equal(await value('rec-prime'),'37');
      assert.equal(await value('rec-t'),'1440');
      await page.click('#rec-left');
      assert.equal(await value('rec-width'),'11');
      assert.equal(await value('rec-t'),'1440');
      await page.click('#rec-right');
      assert.equal(await rank(),95);
      await page.click('#rec-next');
      assert.equal(await value('rec-t'),'60480');
      await page.click('#rec-plot [data-rec="97"]');
      assert.equal(await value('rec-t'),'2880');
      assert.equal(await value('rec-width'),'12');
      for(const [a,from,to] of [[9719,3067,3049],[18975,5351,5387]]){
        await page.click('.rec-buttons [data-rec="'+a+'"]');
        assert.equal(await value('rec-prime'),String(from));
        await page.click('#rec-next');
        assert.equal(await value('rec-prime'),String(to));
        await page.click('#rec-prev');
        assert.equal(await rank(),a);
      }
      for(const [a,v] of [[20,'0.562932760'],[8430,'0.575080651'],[79139,'0.576652458']]){
        await page.click('.rec-buttons [data-rec="'+a+'"]');
        assert.ok((await value('rec-score')).startsWith(v),await value('rec-score'));
      }
      await panel.screenshot({path:path.join(out,'records.png'),timeout:90000});
      console.log('PASS 79161 ranks, 741 residuals, support jumps, three peaks.');
      // The late slider endpoint and the two large diagrams need a fresh renderer.
      await page.close();
      page=await openReader('#records-lab');
      await page.fill('#rec-rank','1');
      await page.locator('#rec-rank').press('Tab');
      assert.equal(await value('rec-score'),'Undefined');
      assert.ok(await page.locator('#rec-prev').isDisabled());
      await page.locator('#rec-slider').press('End');
      assert.equal(await rank(),79161);
      assert.ok(await page.locator('#rec-next').isDisabled());
      await page.locator('#recursion img').first().screenshot({path:path.join(out,'records-chart.png'),timeout:90000});
      console.log('PASS record endpoints and support diagram.');
      await page.close();
      page=await openReader('#robin-exchange-lab');
      // Compute expected shares by adding the individual reciprocal divisor weights.
      const robin=page.locator('#robin-exchange-lab');
      const plate=page.locator('#harmonics img[alt^="At 10080"]');
      await plate.evaluate(async img=>{await img.decode();img.scrollIntoView({block:'center',behavior:'instant'})});
      assert.equal(await plate.evaluate(img=>img.naturalWidth),940);
      await plate.screenshot({path:path.join(out,'robin-exchange.png'),timeout:90000});
      assert.equal(await value('rx-d'),'0.000000');
      assert.equal(await value('rx-f'),(128/311).toFixed(6));
      await robin.screenshot({path:path.join(out,'robin-pair.png'),timeout:90000});
      const cases=await robin.evaluate(panel=>{
        const el=k=>panel.querySelector('#rx-'+k);
        const choose=(k,v)=>{el(k).value=v;el(k).dispatchEvent(new Event('change',{bubbles:true}))};
        const read=k=>Number(el(k).textContent);
        let tests=0;
        for(const n of [10080,15120,20160,25200,720720,8192]){
          const divs=[];
          for(let d=1;d<=n;d++)if(!(n%d))divs.push(d);
          const R=divs.reduce((x,d)=>x+1/d,0);
          choose('n',n);
          if(el('h').options[0].disabled!==(R<2))throw Error('Balance gate '+n);
          for(const [mode,h] of [['robin',2*Math.exp(-0.57721566490153286)/Math.log(Math.log(n))],
                                   ['tie',2/R],['raw',1]]){
            if(h>1)continue;
            choose('h',mode);
            for(const flag of ['none','3','5','all','new']){
              choose('s',flag);
              let x=2,y=0,b=0,f=0;
              for(const d of divs){
                if((d&(d-1))===0){b+=h/d;x-=h/d}
                else{
                  y+=h/d;
                  if(flag==='all'||d%Number(flag)===0)f+=h/d;
                }
              }
              const z=x+y+b;
              b/=z;
              const k3=Math.max(0,(1-3*b)/2);
              const check={x:x/z,y:y/z,b,d:Math.abs(x-y)/z,f:(Math.abs(x-y+f)+f)/z,
                           three:k3,four:Math.max(k3,(1-2*b)/3),infinite:b<=1/3?1-2*b:(1-b)**2/(4*b)};
              for(const [k,target] of Object.entries(check))
                if(!(Math.abs(read(k)-target)<=5.001e-7))throw Error([n,mode,flag,k,read(k),target].join(' '));
              if(mode==='robin'&&!el('price').textContent.includes('is below'))throw Error('Strict comparison '+n);
              tests++;
            }
          }
        }
        choose('n',10080);choose('h','robin');choose('s',3);
        return tests;
      });
      assert.equal(cases,85);
      console.log('PASS 85 conditional pairs, signed costs and prime flags.');
      await page.emulateMedia({media:'print'});
      assert.equal(await robin.isVisible(),false);
      assert.equal(await plate.isVisible(),true);
      await page.emulateMedia({media:'screen'});
      // Release the large interaction page before asking for several full-book reflows.
      await page.close();
      page=await openReader('#records-lab');
      await page.locator('#rec-slider').press('End');
      const smallRobin=page.locator('#robin-exchange-lab');
      const smallPlate=page.locator('#harmonics img[alt^="At 10080"]');
      await page.selectOption('#rx-h','robin');
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:820});
        const overflow=await page.locator('#records-lab').evaluate(el=>{
          el.scrollIntoView({block:'start',behavior:'instant'});
          return el.scrollWidth-el.clientWidth;
        });
        assert.ok(overflow<=1,'Panel overflow '+width+' '+overflow);
        if(width===320)await page.screenshot({path:path.join(out,'records-small.png'),timeout:90000});
        const extra=await smallRobin.evaluate(panel=>[panel,...panel.querySelectorAll('select,.pv-summary,.rx-bar')].map(e=>e.scrollWidth-e.clientWidth));
        assert.ok(extra.every(n=>n<=1),'Robin overflow '+width+' '+extra);
        if(width===320) {
          await page.setViewportSize({width,height:1540});
          await smallRobin.evaluate(async el=>{
            await document.fonts.ready;
            el.scrollIntoView({block:'center',behavior:'instant'});
          });
          const box=await smallRobin.boundingBox();
          assert.ok(box.y>20&&box.height+box.y<1500);
          await page.screenshot({path:path.join(out,'robin-pair-phone.png'),clip:box,timeout:90000});
          await smallPlate.screenshot({path:path.join(out,'robin-exchange-phone.png'),timeout:90000});
        }
      }
      await page.close();
      console.log('PASS print and responsive record layouts.');
      page=await openReader('#harmonics');
      let recordLinks=0;
      for(const [section,key,claim] of [
        ['exponents','exchg-hidden','EXCHG.THM004'],
        ['exponents','exchg-new','EXCHG.THM004'],
        ['exponents','exchg-sort','EXCHG.PROP001'],
        ['recursion','block-endpoints','BLOCK.EX001'],
        ['optima','opt-adjacent','OPT.THM002'],
        ['optima','opt-million','OPT.EX002'],
        ['optima','opt-inherited','OPT.THM003'],
        ['optima','opt-unlimited','OPT.THM003'],
        ['harmonics','harm-swap','HARM.THM007'],
        ['harmonics','harm-flag','HARM.COR002'],
        ['harmonics','harm-shuffle','HARM.LEM002'],
        ['harmonics','harm-precision','HARM.THM008'],
        ['harmonics','harm-four','HARM.THM009'],
        ['harmonics','harm-three','HARM.THM009'],
        ['harmonics','harm-tie','HARM.EX001'],
        ['bands','band-average','BAND.THM004'],
        ['bands','band-shuffle','BAND.EX001'],
        ['harmonics','harm-transition','HARM.THM006'],
        ['recursion','block-sign','BLOCK.PROP002'],['optima','opt-free','OPT.LEM001'],
        ['exponents','exchg-transition','EXCHG.THM003'],['harmonics','harm-first','HARM.COR001'],
        ['bands','band-linked','BAND.PROP002']]){
        if(recordLinks && recordLinks%8===0){
          await page.close();
          page=await openReader('#'+section);
        }
        const jump=page.locator('#'+section+' td a[href="#chart-'+key+'"]');
        const back=page.locator('#chart-'+key+' a[href="#'+claim+'"]');
        // One pointer round trip per batch, then activate the other anchors directly.
        if(recordLinks%8===0)await jump.click();
        else await jump.evaluate(el=>el.click());
        await page.waitForURL(u=>u.hash==='#chart-'+key);
        if(recordLinks%8===0)await back.click();
        else await back.evaluate(el=>el.click());
        await page.waitForURL(u=>u.hash==='#'+claim);
        recordLinks++;
      }
      assert.equal(recordLinks,23);
      await page.close();
      console.log('PASS prime support changes, same-tail navigation, peaks, end ranks, 85 Robin settings, four widths, print and 23 proof routes.');
    }
    async function captureFigure(chapter,idx,name){
      const img=page.locator('#'+chapter+' figure img').nth(idx);
      assert.ok(await img.evaluate(async e=>{await e.decode();return e.naturalWidth===940;}));
      // The large reader can still be laying out mathematics above the new section.
      // Centre the decoded image for several paints and reject an empty page crop.
      let rendered=0;
      for(let attempt=0;attempt<3&&rendered<15000;attempt++){
        await img.evaluate(async el=>{
          for(let f=0;f<3;f++){
            el.scrollIntoView({block:'center',behavior:'instant'});
            await new Promise(resolve=>requestAnimationFrame(resolve));
          }
        });
        rendered=(await img.screenshot({path:path.join(out,name+'.png'),timeout:90000})).length;
      }
      assert.ok(rendered>=15000,'No visible content on '+name);
    }
    if(run('profiles')){
      page=await openReader('#ANSWER.EX002');
      for (const [k,d] of [['FOLD.EX003','FOLD.THM002'],['ROLE.COR001','ROLE.THM001'],
            ['COORD.THM001','CH25.THM002'],['ANSWER.THM001','GAIN.THM001'],
            ['ANSWER.THM002','ANSWER.THM001'],['ANSWER.EX001','FINOGA.EX002'],
            ['ANSWER.EX002','ANSWER.THM003']]){
        assert.equal(await page.locator('[data-proof="'+k+'"] a[href="#'+d+'"]').count(),1);
      }
      const closingVisit=async (source,key)=>{
        await page.locator(source+' a[href="#'+key+'"]').first().click({timeout:60000});
        await page.waitForURL(u=>u.hash==='#'+key);
      };
      await closingVisit('#census','ANSWER.EX002');
      await closingVisit('[id="ANSWER.EX002"] + div + nav','chart-answer-locations');
      await closingVisit('#chart-answer-locations','ANSWER.EX002');
      await closingVisit('#census','FOLD.EX003');
      const labelled=await page.locator('[id="FOLD.EX003"] ~ div > table').first()
        .locator('tbody tr').evaluateAll(rows=>rows.map(r=>Array.from(r.cells,c=>Number(c.textContent))));
      assert.deepEqual(labelled,[[19,57,0,0,0,51],[17,51,84,72,66,42],[13,46,96,84,78,30],
                                 [7,41,22,27,21,19],[11,31,52,35,33,13],[5,27,10,6,6,7]]);
      let given=57;
      for(const [q,n,a,b,d,g] of labelled){
        assert.ok(given<=n && d<=Math.min(a,b));
        given=Math.ceil(((q-2)*given-d)/q);
        assert.equal(given,g);
      }
      for(const width of [1366,320]){
        await page.setViewportSize({width,height:900});
        for(const [name,alt] of [['two-draws','The four positive eighths'],
              ['profile','The limit reaches one near exponent'],['answer-path','At the seven-way split'],
              ['empty-lines','On 210 launches the observation']]){
          const graphic=page.locator('img[alt^="'+alt+'"]');
          assert.equal(await graphic.count(),1);
          assert.ok(await graphic.evaluate(el=>el.complete && el.naturalWidth===828));
          // Mathematics above a newly visited chapter may still be moving.
          // Re-centre after the layout and verify the actual crop as well.
          let visible=false;
          for(let attempt=0;attempt<3 && !visible;attempt++){
            await graphic.evaluate(async el=>{
              await el.decode();
              for(let i=0;i<3;i++){
                el.scrollIntoView({block:'center',behavior:'instant'});
                await new Promise(resolve=>requestAnimationFrame(resolve));
              }
            });
            const box=await graphic.boundingBox();
            assert.ok(box && box.x>=0 && box.width>200 && box.x+box.width<=width+1);
            if(box.y<0 || box.y+box.height>900) continue;
            const crop=await page.screenshot({clip:box,path:path.join(out,name+'-'+width+'.png'),timeout:60000});
            visible=await page.evaluate(async data=>{
              const img=new Image();
              img.src='data:image/png;base64,'+data;
              await img.decode();
              const canvas=document.createElement('canvas');
              canvas.width=img.width;
              canvas.height=img.height;
              const ctx=canvas.getContext('2d');
              ctx.drawImage(img,0,0);
              const rgba=ctx.getImageData(0,0,img.width,img.height).data;
              let paper=0,ink=0;
              for(let i=0;i<rgba.length;i+=4){
                if(rgba[i]===243 && rgba[i+1]===245 && rgba[i+2]===239) paper++;
                if(rgba[i]<80 && rgba[i+1]<140 && rgba[i+2]<160) ink++;
              }
              return paper>img.width*img.height/3 && ink>img.width*img.height/100;
            },crop.toString('base64'));
          }
          assert.ok(visible,'Missing plate in screenshot '+name+' at '+width);
        }
      }
      console.log('PASS the two-label guarantee, four final plates at two widths and the empty-window route.');
      await page.close();
      page=await openReader('#profiles-lab');
      const panel=page.locator('#profiles-lab');
      const scores=()=>panel.locator('.pv-summary b').allTextContents();
      assert.deepEqual(await scores(),['0','1/7','3/7']);
      assert.match(await value('pv-message'),/15 down, 15 up and 180 tied/);
      assert.equal(await panel.locator('#pv-pairs .pv-drop').count(),15);
      await panel.screenshot({path:path.join(out,'profile-wheel.png'),timeout:90000});
      for(const [chapter,idx,name] of [['profiles',0,'crossings'],['profiles',1,'threshold']]){
        await captureFigure(chapter,idx,'profile-'+name);
      }
      await panel.locator('[data-pv="18,5,6,13"]').click();
      assert.deepEqual(await scores(),['0','2/9','2/3']);
      assert.deepEqual(await panel.locator('#pv-pairs b').allTextContents(),['(2, 1)','(1, 1)','(2, 1)']);
      await panel.locator('[data-pv="18,7,6,13"]').click();
      assert.deepEqual(await scores(),['1/18','1/18','0']);
      await panel.locator('[data-pv="18,5,6,18"]').click();
      assert.deepEqual(await scores(),['0','0','0']);
      await panel.locator('#pv-label').selectOption('210');
      assert.deepEqual(await scores(),['0','1/9','0']);
      const tests=await page.evaluate(()=>{
        const get=k=>document.getElementById('pv-'+k);
        const ratio=k=>get(k).textContent.split('/').map(Number).reduce((a,b)=>a/b);
        let tests=0;
        for(const p of [3,5,7]){
          get('wheel').value=p;
          const pass=x=>[2,3,5,7].every(q=>q>p||((x-1)%q!==0&&(x+1)%q!==0));
          const count=(x,h)=>Array.from({length:h},(_,i)=>Number(pass(x+i))).reduce((a,b)=>a+b,0);
          for(let a=0;a<210;a++){
            const h=a%36+1;
            get('h').value=h;
            get('x').value=a;
            get('x').dispatchEvent(new Event('input'));
            const hidden=Math.abs(count(a,h)-count(a+18,h));
            let exact=0,six=0;
            for(let x=a;x<a+18;x++){
              if(pass(x)!==pass(x+h)) exact++;
              if(pass(x)) six++;
            }
            if(ratio('hidden')!==hidden/18||ratio('kept')!==exact/18||
               (h%6!==0&&ratio('six')!==six/3)) throw Error('Profile mismatch at '+[p,a,h]);
            tests++;
          }
        }
        return tests;
      });
      assert.equal(tests,630);
      await panel.locator('[data-pv="18,5,6,13"]').click();
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:1180});
        const spills=await panel.evaluate(el=>[el,...el.querySelectorAll('div,span,p,label,button')].filter(n=>n.clientWidth&&n.scrollWidth>n.clientWidth+2).map(n=>n.id||n.className));
        assert.deepEqual(spills,[]);
        if(width===320)await panel.screenshot({path:path.join(out,'profile-phone.png'),timeout:90000});
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      await page.emulateMedia({media:'screen'});
      await page.close();
      console.log('PASS labelled profiles, 630 launches, two figures, four widths and print.');
    }
    if(run('scans')){
      // Isolate this sweep from the 630 updates on the full book.
      page=await openReader('#scans-lab');
      for(const [chapter,idx,name] of [['scans',0,'scans'],['scans',1,'charges']]){
        await captureFigure(chapter,idx,'profile-'+name);
      }
      const scans=page.locator('#scans-lab');
      const report=()=>scans.locator('.pv-summary b').allTextContents();
      assert.deepEqual(await report(),['Infinite','2','4/35']);
      await scans.screenshot({path:path.join(out,'scan-triple.png'),timeout:90000});
      for(const [h,p,k] of [[11,'28','2'],[12,'8','3'],[74,'8','8']]){
        await scans.locator('[data-sc="'+h+'"]').click();
        assert.deepEqual((await report()).slice(0,2),[p,k]);
      }
      const observed=await scans.evaluate(panel=>{
        const el=panel.querySelector('input'), result=[];
        for(let h=0;h<=105;h++){
          el.value=String(h);
          el.dispatchEvent(new Event('input'));
          const [limit,actual,defect]=Array.from(panel.querySelectorAll('.pv-summary b'),v=>v.textContent);
          const cells=Array.from(panel.querySelectorAll('#sc-counts b'),v=>v.textContent);
          result.push({limit,actual,defect,cells});
        }
        return result;
      });
      const hit=x=>x%210<12||(x%210>=36&&x%210<48)?1:0;
      const J=h=>Array.from({length:210},(_,x)=>hit(x)*hit(x+h)).reduce((a,b)=>a+b);
      for(const [h,{limit,actual,defect,cells}] of observed.entries()){
        const j=J(h);
        assert.equal(limit,(['8','11','28'][j]||'Infinite'));
        let k=1;
        while(!J(k*h)) k++;
        assert.equal(actual,h?String(Math.max(2,k)):'Infinite');
        const [u,v=1]=defect.split('/').map(Number);
        assert.equal(210*u,2*v*Math.abs(j-J(2*h)));
        const words=Array(8).fill(0);
        for(let x=0;x<210;x++) words[4*hit(x)+2*hit(x+h)+hit(x+2*h)]++;
        const after=[0,1,4,5,2,3,6,7];
        assert.deepEqual(cells,words.map((v,i)=>v===words[after[i]]?String(v):v+' → '+words[after[i]]));
      }
      await scans.locator('[data-sc="6"]').click();
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:1180});
        const spills=await scans.evaluate(el=>[el,...el.querySelectorAll('div,span,p,label,button')].filter(n=>n.clientWidth&&n.scrollWidth>n.clientWidth+2).map(n=>n.id||n.className));
        assert.deepEqual(spills,[]);
        if(width===320){
          // The math above the panel continues to reflow on the full-size book.
          // Sample the viewport directly after positioning the panel.
          await scans.evaluate(el=>el.scrollIntoView({block:'start',behavior:'instant'}));
          await page.screenshot({path:path.join(out,'scan-phone.png'),timeout:30000});
        }
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await scans.isVisible(),false);
      await page.emulateMedia({media:'screen'});
      await page.close();
      console.log('PASS 106 scan spacings, two figures, four widths and print.');
    }
    if(run('signs')){
      page=await openReader('#signs-lab');
      for(const chapter of ['signs','thinning']) await captureFigure(chapter,0,chapter);
      await captureFigure('signs',1,'proth');
      const panel=page.locator('#signs-lab');
      const report=()=>panel.locator('.pv-summary b').allTextContents();
      const pairs='02 01 10 01 11 11 02 11 11 02 11 01 01 10 11'.split(' ');
      assert.deepEqual(await report(),['10','5','1/3']);
      assert.match(await value('sg-terms'),/9 fails.*7 passes and 23 passes/);
      assert.deepEqual(await panel.locator('#sg-shifts b').allTextContents(),
                       pairs.map(([i,j])=>'('+i+', '+j+')'));
      await panel.locator('#sg-shifts button').nth(1).click();
      assert.match(await value('sg-terms'),/25 fails.*23 passes.*39 fails/);
      for(const [L,lost,tv] of [[1,5,'1/3'],[3,8,'8/15'],[5,6,'2/5'],[15,8,'8/15']]){
        await panel.locator('[data-sg="'+L+'"]').click();
        assert.deepEqual(await report(),[String(15-lost),String(lost),tv]);
        const records=await panel.evaluate(el=>Array.from(el.querySelectorAll('#sg-shifts button'),button=>{
          button.click();
          return [button.getAttribute('aria-pressed'),el.querySelector('#sg-record').textContent];
        }));
        // The reversed record occurs at shifts v with u+v = -1 modulo L.
        for(const [u,[pressed,detail]] of records.entries()){
          const [i,j]=pairs[u];
          const before=pairs.filter((p,v)=>p===i+j&&(v-u)%L===0).length;
          const after=pairs.filter((p,v)=>p===j+i&&(u+v+1)%L===0).length;
          const key=L===1?'('+i+', '+j+')':'(label '+u%L+', count '+i+') and (label '+(14-u)%L+', count '+j+')';
          assert.equal(pressed,'true');
          assert.equal(detail,'The record '+key+' occurs '+before+' time'+(before===1?'':'s')+
                       ' before the exchange and '+after+' after it.');
        }
      }
      await panel.locator('[data-sg="3"]').click();
      await panel.locator('#sg-shifts button').first().click();
      await panel.screenshot({path:path.join(out,'signs-lab.png'),timeout:90000});
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:1180});
        const spills=await panel.evaluate(el=>[el,...el.querySelectorAll('div,span,p,button')].filter(n=>n.clientWidth&&n.scrollWidth>n.clientWidth+2).map(n=>n.id||n.className));
        assert.deepEqual(spills,[]);
        if(width===320){
          await panel.evaluate(el=>el.scrollIntoView({block:'start',behavior:'instant'}));
          await page.screenshot({path:path.join(out,'signs-phone.png'),timeout:30000});
        }
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      await page.emulateMedia({media:'screen'});
      await page.close();
      console.log('PASS 15 coefficient shifts at four label resolutions, three figures, four widths and print.');
    }
    if(run('labels')){
      page=await openReader('#labels-lab');
      await captureFigure('labels',0,'labels');
      const panel=page.locator('#labels-lab'), menu=panel.locator('#lb-order');
      const report=()=>panel.locator('.pv-summary b').allTextContents();
      assert.deepEqual(await report(),['4','3/15','7/15']);
      const examples=[
        ['23,7,25,9',['4','0','0']],
        ['25,9,7,23',['2','3/15','6/15']],
        ['7,23,9,25',['4','3/15','7/15']]
      ];
      for(const [key,expected] of examples){
        const button=panel.locator('[data-lb="'+key+'"]');
        if(key===examples[0][0]) await button.press('Enter');
        else await button.click();
        assert.equal(await menu.inputValue(),key);
        assert.deepEqual(await report(),expected);
        assert.equal(await button.getAttribute('aria-pressed'),'true');
      }
      await menu.selectOption('9,25,7,23');
      assert.deepEqual(await report(),['0','0','0']);
      assert.equal(await panel.locator('[aria-pressed="true"]').count(),0);
      const results=await panel.evaluate(el=>{
        const order=el.querySelector('select');
        const grid=id=>Object.fromEntries(Array.from(el.querySelectorAll('#'+id+' span'),
          cell=>[cell.firstChild.textContent,cell.querySelector('b').textContent]));
        return Array.from(order.options,option=>{
          order.value=option.value;
          order.dispatchEvent(new Event('change'));
          return {
            key:order.value, image:el.querySelector('#lb-image').textContent,
            overlap:el.querySelector('#lb-overlap').textContent,
            totals:Array.from(el.querySelectorAll('.pv-summary b'),b=>b.textContent),
            pairs:grid('lb-pairs'), sets:grid('lb-sets')
          };
        });
      });
      assert.equal(results.length,24);
      assert.equal(new Set(results.map(r=>r.key)).size,24);
      // The exact set counts are indexed by bit masks in the original site order.
      // Transport them directly, independently of the lab's shift enumeration.
      const sites=[9,25,7,23], atoms=[0,1,0,1,0,1,2,2,1,3,1,0,1,0,2,0];
      const members=m=>sites.filter((_,i)=>m&(1<<i));
      const name=m=>m?'{'+members(m).join(', ')+'}':'∅';
      const classes=[0,0,0];
      for(const {key,image,overlap,totals,pairs,sets} of results){
        const labels=key.split(',').map(Number);
        assert.deepEqual(labels.slice().sort(),sites.slice().sort());
        const bits=labels.map(v=>1<<sites.indexOf(v));
        const move=m=>bits.reduce((out,b,i)=>m&(1<<i)?out|b:out,0);
        const target=move(6), shared=members(target&6).length;
        const k=labels.filter((v,i)=>v!==sites[i]).length;
        classes[shared]++;
        assert.equal(image,'{25, 7} → '+name(target));
        assert.equal(overlap,['No labels in common.','One label in common.','The pair stays intact.'][shared]);
        assert.deepEqual(totals,[String(k),shared===2?'0':'3/15',['7/15','6/15','0'][shared]]);
        assert.equal(Object.keys(pairs).length,6);
        assert.equal(Object.keys(sets).length,16);
        atoms.forEach((v,m)=>{
          assert.equal(sets[name(move(m))],atoms[move(m)]+' → '+v);
          if(members(m).length===2)
            assert.equal(pairs[name(m)],(m===6?6:3)+' → '+(m===target?6:3));
        });
      }
      assert.deepEqual(classes,[4,16,4]);
      await menu.selectOption('7,23,9,25');
      await panel.screenshot({path:path.join(out,'labels-lab.png'),timeout:90000});
      await panel.locator('summary').press('Enter');
      assert.equal(await panel.locator('#lb-sets').isVisible(),true);
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:1180});
        const spills=await panel.evaluate(el=>[el,...el.querySelectorAll('div,span,p,button,select,summary')].filter(n=>n.clientWidth&&n.scrollWidth>n.clientWidth+2).map(n=>n.id||n.className));
        assert.deepEqual(spills,[]);
        if(width===320){
          await panel.locator('summary').click();
          await panel.evaluate(el=>el.scrollIntoView({block:'start',behavior:'instant'}));
          await page.screenshot({path:path.join(out,'labels-phone.png'),timeout:30000});
        }
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      await page.emulateMedia({media:'screen'});
      await page.close();
      console.log('PASS 24 label permutations, six pairs, 16 exact sets, four widths and print.');
    }
    if(run('choices')){
      page=await openReader('#choices-lab');
      for(const chapter of ['choices','cells']) await captureFigure(chapter,0,chapter);
      let panel=page.locator('#choices-lab');
      const menu=panel.locator('#ch-order');
      const report=()=>panel.locator('.pv-summary b').allTextContents();
      const example=key=>panel.locator('[data-ch-example="'+key+'"]');
      const switches=panel.locator('#ch-path button');
      assert.deepEqual(await report(),['2/35','51/35','28/35']);
      await example('5723-57').press('Enter');
      assert.equal(await menu.inputValue(),'5723');
      assert.deepEqual(await report(),['7/35','28/35','28/35']);
      await switches.nth(1).click();
      assert.equal(await switches.nth(1).getAttribute('aria-pressed'),'false');
      await switches.nth(0).press('Space');
      assert.deepEqual(await report(),['1/1','0/1','0/1']);
      await example('2357-2357').click();
      assert.deepEqual(await report(),['12/210','306/210','266/210']);
      await menu.selectOption('7532');
      assert.equal(await panel.locator('[data-ch-example][aria-pressed=true]').count(),0);
      assert.deepEqual(await panel.locator('#ch-path b').allTextContents(),['7','5','3','2']);
      const results=await panel.evaluate(el=>{
        const menu=el.querySelector('select');
        const switches=Array.from(el.querySelectorAll('#ch-path button'));
        const isPaid=b=>b.getAttribute('aria-pressed')==='true';
        return Array.from(menu.options,option=>{
          menu.value=option.value;
          menu.dispatchEvent(new Event('change'));
          return Array.from({length:16},(_,i)=>{
            switches.forEach((b,j)=>{if(isPaid(b)!==Boolean(i&(1<<j))) b.click()});
            return {
              order:menu.value, mask:i,
              paid:switches.filter(isPaid).map(b=>Number(b.querySelector('b').textContent)),
              totals:Array.from(el.querySelectorAll('.pv-summary b'),b=>b.textContent)
            };
          });
        }).flat();
      });
      assert.equal(results.length,384);
      assert.equal(new Set(results.map(r=>r.order+'-'+r.paid.join(''))).size,384);
      // Compute p* independently on the twelve acceptable leaves. Two leaves
      // can coexist exactly when their first disagreement is a paid answer.
      const goals=[0,1,2,3,4,5,36,37,38,39,40,41], axes=[2,3,5,7];
      const check=({order,paid,totals})=>{
        const path=Array.from(order,Number);
        assert.deepEqual(path.slice().sort(),axes);
        const targets=goals.map(v=>path.map(q=>v%q));
        function simultaneous(mask){
          if(!mask) return 0;
          const i=31-Math.clz32(mask), rest=mask-(1<<i);
          let ok=rest;
          for(let j=0;j<i;j++) if(rest&(1<<j)){
            const first=path.find((q,k)=>targets[i][k]!==targets[j][k]);
            if(!paid.includes(first)) ok-=1<<j;
          }
          return Math.max(simultaneous(rest),1+simultaneous(ok));
        }
        // Try each accepted answer to each input. A cost is paid only for a
        // change at a charged prime. Missing branches can never force success.
        function mean(j,leaves){
          if(j===4) return 0;
          const q=path[j];
          const terms=Array.from(new Set(leaves.map(w=>w[j])),y=>
            [y,mean(j+1,leaves.filter(w=>w[j]===y))]);
          if(!paid.includes(q)) return Math.min(...terms.map(t=>t[1]));
          let sum=0;
          for(let x=0;x<q;x++) sum+=Math.min(...terms.map(([y,v])=>v+Number(x!==y)));
          return sum/q;
        }
        let fixed=0;
        for(let x=0;x<210;x++)
          fixed+=Math.min(...goals.map(v=>paid.filter(q=>(x-v)%q!==0).length));
        const count=paid.reduce((a,b)=>a*b,1);
        assert.deepEqual(totals,[simultaneous(4095),Math.round(mean(0,targets)*count),fixed*count/210]
          .map(n=>n+'/'+count),order+' charged '+paid);
      };
      for(const row of results){
        assert.deepEqual(row.paid,Array.from(row.order,Number).filter((q,j)=>row.mask&(1<<j)));
        check(row);
      }
      await example('2357-57').click();
      assert.match(await value('ch-range'),/2 of 35.*7 of 35/);
      await panel.screenshot({path:path.join(out,'choices-lab.png'),timeout:90000});
      // Release the 384-setting sweep before resizing the entire book.
      // Reopen the same panel and confirm its state in the fresh renderer.
      await page.close();
      page=await openReader('#choices-lab');
      panel=page.locator('#choices-lab');
      assert.deepEqual(await report(),['2/35','51/35','28/35']);
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:1180});
        for(const key of ['2357-2357','2357-57']){
          await example(key).click();
          const spills=await panel.evaluate(el=>[el,...el.querySelectorAll('div,span,p,button,select,b')]
            .filter(n=>n.clientWidth&&n.scrollWidth>n.clientWidth+2).map(n=>n.id||n.className));
          assert.deepEqual(spills,[]);
        }
        if(width===320){
          await panel.evaluate(el=>el.scrollIntoView({block:'start',behavior:'instant'}));
          await page.screenshot({path:path.join(out,'choices-phone.png'),timeout:30000});
        }
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      await page.emulateMedia({media:'screen'});
      await page.close();
      console.log('PASS 384 choices of order and charged primes, three costs, two figures, four widths and print.');
    }
    if(run('widths')){
      page=await openReader('#width-lab');
      const panel=page.locator('#width-lab');
      await captureFigure('sieve',0,'widths');
      const scores=()=>panel.locator('.pv-summary b').allTextContents();
      assert.deepEqual(await scores(),['0 to 5','5','17.157%']);
      assert.match(await value('wd-note'),/60,060 windows.*167,040 votes.*122 windows/);
      await panel.screenshot({path:path.join(out,'widths-lab.png'),timeout:85000});
      const census=await page.evaluate(()=>{
        const get=k=>document.getElementById('wd-'+k);
        const sizes=get('m'),wheel=get('wheel');
        const result=[];
        for(const [W,phi] of [[210,48],[30030,5760]]){
          const steps=new Int32Array(W);
          const gcd=(a,b)=>b?gcd(b,a%b):a;
          wheel.value=String(W);
          wheel.dispatchEvent(new Event('change'));
          let sum=0,moment=0;
          for(let m=0;m<512;m++){
            const freq=new Map();
            for(let i=0;i<W;i++){
              const v=steps[i],w=steps[i]+=Number(gcd(i+m,W)===1);
              freq.set(v,(freq.get(v)||0)+1);
              freq.set(w,(freq.get(w)||0)+1);
            }
            const values=[...freq.keys()],lo=Math.min(...values),hi=Math.max(...values);
            let d=0;
            for(const a of values)for(const b of values)d+=Math.abs(a-b)*freq.get(a)*freq.get(b);
            const swap=(100*d/(4*W*(2*m+1)*phi)).toFixed(3)+'%';
            sizes.value=String(m);
            sizes.dispatchEvent(new Event('input'));
            if(get('width').textContent!==String(hi-lo)||get('swap').textContent!==swap||
               get('endpoints').textContent!==lo+' to '+hi)throw Error('wrong swap law at '+W+' '+m);
            const bars=[...get('bars').children];
            for(let j=lo;j<=hi;j++){
              const n=freq.get(j)||0;
              const nums=[...bars[j-lo].querySelectorAll('span')].map(e=>Number(e.title.split(' / ')[0].replaceAll(',','')));
              if(nums[0]!==n||nums[1]!==n*j)throw Error('bad mass at '+W+' '+m+' '+j);
            }
            sum+=hi-lo;
            moment+=(m+1)*(hi-lo);
          }
          result.push([sum,moment]);
        }
        return result;
      });
      assert.deepEqual(census[1],[4528,1222432]);
      await page.locator('[data-wd="0"]').click();
      assert.equal(await value('wd-endpoints'),'0 to 1');
      await page.locator('#wd-m').press('ArrowRight');
      assert.equal(await value('wd-length'),'1½');
      await page.locator('[data-wd="20"]').click();
      await page.locator('#wd-wheel').selectOption('210');
      assert.equal(await value('wd-width'),'5');
      await page.locator('[data-wd="14"]').click();
      assert.equal(await value('wd-width'),'3');
      await page.locator('#wd-wheel').selectOption('30030');
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:950});
        for(const m of [511,14]){
          await page.locator('[data-wd="'+m+'"]').click();
          assert.ok(await panel.evaluate(el=>el.scrollWidth<=el.clientWidth+1),'widths overflow '+width);
        }
        if(width===320)await panel.screenshot({path:path.join(out,'widths-phone.png'),timeout:85000});
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      assert.ok(await page.locator('#sieve figure img').first().isVisible());
      await page.emulateMedia({media:'screen'});
      assert.equal(await page.locator('#width-certificate').count(),1);
      assert.equal(await page.locator('[id="SIEVE.THM004"] + .ax-links a[href="#chart-linear-over-square"]').count(),1);
      console.log('PASS 1024 window exchanges, all histograms, width figure, four widths and print.');
      await page.close();
    }
    if(run('factors')){
      page=await openReader('#factor-lab');
      const panel=page.locator('#factor-lab');
      const scores=()=>panel.locator('.pv-summary b').allTextContents();
      const cut=page.locator('#fa-window');
      const strike=q=>page.locator('#fa-primes [data-prime="'+q+'"]').click();
      await captureFigure('factors',0,'factors');
      assert.deepEqual(await scores(),['3','5','12/5','0']);
      assert.match(await value('fa-sites'),/354 \(5\).*384 \(5, 7, 11\).*402 \(13\)/);
      await panel.screenshot({path:path.join(out,'factors-lab.png'),timeout:85000});
      await strike(5);
      assert.deepEqual(await scores(),['1','1','0','0']);
      await cut.selectOption('420');
      assert.deepEqual(await scores(),['2','1','0','3']);
      assert.match(await value('fa-math'),/excess 3\/2/);
      await strike(13);
      assert.deepEqual(await scores(),['1','0','—','3']);
      await cut.selectOption('419');
      assert.deepEqual(await scores(),['0','0','—','0']);
      assert.match(await value('fa-math'),/undefined/);
      await cut.selectOption('97');
      assert.deepEqual(await scores(),['299','132','10/11','561']);
      await page.locator('#fa-all').click();
      assert.deepEqual(await scores(),['187','0','—','561']);
      await page.locator('#fa-clear').click();
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:950});
        console.log('Checking factor controls at',width);
        const overflow=await panel.evaluate(async el=>{
          const set=(name,v,event)=>{
            const control=el.querySelector('#fa-'+name);
            control.value=String(v);
            control.dispatchEvent(new Event(event,{bubbles:true}));
          };
          const diffs=[];
          for(const w of [97,420]){
            set('window',w,'change');
            set('length',59,'input');
            await new Promise(resolve=>requestAnimationFrame(resolve));
            diffs.push(el.scrollWidth-el.clientWidth);
          }
          set('length',4,'input');
          return diffs;
        });
        assert.ok(overflow.every(x=>x<=1),'factors overflow '+width);
        assert.deepEqual(await scores(),['4','5','3/5','3']);
        if(width===320)await panel.screenshot({path:path.join(out,'factors-phone.png'),timeout:85000});
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      assert.ok(await page.locator('#factors figure img').first().isVisible());
      await page.emulateMedia({media:'screen'});
      assert.equal(await page.locator('#factor-extension,#factor-payoff').count(),2);
      assert.equal(await page.locator('[id="FACT.THM003"] + .ax-links a[href="#chart-fact-variance"]').count(),1);
      // Run the long synchronous input sequence after the viewport and
      // print changes so that the layout work is independent of the sweep.
      const tests=await page.evaluate(()=>{
        const el=k=>document.getElementById('fa-'+k);
        const length=el('length');
        const gcd=(a,b)=>b?gcd(b,a%b):a;
        function fraction(a,b){
          const d=gcd(a,b);
          return b===d?String(a/d):(a/d)+'/'+(b/d);
        }
        let count=0;
        for(const [w,r] of [['97',30],['419',3],['420',3]]){
          el('window').value=w;
          el('window').dispatchEvent(new Event('change'));
          const primes=[...el('primes').children];
          const masks=w==='97'?[0]:Array.from({length:16},(_,i)=>i);
          for(const mask of masks){
            el('clear').click();
            primes.forEach((b,i)=>{if((mask>>i)&1)b.click()});
            const triple=mask&7?0:r;
            const A=w==='97'?132:triple+Number(!(mask&1))+Number(!(mask&8));
            const total=w==='97'?561:w==='419'?0:3;
            for(let n=4;n<=61;n++){
              length.value=String(n);
              length.dispatchEvent(new Event('input'));
              // Compute the price from the list payoff on a good word.
              const a=Math.floor(n/3), m=a*(a+1);
              const lam=6*m+(n%3===0?0:2);
              const top=n===61?4:n*(n-1)*((n-2)*lam-6*m);
              const bottom=n===61?1:6*n*Math.floor(n*n/4)*m;
              const expect=A?fraction(triple*top,A*bottom):'—';
              if(el('cost').textContent!==expect||Number(el('A').textContent)!==A||
                 Number(el('sum').textContent)!==total)throw Error([w,mask,n,expect,el('cost').textContent]);
              count++;
            }
          }
        }
        return count;
      });
      assert.equal(tests,33*58);
      console.log('PASS 1914 marked factor costs, both boundary windows, full census at 97, four widths and print.');
      await page.close();
    }
    if(run('partners')){
      page=await openReader('#partner-lab');
      const panel=page.locator('#partner-lab');
      const raw=require('node:child_process').execFileSync('python3',['-B',path.join(__dirname,'partners.py'),'--report'],{encoding:'utf8'});
      const rows=raw.trim().split('\n').filter(line=>/^\d+ /.test(line));
      assert.equal(rows.length,18);
      await captureFigure('partners',0,'partners');
      assert.equal(await value('pa-count'),'61');
      await panel.screenshot({path:path.join(out,'partners-lab.png'),timeout:85000});
      await page.locator('#pa-mode').selectOption('high');
      assert.equal(await value('pa-count'),'63');
      assert.equal(await value('pa-same'),'92.5431%');
      await page.locator('#pa-across').click();
      assert.equal(await value('pa-other'),'83.5155%');
      const switched=await value('pa-aa');
      await page.locator('#pa-mode').selectOption('low');
      assert.equal(await value('pa-aa'),switched);
      await page.locator('#pa-within').click();
      assert.equal(await value('pa-aa'),'0.053148');
      assert.equal(await page.locator('[id="PART.THM002"] + .ax-links a[href="#chart-part-swap"]').count(),1);
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:920});
        const overflow=await panel.evaluate(async el=>{
          for(let k=0;k<4;k++){
            el.scrollIntoView({block:'center',behavior:'instant'});
            await new Promise(resolve=>requestAnimationFrame(resolve));
          }
          return [el,...el.querySelectorAll('button,td,th,table,.pv-summary')].map(e=>e.scrollWidth-e.clientWidth);
        });
        assert.ok(overflow.every(x=>x<=1),'partners overflow '+width+': '+overflow.join(','));
        if(width===320)await panel.screenshot({path:path.join(out,'partners-phone.png'),timeout:85000});
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      assert.ok(await page.locator('#partners figure img').first().isVisible());
      await page.emulateMedia({media:'screen'});
      const actual=await panel.evaluate((el,tests)=>tests.map(line=>{
        const [cut,mode]=line.split(' '),node=k=>el.querySelector('#pa-'+k);
        node('z').value=cut;
        node('mode').value=mode;
        node('mode').dispatchEvent(new Event('change'));
        return [cut,mode,el.dataset.law].join(' ');
      }),rows);
      assert.deepEqual(actual,rows);
      console.log('PASS 18 laws against exact arithmetic, partner switch, proof link, four widths and print.');
      await page.close();
    }
    if(run('indices')){
      page=await openReader('#index-lab');
      const panel=page.locator('#index-lab');
      const raw=require('node:child_process').execFileSync('python3',['-B',path.join(__dirname,'indices.py'),'--report'],{encoding:'utf8'});
      const rows=raw.trim().split('\n').filter(line=>/^(basic|off|same|equal) /.test(line));
      assert.equal(rows.length,64);
      await captureFigure('indices',0,'indices');
      assert.equal(await value('ix-fine'),'314 / 487');
      assert.equal(await value('ix-coarse'),'198 / 487');
      await panel.screenshot({path:path.join(out,'indices-lab.png'),timeout:85000});
      await page.locator('#ix-mode').selectOption('same');
      assert.equal(await value('ix-extra'),'14848');
      await page.locator('#ix-mode').selectOption('off');
      assert.equal(await value('ix-fine'),'312 / 485');
      await page.locator('#ix-mode').selectOption('equal');
      assert.equal(await value('ix-fine'),'116 / 289');
      assert.equal(await value('ix-coarse'),'0 / 289');
      assert.equal(await page.locator('[id="INDEX.LEM001"] + .ax-links a[href="#chart-index-group"]').count(),1);
      assert.equal(await page.locator('[id="MATCH.THM001"] + .ax-links a[href="#chart-match-price"]').count(),1);
      assert.equal(await page.locator('[id="ORIENT.THM002"] + .ax-links a[href="#chart-orient-unique"]').count(),1);
      assert.equal(await page.locator('[id="COMPAT.THM001"] + .ax-links a[href="#chart-compat-equal"]').count(),1);
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:1100});
        const overflow=await panel.evaluate(async el=>{
          for(let k=0;k<4;k++){
            el.scrollIntoView({block:'center',behavior:'instant'});
            await new Promise(resolve=>requestAnimationFrame(resolve));
          }
          return [el,...el.querySelectorAll('select,.ix-bars,.pv-summary')].map(e=>e.scrollWidth-e.clientWidth);
        });
        assert.ok(overflow.every(x=>x<=1),'indices overflow '+width+': '+overflow.join(','));
        if(width===320)await page.screenshot({path:path.join(out,'indices-phone.png'),timeout:85000});
      }
      await page.emulateMedia({media:'print'});
      assert.equal(await panel.isVisible(),false);
      assert.ok(await page.locator('#indices figure img').first().isVisible());
      await page.emulateMedia({media:'screen'});
      const actual=await panel.evaluate((el,tests)=>tests.map(line=>{
        const [mode,s,t]=line.split(' '),node=k=>el.querySelector('#ix-'+k);
        node('mode').value=mode;
        node('s').value=s;
        node('t').value=t;
        node('t').dispatchEvent(new Event('change'));
        return el.dataset.law;
      }),rows);
      assert.deepEqual(actual,rows);
      console.log('PASS 64 selected switches at 173, four linked results, four widths and print.');
      await page.close();
    }
    if(run('layout')){
      page=await openReader('#chart-twins');
      await page.locator('#chart-twins').waitFor();
      await page.screenshot({path:path.join(out,'atlas.png')});
      await page.locator('#query').fill('CH25.PROP002');
      await page.locator('#query').press('Enter');
      await page.waitForURL(/#CH25\.PROP002$/);
      await page.locator('[id="CH25.PROP002"] .ax-links a').first().click();
      await page.waitForURL(/#chart-twins$/);
      for(const width of [1366,800,375,320]){
        await page.setViewportSize({width,height:820});
        if(width===375)await page.locator('[data-sv="0"]').click();
        const stats=await page.evaluate(()=>{
          const shown=e=>e.clientWidth>0&&!e.closest('thead');
          const spill=e=>e.scrollWidth-e.clientWidth>3;
          const items=[...document.querySelectorAll('.ax-set tr,.ax-set td, .ax-set th,.ax-text, .ax-text p, .ax-text li, .ax-formula, .ax-uses')];
          return {width:document.documentElement.scrollWidth,
            overflow:items.filter(n=>shown(n)&&spill(n)).map(n=>n.textContent.slice(0,55)).slice(0,8)};
        });
        console.log(width,JSON.stringify(stats));assert.ok(stats.width<=width+2);assert.deepEqual(stats.overflow,[]);
        if(width===320){
          const mobile=page.locator('#bg-lab');
          await page.setViewportSize({width,height:1120});
          await mobile.evaluate(async el=>{
            for(let n=0;n<3;n++){
              el.scrollIntoView({block:'center',behavior:'instant'});
              await new Promise(resolve=>requestAnimationFrame(resolve));
            }
          });
          const box=await mobile.boundingBox();
          assert.ok(box && box.x>=0 && box.x+box.width<=width+1 && box.y<600 && box.y+box.height>500);
          await page.screenshot({path:path.join(out,'budget-phone.png'),timeout:90000});
        }
        if(width===375)await page.locator('#chart-twins').screenshot({path:path.join(out,'small.png')});
      }
      await page.close();
    }
    assert.deepEqual(errors,[]);
    console.log('PASS offline checks', selected.length?selected:groups);
  }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
