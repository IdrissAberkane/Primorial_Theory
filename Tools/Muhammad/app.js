
const $=id=>document.getElementById(id),nf=n=>Number(n).toLocaleString('en-US'), round=(x,p=3)=>Number(x.toFixed(p)).toString().replace('-','−');
const icons={
 bridge:'M3 19V12M4 12l2-1m2-1 2-1m2-1 2-1m2-1 2-1M20 5v8M5 19a2 2 0 1 1-4 0 2 2 0 0 1 4 0m17-6a2 2 0 1 1-4 0 2 2 0 0 1 4 0',
 cube:'M12 2 3 7v10l9 5 9-5V7L12 2Zm0 10 9-5M12 12 3 7m9 5v10',
 conic:'M3 3q18 9 0 18M21 3Q3 12 21 21M2 12h20',
 book:'M12 6c-3-2-6-2-10-2v15q7-1 10 2 3-3 10-2V4c-4 0-7 0-10 2Zm0 0v15',
 left:'M14 6 8 12l6 6',right:'M9 6l6 6-6 6',arrow:'M3 12h17m-6-6 6 6-6 6',
 expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',shrink:'M9 3v6H3m12-6v6h6M3 15h6v6m6 0v-6h6',
 reset:'M4 10a8 8 0 1 1 1 7M4 4v6h6',plus:'M4 12h16M12 4v16',minus:'M4 12h16',
 close:'M5 5l14 14M5 19 19 5',labels:'M3 18h3M4.5 18V6L2 8M9 9c0-4 5-4 5-1 0 2-5 5-5 9h5m3-10c5-3 6 5 1 5 5-1 5 8-1 5',
 hull:'M4 16 11 3l10 14-17-1Zm7-13 1 18L4 16m8 5 9-4',gaps:'M9 9l6 6m0-6-6 6M21 12a9 9 0 1 0-18 0 9 9 0 1 0 18 0',
 spin:'M6 6Q1 8 2 13c1 6 18 6 20 0q1-4-5-6m-5-4v18M6 2v5H2',
 mirror:'M12 3v18M9 5 2 11l7 7V5Zm6 0 7 6-7 7V5Z',focus:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6M15 12a3 3 0 1 0-6 0 3 3 0 1 0 6 0'
};
const ico=n=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${icons[n]}"/></svg>`;
document.querySelectorAll('[data-icon]').forEach(x=>x.innerHTML=ico(x.dataset.icon));
const phases=['A','B','C'],colors={A:'#4a92e7',B:'#ed695b',C:'#39b982'};
const dot=p=>`<i class="dot" style="--dot:${colors[p]}"></i>`;
const tag=p=>`<span class="pill" style="color:${colors[p]}">${dot(p)}${p}</span>`;
const fmtPC=f=>(100*f).toFixed(2)+'%';
const pair=(title,value)=>`<span>${title}</span><span>${value}</span>`;
const metric=(title,val)=>`<div class="metric"><div class="micro">${title}</div><b>${val}</b></div>`;
const seg=(id,on)=>$(id).setAttribute('aria-pressed',String(!!on));
const tuple=h=>'('+h.join(', ')+')';
const compress=w=>w.replace(/V{2,}/g,u=>'V'+String(u.length).split('').map(d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]).join(''));
const ops=w=>w?Array.from(w,l=>`<span class="op ${l}">${l}</span>`).join(''):'<span class="op">Empty word</span>';
const nav=(a,b)=>`<div class="navpair"><button class="icon" data-act="${a}" aria-label="Previous" title="Previous">${ico('left')}</button><button class="icon" data-act="${b}" aria-label="Next" title="Next">${ico('right')}</button></div>`;
const names=['Point','Segment','Right triangle','Triangular prism'];
const limits=ACV.rows.map(r=>r.reduce((n,x)=>Math.max(n,x.k),0));
const listByX=new Map(ACV.capped(9).map(n=>[n.x.toString(),n]));
const L={v:3,power:false,family:-1,part:-1,layer:null,selected:listByX.get('25'),section:null,cursor:0,range:null,mod:3,spin:false,labels:true,bridges:true,hull:true,gaps:true,gap:null};
let launchModel;
const S={mode:'launch',v:3,tree:false,cumulative:true,blocks:false,binary:false,bridges:true,layer:null,mod:3,labels:true,hull:true,gaps:true,spin:false,selected:listByX.get('25'),scope:'cap',gap:null,section:0};
const C={mode:'grid',space:false,k:2,v:2,eps:-.5,B:4,limit:6,mirror:false,reflectCut:true,region:false,page:0,counts:(k,v)=>ACV.cell(k,v).length};
const slicesCache=new Map();
let model,sections,viewNode,redraw=0,previousKey='',wordFocus=null;
const cone=makeCone($('cone'));
const poly=makePoly(hit=>{if(S.mode==='launch')return launchPick(hit);if(hit.node)selectNode(hit.node);else if(hit.gap){S.gap=hit.gap;panelPoly();$('side').scrollTop=0}},showTip,d=>S.mode==='launch'?launchStep(d):stepNode(d));
function showTip(hit,x,y){
 const tooltip=$('tooltip');
 if(!hit){tooltip.hidden=true;return}
 const n=hit.node;
 tooltip.innerHTML=S.mode==='launch'?launchTip(hit):n?`${tag(n.phase)} <strong>${n.x}</strong> · ${n.bits} bit${n.bits===1?'':'s'} · ${n.k} X · ${n.v} V<br><span class="mono">${compress(n.word)||'Root'}</span>`:`Forbidden site · ${tuple(hit.gap)}`;
 tooltip.hidden=false;tooltip.style.left=Math.max(2,Math.min(x+15,$('viewport').clientWidth-tooltip.offsetWidth-5))+'px';
 tooltip.style.top=Math.max(2,Math.min(y+13,$('viewport').clientHeight-tooltip.offsetHeight-5))+'px';
}
function getSections(v){
 if(!slicesCache.has(v)){
   const groups=new Map();
   for(const n of ACV.rows[v]){
    let prefix=n.h.slice(0,Math.max(0,v-3)),key=prefix.join(',');
    if(!groups.has(key))groups.set(key,{prefix,nodes:[]});
    groups.get(key).nodes.push(n);
   }slicesCache.set(v,[...groups.values()]);
 }return slicesCache.get(v)
}
const siteOf=(n,v)=>ACV.get(n.word+'V'.repeat(Math.max(0,v-n.v)));
function sectionFor(n){
 const h=siteOf(n,S.v).h.slice(0,Math.max(0,S.v-3)).join(',');
 return getSections(S.v).findIndex(g=>g.prefix.join(',')===h)
}
function updateModel(){
 sections=getSections(S.v);
 const key=S.v+'|'+S.tree+'|'+S.cumulative+'|'+S.blocks+'|'+S.binary+'|'+(S.tree||S.cumulative?0:S.section);
 if(key!==previousKey){
   previousKey=key;
   if(S.cumulative)model=S.blocks?nesting.model(S.v):diagonalLayout.model(S.v,S.binary);
   else if(S.tree)model={tree:true,v:S.v,nodes:ACV.capped(S.v),hull:{holes:[]}};
   else{
     const group=sections[S.section]||sections[0];
     let coords=group.nodes.map(n=>[...n.h.slice(-3),0,0,0].slice(0,3));
     model={tree:false,v:S.v,nodes:group.nodes,coords,hull:siteHull(coords)};
   }
   $('slice').innerHTML=sections.map((s,i)=>`<option value="${i}">${i+1}/${sections.length} · ${tuple(s.prefix)} · ${s.nodes.length} sites</option>`).join('');
   showTip();
 }
 viewNode=(S.cumulative||S.tree)?S.selected:siteOf(S.selected,S.v);
}
function chooseV(v){
 if(v===S.v)return;
 S.v=v;S.gap=null;S.spin=false;S.layer=null;
 if(S.cumulative){
   while(S.selected.v>v)S.selected=S.selected.parent;
   S.section=sectionFor(S.selected);render(true);$('side').scrollTop=0;return;
 }
 const arr=getSections(v);
 S.section=arr.reduce((best,g,i)=>g.nodes.length>arr[best].nodes.length?i:best,0);
 const list=arr[S.section].nodes;
 S.selected=[1,3,17,25][v]?listByX.get(String([1,3,17,25][v])):list[Math.floor(list.length/2)];
 render(true);$('side').scrollTop=0;
}
function selectNode(n,focus=false){
 if(!n)return;
 if(n.v>S.v)S.v=n.v;
 if(S.cumulative&&S.layer!==null&&(S.blocks?n.v>S.layer:n.v!==S.layer))S.layer=null;
 S.gap=null;S.selected=n;S.section=sectionFor(n);
 render();$('side').scrollTop=0;
 if(focus)poly.focus();
}
function stepNode(d){
 const list=model.diagonal&&S.layer!==null?ACV.rows[S.layer]:model.nodes,i=list.indexOf(viewNode);
 const n=list[(i+d+list.length)%list.length];selectNode(n);
 if((S.tree||S.cumulative)&&model.nodes.length>150)poly.focus();
}
function chooseSection(i){
 S.section=(i+sections.length)%sections.length;
 const list=sections[S.section].nodes;S.selected=list[Math.floor(list.length/2)];S.gap=null;
 render(true);$('side').scrollTop=0;
}
const M=j=>'M'+'₀₁₂₃₄₅₆₇₈₉'[j];
function layerPanel(){
 const box=$('layerBox');
 box.hidden=!S.cumulative||S.v===0;
 if(box.hidden)return;
 const exact=!!model.diagonal;
 $('layerLabel').textContent=exact?'Diagonal':'Emphasize';
 $('layerSelect').setAttribute('aria-label',exact?'Select a V diagonal':'Emphasize a cumulative polytope');
 const title=exact?diagonalLayout.name:M;
 const members=j=>exact?ACV.rows[j]:ACV.capped(j);
 const levels=Array.from({length:S.v+(exact?1:0)},(_,i)=>i);
 const key=S.layer===null?'all':String(S.layer);
 const names=['all',...levels.map(String)];
 $('layerButtons').innerHTML=names.map(d=>`<button data-layer="${d}" aria-pressed="${key===d}" title="${d==='all'?'Show every layer':'Emphasize '+title(+d)+' · '+nf(members(+d).length)+' endpoints'}">${d==='all'?'All':title(+d)}</button>`).join('');
 $('layerSelect').innerHTML=names.map(d=>`<option value="${d}">${d==='all'?'All levels':title(+d)+' · '+nf(members(+d).length)}</option>`).join('');
 $('layerSelect').value=key;
 $('layerTotal').textContent=key==='all'?'':nf(members(S.layer).length)+' of '+nf(model.nodes.length);
}
function highlight(d){
 S.layer=d==='all'?null:+d;
 S.spin=false;
 if(S.layer!==null){
   while(S.selected.v>S.layer)S.selected=S.selected.parent;
   if(model.diagonal&&S.selected.v!==S.layer)S.selected=siteOf(S.selected,S.layer);
 }
 S.section=sectionFor(S.selected);
 render(!model.diagonal);
 if(model.diagonal||S.blocks&&S.layer!==null&&S.v>3)poly.frameLayer(S.layer);
}
function txtSelection(){
 const list=ACV.rows[S.v],holes=model.hull.holes.length;
 $('overline').textContent=(S.tree?'All endpoints':'Dimension '+String(S.v).padStart(2,'0'))+'  /  '+(S.tree?'V ≤ '+S.v:'V = '+S.v);
 $('stageTitle').textContent=S.tree?'Reduced ACV tree':names[S.v]||'Three-dimensional section';
 $('caption').innerHTML=S.tree?`<b>${nf(model.nodes.length)}</b> endpoints from 1 · dashed V edges · solid X edges`:
   `<b>${model.nodes.length}</b> ${S.v>3?'sites in section':model.nodes.length===1?'occupied site':'occupied sites'}${S.v>3?' '+(S.section+1)+' of '+sections.length:''} · <b>${holes}</b> forbidden${S.v===3?' · sloping roof':''}`;
 $('hint').textContent=(S.tree||!S.v?'Drag to pan · Scroll to zoom':'Drag to orbit · Shift-drag to pan · Pinch to zoom');
 $('legend').innerHTML=(S.mod===3?`<span>${dot('A')}A · −1</span><span>${dot('B')}B · 0</span><span>${dot('C')}C · +1</span>`:
    `<span>−${(S.mod-1)/2} <i class="scale"></i> +${(S.mod-1)/2}</span><span>mod ${S.mod}</span>`)+
    (S.gaps&&!S.tree&&holes?'<span><i class="hole">⊗</i> Blocked</span>':'');
 $('lower').innerHTML=metric('V budget',S.v)+metric('Sites at V',nf(list.length))+metric('Endpoints ≤ V',nf(ACV.capped(S.v).length))+metric('Max X',limits[S.v])+
   `<button class="action" data-act="intersect">View intersection ${ico('arrow')}</button>`;
 if(S.cumulative){
   const earlier=ACV.capped(S.v-1).length;
   $('overline').textContent='Cumulative  /  V ≤ '+S.v;
   $('stageTitle').textContent=S.v===0?'Root · '+M(0):'Muhammad polytope '+M(S.v);
   $('caption').innerHTML=S.v?`<b>${nf(earlier)}</b> inherited + <b>${nf(list.length)}</b> new = <b>${nf(model.nodes.length)}</b> endpoints${S.v>3?' · 3D projection':''}`:'One endpoint · empty word';
   if(!model.diagonal)$('legend').innerHTML+=(S.v?'<span class="keyEdge">V</span><span class="keyEdge solid">X</span><span class="keyEdge first">M₁</span>':'');
   $('lower').innerHTML=metric('Inherited',nf(earlier))+metric('New at '+S.v+' V',nf(list.length))+metric('Cumulative',nf(model.nodes.length))+metric('Max X',limits[S.v])+`<button class="action" data-act="intersect">View intersection ${ico('arrow')}</button>`;
 }
}
function diagonalText(){
 const j=S.layer??S.v, t=diagonalLayout.name(j), nb=ACV.rows[j].length;
 $('overline').textContent='Cumulative  /  V ≤ '+S.v;
 $('stageTitle').textContent='Muhammad polytope '+M(S.v);
 $('caption').innerHTML=`<b style="color:${diagonalLayout.tint(j,model)}">${t}</b> · exactly ${j} V · <b>${nf(nb)}</b> endpoint${nb===1?'':'s'} · <b>${nf(model.nodes.length)}</b> total`;
 $('hint').textContent=S.v?'Two-finger drag to orbit · Pinch to zoom':'Pinch to zoom';
 $('legend').innerHTML+=(S.v?`<span class="keyEdge solid">V</span><span class="keyEdge realX">X</span>${S.bridges&&S.v>1?'<span class="keyEdge join">Diagonal guide</span>':''}`:'');
 $('axisNote').textContent=S.v?'Drag to orbit · Shift-drag to pan':'Root · 1 bit';
}
function massPanel(){
 const scope=S.scope, a=ACV.stats(scope==='exact'?ACV.rows[S.v]:ACV.capped(S.v)), other=scope==='rest';
 const vals=phases.map(p=>other?ACV.ambient[p]-a.mass[p]:a.mass[p]);
 const total=vals.reduce((s,x)=>s+x,0), f=vals.map(x=>x/total),sig=Math.sqrt(f.reduce((s,x)=>s+(x-1/3)**2,0)/3);
 return `<section class="panel"><div class="between"><h3>Hurwitz balance</h3><select id="scope" aria-label="Mass population">${[['cap','Up to '+S.v+' V'],['exact','Exactly '+S.v+' V'],['rest','Outside cap']].map(([key,title])=>`<option value="${key}" ${scope===key?'selected':''}>${title}</option>`).join('')}</select></div>
 <div class="massbar">${phases.map((p,i)=>`<div style="width:${100*f[i]}%;background:${colors[p]}"></div>`).join('')}</div>
 <div class="massList">${phases.map((p,i)=>`<div><span class="dotline">${dot(p)} ${p} ${other?'':`<small>· ${nf(a.counts[p])}</small>`}</span><b>${fmtPC(f[i])}</b></div>`).join('')}</div>
 <div class="pairs">${pair('Total mass',total.toPrecision(6))}${pair('Deviation σ',fmtPC(sig))}</div>
 <p class="note">${other?'All positive odds outside this V ceiling.':'All '+nf(a.n)+' endpoints in the chosen population.'} Weighted by <span class="mathline" style="font-size:14px">(3<i>x</i> + 1)<sup>−9/8</sup></span>.</p><button class="linkButton" data-act="mass">How mass is counted ${ico('right')}</button></section>`;
}

// Keep the actual bit-length rows in sight even while V is horizontal.
const bitRows=new Map();
function heightKey(n){
 if(!model.diagonal||model.binary||!model.v)return '';
 if(!bitRows.has(model.v)){
   const grouped=Array.from({length:model.maxBits},()=>[]);
   for(const a of model.nodes)grouped[a.bits-1].push(a);
   for(const row of grouped)row.sort((a,b)=>a.x<b.x?-1:a.x>b.x?1:0);
   bitRows.set(model.v,grouped);
 }
 const rows=bitRows.get(model.v),count=rows[n.bits-1].length;
 const pitch=Math.max(9,Math.min(20,198/rows.length)),height=pitch*rows.length+4;
 const shapes=rows.map((row,i)=>{
  const y=2+pitch*(rows.length-i-.5),cur=i+1===n.bits;
  const step=Math.min(28,220/Math.max(1,row.length));
  let marks=cur?`<rect y="${y-pitch/2}" x="0" width="260" height="${pitch}" rx="4" fill="#214044"/>`:'';
  if(cur||pitch>=12||i%2===0)marks+=`<text x="27" y="${y+.6}" text-anchor="end" fill="${cur?'#94f4e3':'#91a7bc'}">${i+1}b</text>`;
  if(row.length>110){
    marks+=`<path d="M37 ${y}h212" stroke="#688aa3" stroke-width="4" stroke-linecap="round"/><rect x="115" y="${y-4.5}" width="43" height="9" fill="#132536"/><text x="136" y="${y+.5}" fill="#bcd1de">${nf(row.length)}</text>`;
    if(cur)marks+=`<circle cx="${37+212*row.indexOf(n)/(row.length-1)}" cy="${y}" r="2.6" fill="#90f3de" stroke="#142231"/>`;
    return marks;
  }
  return marks+row.map((a,k)=>{
    const x=34+(k+.5)*step,c=ACV.color(a,S.mod),ring=a===n?' stroke="#99fff2" stroke-width="1.5"':'';
    if(pitch>=16&&step>=String(a.x).length*6.6+7)
      return `<rect x="${x-(step-2)/2}" y="${y-7.5}" width="${step-2}" height="15" rx="4" fill="${c}" fill-opacity=".29"${ring}/><text x="${x}" y="${y+.55}" fill="#f3f9ff">${a.x}</text>`;
    return `<circle cx="${x}" cy="${y}" r="${Math.min(4,step*.39,pitch*.33)}" fill="${c}"${ring}/>`;
  }).join('');
 }).join('');
 return `<button type="button" class="heightKey" data-act="height" title="Open binary height" aria-label="Open binary height. ${nf(count)} endpoints of length ${n.bits}."><span class="between"><b>Binary height</b><span>${nf(count)} at ${n.bits} bit${n.bits===1?'':'s'} ${ico('right')}</span></span><svg class="bands" viewBox="0 0 260 ${height}" text-anchor="middle" dominant-baseline="central" font-size="${Math.min(11,pitch*.86)}" font-weight="550" aria-hidden="true">${shapes}</svg></button>`;
}

function inspector(){
 const n=S.selected,p=n.phase, t=n.x%BigInt(S.mod),b=t>BigInt((S.mod-1)/2)?t-BigInt(S.mod):t;
 const chain=[];for(let a=n;a;a=a.parent)chain.push(a);chain.reverse();
 const stack=siteOf(n,S.v).stack;
 const rule=n.x===1n?'The initial C loop is removed. V gives 5.':p==='B'?'B blocks X. A V step is still possible.':`Next X · ${p}(${n.x}) = ${((p==='A'?2n:4n)*n.x-1n)/3n}`;
 return `<section class="panel"><div class="between"><div class="micro">Selected endpoint</div>${nav('prev','next')}</div>
 <div class="readout"><span class="ball" style="--dot:${colors[p]}"></span><span class="num">${n.x}</span>${tag(p)}<button class="icon" data-act="focus" title="Center selected site" aria-label="Center selected site" style="margin-left:auto">${ico('focus')}</button></div>
 <p class="narrow">${rule}</p>${heightKey(n)}<div class="pairs">${pair('Word counts',n.k+' X · '+n.v+' V')+pair('Binary length',n.bits+' bit'+(n.bits===1?'':'s'))+pair('Binary value',n.x.toString(2)+'<sub>2</sub>')+(model.diagonal?pair('Diagonal',diagonalLayout.name(n.v)+' · '+nf(n.idx+1)+' / '+nf(ACV.rows[n.v].length)):'')+(S.cumulative?pair('Block lengths',tuple(blockAddress(n,S.v)))+pair('First appears in',M(n.v)):pair('Run coordinates',tuple(n.h)))+pair('Balanced mod '+S.mod,(b>0n?'+':'')+String(b).replace('-','−'))+pair('Hurwitz weight',n.weight.toPrecision(5))}</div>
 <div class="sectionLabel">Legal word from 1</div><div class="word" aria-label="${n.word||'Root'}">${ops(n.word)}</div>
 <div class="path">${chain.map(a=>`<strong style="color:${colors[a.phase]}">${a.x}</strong>`).join('<span>→</span>')}</div>
 ${stack.length>1?`<div class="sectionLabel">${S.cumulative?'V chain':'Same site · trailing V steps'}</div><div class="siteStack">${stack.map(a=>`<button data-word="${a.word}" aria-pressed="${a===n}">${dot(a.phase)}${a.x}</button>`).join('<span class="small">→</span>')}</div>${!S.tree&&!S.cumulative&&n.v<S.v?`<p class="note">The full-budget label for this site is ${viewNode.x}.</p>`:''}`:''}
 </section>`
}
function gapPanel(){
 const h=S.gap, pre=sections[S.section].prefix, full=pre.concat(h).slice(0,S.v);
 let y=ACV.get(''),block=null;
 for(const j of full){
   y=ACV.get(y.word+'V');
   for(let i=0;i<j;i++){if(y.phase==='B'){block=y;break}y=ACV.get(y.word+y.phase)}
   if(block)break;
 }
 return `<section class="panel"><div class="between"><div class="micro">Forbidden site</div><button class="icon" data-act="ungap">${ico('close')}</button></div>
 <div class="readout"><span class="num" style="font-size:22px">${tuple(full)}</span></div>
 <p>This lattice point lies in the displayed hull. Its proposed run reaches <strong>${block.x}</strong>, a multiple of three, before the next required X.</p>
 <div class="word">${ops(block.word)}</div>
 <button class="linkButton" data-word="${block.word}">Inspect the block at ${block.x} ${ico('arrow')}</button></section>`;
}
function panelPoly(){
 const blocks=[
 'At root 1, the trivial C loop is deleted. Every nonempty path begins with V.',
 'V sends 1 to 5. One A reaches 3, which blocks the run. The two sites carry three endpoints.',
 'The first site stops at 21. The other gives 13, 17, 11, 7 and 9. The two legs have lengths 1 and 4.',
 'Six columns have lengths 2, 3, 0, 0, 3 and 4. The launches at 69 and 45 are blocked. Select a crossed ring to see why.'
 ];
 const note=model.diagonal?(S.binary?
   'From the front, each row contains numbers of one binary length. Drag to see the selected bit plane from the side. V raises the length by two bits. X can change it by one or leave it unchanged. The brighter band follows the selected endpoint.':
   'From the front, V moves right and X moves up. Drag to see binary length in depth. The mint plane passes through all numbers of the selected length. The gold trace joins all words using the full V budget. A dashed section connects two runs on the same diagonal. Select a diagonal below the drawing to follow it with the arrows.'):
   S.cumulative?
   (S.v===0?blocks[0]:'The gold segment joins 1, 5 and 3. Each V opens the next coordinate at 1. Each X adds one to it. Earlier words keep zero in every unused coordinate.'+(S.v>3?' Higher axes are projected into 3D. Emphasize a smaller polytope to inspect it in place.':'')):
   S.tree?'Every node is a distinct odd integer. Solid edges are X steps. Dashed edges spend one V. Zoom in to separate dense rows.':blocks[S.v]||'The prefix fixes the first '+(S.v-3)+' run lengths. This hull is computed from the occupied sites of the displayed section. Counts below the plot cover the whole budget.';
 $('side').innerHTML=(S.gap?gapPanel():inspector())+massPanel()+`<section class="panel"><h3>${S.tree?'Reading the tree':'Reading the geometry'}</h3><p>${note}</p><button class="linkButton" data-act="about">Open field guide ${ico('right')}</button></section>`;
}
function renderPoly(reset){
 updateModel();
 $('budgets').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.budget===S.v)));
 seg('tree',S.tree);seg('sites',!S.tree&&!S.cumulative);seg('cumulative',!!model.diagonal);seg('blocks',S.blocks);layerPanel();
 $('axisRow').hidden=!model.diagonal;seg('axis',!S.binary);seg('binary',S.binary);
 $('bridges').hidden=!model.diagonal||S.v<2;seg('bridges',S.bridges);
 $('front').setAttribute('aria-label',model.diagonal?'Muhammad diagonals. Drag or use Shift and arrow keys to rotate. Shift-drag to pan. Arrows select a word. Plus or minus zooms. Home restores the front view.':'Polytope. Drag to orbit, use arrow keys to select nodes and plus or minus to zoom.');
 $('mod').value=S.mod;
 for(const prop of ['labels','spin','hull','gaps'])seg(prop,S[prop]);
 $('spin').hidden=S.tree||!S.v;$('hull').hidden=model.diagonal||S.tree||S.v<2;$('gaps').hidden=S.tree||!model.hull.holes.length;
 $('sliceBox').hidden=S.tree||S.cumulative||S.v<=3;$('slice').value=S.section;
 $('zoomers').hidden=false;txtSelection();if(model.diagonal)diagonalText();panelPoly();poly.show(model,S,viewNode,reset);
}


const pageSize=5;
const swatch=(color,label)=>`<span><i class="swatch" style="--sw:${color}"></i>${label}</span>`;
const equation=inner=>`<div class="equation"><span>${inner}</span></div>`;
const actual=(k,v)=>ACV.cell(k,v);
const onCut=(k,v)=>Math.abs(k+v-C.eps*(k-v)-C.B)<1e-8;
const maxField=()=>Math.min(C.limit,9);
function pickCell(k,v,selected=null){
 C.k=k;C.v=v;wordFocus=selected;C.page=selected?Math.max(0,Math.floor(actual(k,v).indexOf(selected)/pageSize)):0;
 renderConic();$('side').scrollTop=0;
}
function cellPanel(){
 const {k,v,page}=C, words=actual(k,v), count=words.length,start=page*pageSize, pages=Math.ceil(count/pageSize);
 const total=ACV.capped(v).reduce((a,n)=>a+(n.k<=k),0);
 return `<section class="panel"><div class="between"><div class="micro">Exact intersection</div>${pages>1?nav('prevPage','nextPage'):''}</div>
 <div class="readout"><span class="num">${nf(count)}</span><strong>legal word${count===1?'':'s'}</strong></div>
 <p class="narrow">${k} X · ${v} V${C.mode==='cut'?' · '+(onCut(k,v)?'on this cut':'off this cut'):''}${pages>1?' · page '+(page+1)+' of '+pages:''}</p>
 ${count?`<div class="wordList">${words.slice(start,start+pageSize).map(n=>`<button data-open="${n.word}" title="Open ${n.word||'root'} in Polytopes" aria-pressed="${wordFocus===n}">${dot(n.phase)}<span class="code mono">${compress(n.word)||'Root'}</span><span class="value">${n.x}</span>${ico('arrow')}</button>`).join('')}</div>
 <p class="note">Select a word to find its endpoint in the cumulative polytope.</p>`:`<p>${v===0?'Without V the reduced tree stays at 1.': 'The curves cross here, but no reduced word from 1 has this pair of counts.'}</p>`}
 <div class="pairs">${pair('Both ceilings',nf(total)+' endpoint'+(total===1?'':'s'))+pair('Counts included','X ≤ '+k+' · V ≤ '+v)+
   (v>=k?pair('Guaranteed at this pair','≥ '+nf(k?2**Math.min(k-1,v-k):1)):'')}</div>
 ${k!==v&&k<=9?`<button class="linkButton" data-act="swap">Swap X and V · ${nf(actual(v,k).length)} word${actual(v,k).length!==1?'s':''} ${ico('arrow')}</button>`:''}</section>`
}
function gridPanel(){
 const {k,v}=C;
 return `<section class="panel"><h3>${k&&v?'A right angle in the plane':'A degenerate section'}</h3>
 <div class="family"><span style="color:var(--blue)">Pascal</span><span class="mathline">${k?`Y² = ${4*k}(${k} − D)`:'Y = 0, D ≤ 0'}</span></div>
 <div class="family"><span style="color:var(--green)">Muhammad</span><span class="mathline">${v?`Y² = ${4*v}(${v} + D)`:'Y = 0, D ≥ 0'}</span></div>
 <p>${k&&v?'Both parabolas have focus O. At their crossing the two normals have dot product zero. The dashed radius equals the word length.':'A budget fixed at zero gives a ray. Only the origin survives on the positive D ray after removing the initial C loop.'}</p>
 <button class="linkButton" data-act="about">Derive the equations ${ico('right')}</button></section>
 <section class="panel"><h3>Reading the plane</h3><p>Each disk represents one pair of counts. The number inside gives its multiplicity. A hollow disk marks an empty pair. Choose <strong>Ceilings</strong> to shade all pairs at or below both counts. The reflected curves add no words.</p><p class="note">Displayed counts run from 0 to ${C.limit} X and 0 to ${maxField()} V. Increase either counter to widen the view.</p></section>`;
}
const classify=e=>e===0?'Circle':Math.abs(e)<1?'Ellipse':e===-1?'Pascal parabola':e===1?'Muhammad parabola':'Hyperbola';
const presets=[[-2,'−2'],[-1,'Pascal'],[-.5,'−½'],[0,'Circle'],[.5,'+½'],[1,'Muhammad'],[2,'+2']];
function mixedPanel(){
 const {eps:e,B}=C, ae=Math.abs(e);
 let w=0,n=0,occ=0;
 for(let k=0;k<=C.limit;k++)for(let v=0;v<=maxField();v++)if(onCut(k,v)){
   const size=C.counts(k,v);w+=size;n++;occ+=size>0;
 }
 const eq=e===0?'T':('T '+(e>0?'−':'+')+' '+(ae===1?'':round(ae))+'D');
 const explain=e===0?'Every point on the circle has the same word length.':e===-1?'The plane fixes the Pascal count at '+round(B/2)+' X.':e===1?'The plane fixes the Muhammad count at '+round(B/2)+' V.':ae>1?'The condition T ≥ 0 selects a single branch.':'Both letter counts have positive cost, giving a bounded ellipse.';
 return `<section class="panel"><div class="micro">Cutting plane</div>${equation(eq+' = '+B)}
 <div class="preset">${presets.map(([x,t])=>`<button data-eps="${x}" aria-pressed="${e===x}" title="Tilt ${round(x)}">${t}</button>`).join('')}</div>
 <p>${explain}</p>
 <div class="pairs">${pair('Eccentricity',round(ae))+pair('Occupied pairs',occ+' / '+n)+pair('Legal words on cut',nf(w))}</div>
 <p class="note">Counts within 0–${C.limit} X and 0–${maxField()} V. Only integral pairs can carry words.</p>
 <button class="linkButton" data-act="example">Explore 3X − V = 4 ${ico('arrow')}</button><br><button class="linkButton" data-act="about">Why the shape changes ${ico('right')}</button></section>`;
}
function drawActive(){
 if(S.mode!=='conic')poly.resize();
 else if(C.space)cone.update(C);
 else drawConics($('plot'),C.mode==='grid'?C:{...C,mirror:C.reflectCut},(k,v)=>pickCell(k,v));
}
function renderConic(){
 const {space,k,v,eps,B,mirror}=C, grid=C.mode==='grid';
 C.limit=Math.max(6,k,v);
 $('sliceBox').hidden=true;$('layerBox').hidden=true;$('axisRow').hidden=true;$('zoomers').hidden=!space;$('conicOpts').hidden=space;
 $('plot').toggleAttribute('hidden',space);$('cone').hidden=!space;
 $('cx').value=k;$('cv').value=v;seg('flat',!space);seg('space',space);seg('reflect',grid?mirror:C.reflectCut);$('region').hidden=!grid;seg('region',C.region);
 seg('grid',grid);seg('cut',!grid);
 document.querySelectorAll('[data-adj]').forEach(b=>{const [id,d]=b.dataset.adj.split(','); b.disabled=+d<0?+$(id).value<=0:+$(id).value>=+$(id).max});
 $('overline').textContent=(space?'3D cone':'D, Y plane')+'  /  '+(grid?'Exact budgets':'Mixed budget');
 $('stageTitle').textContent=grid?'Pascal ∩ Muhammad':classify(eps);
 $('caption').innerHTML=grid?`<b>${k} X</b> and <b>${v} V</b> · ${k&&v?'common focus at O · 90° in the plane':'zero budget ray'}`:`<span class="mathline">T − εD = B</span> &nbsp;·&nbsp; eccentricity <b>${round(Math.abs(eps))}</b>`;
 $('hint').textContent=space?'Two-finger drag to orbit · Pinch to zoom':'Select any crossing';
 $('legend').innerHTML=(grid?swatch('#64a9ff','Pascal · X')+swatch('#64dec0','Muhammad · V'):swatch('#edc17c','Mixed cut'))+(space?swatch('#93aabf','Dashed reflection'):(grid&&C.region?swatch('#edc17c','Both ceilings'):'')+'<span><i class="emptyRing"></i> Empty</span>');
 if(grid){
   $('lower').innerHTML=metric('D · excess',round(k-v))+metric('Y · ordinate',round(2*Math.sqrt(k*v)))+metric('T · length',k+v)+metric('Words',nf(C.counts(k,v)))+`<button class="action" data-act="tilt">Tilt the plane ${ico('arrow')}</button>`;
 }else{
   if(!$('eps'))$('lower').innerHTML=`<div class="ranges"><div><div class="between"><label for="eps" class="micro">Tilt ε</label><output id="tiltNum" for="eps"></output></div><input id="eps" type="range" min="-2" max="2" step=".05"></div><div><div class="between"><label class="micro" for="intercept">Intercept B</label><output id="interNum" for="intercept"></output></div><input id="intercept" type="range" min="1" max="16" step="1"></div><div><button class="action" data-act="pivot">Through 17 ${ico('focus')}</button></div></div>`;
   $('eps').value=eps;$('intercept').value=B;$('tiltNum').textContent=round(eps,2);$('interNum').textContent=B;
 }
 $('side').innerHTML=grid?cellPanel()+gridPanel():mixedPanel()+cellPanel();
 drawActive();
}
function render(reset=false){
 const isLaunch=S.mode==='launch',isPoly=S.mode==='poly',isConic=S.mode==='conic';
 seg('launchTab',isLaunch);seg('polyTab',isPoly);seg('conicTab',isConic);
 $('scene').hidden=$('polyOpts').hidden=isConic;
 $('polyControls').hidden=!isPoly;
 $('oldAxis').hidden=$('axisNote').hidden=isLaunch;
 $('launchControls').hidden=$('launchBar').hidden=!isLaunch;
 if(!isLaunch)$('familyRow').hidden=true;
 $('conicControls').hidden=!isConic;
 if(!isConic){
  $('plot').setAttribute('hidden','');$('cone').hidden=true;$('conicOpts').hidden=true;
  if(isLaunch)renderLaunch(reset);else renderPoly(reset);
 }else{poly.pause();renderConic()}
}

function openPoly(n){
 S.mode='poly';S.tree=false;S.cumulative=true;S.blocks=false;S.layer=null;S.v=Math.max(S.v,n.v);S.gap=null;S.selected=n;S.section=sectionFor(n);S.spin=false;
 render(true);if(S.v>4)poly.focus();$('side').scrollTop=0;window.scrollTo(0,0);
}
function changePage(d){
 const p=Math.ceil(C.counts(C.k,C.v)/pageSize);C.page=(C.page+d+p)%p;
 const scroll=$('side').scrollTop;renderConic();$('side').scrollTop=scroll;
}
function setNumber(el,val){
 const t=Math.max(0,Math.min(+el.max,Math.round(Number(val)||0)));
 if(el.id==='cx')pickCell(t,C.v);else pickCell(C.k,t);
}
function fullLabel(){
 const on=document.fullscreenElement||document.body.classList.contains('expanded');
 $('expand').innerHTML=ico(on?'shrink':'expand');$('expand').title=on?'Restore view':'Expand laboratory';
 $('expand').setAttribute('aria-label',$('expand').title);
}
async function toggleFull(){
 try{
   if(document.fullscreenElement)await document.exitFullscreen();
   else if(document.body.classList.contains('expanded'))document.body.classList.remove('expanded');
   else await document.documentElement.requestFullscreen();
 }catch{document.body.classList.toggle('expanded')}
 fullLabel();
}
document.addEventListener('fullscreenchange',fullLabel);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('guide').open){document.body.classList.remove('expanded');fullLabel()}});
document.addEventListener('click',e=>{
 const b=e.target.closest('button');
 if(!b||b.disabled)return;
 const d=b.dataset, id=b.id;
 if(d.go){S.mode=d.go;render();$('side').scrollTop=0;return}
 if(d.budget!==undefined)return chooseV(+d.budget);
 if(d.guide!==undefined)return guide(+d.guide);
 if(S.mode==='launch'&&launchClick(b))return;
 if(d.adj){const [a,step]=d.adj.split(',');return setNumber($(a),+$(a).value+Number(step))}
 if(d.layer!==undefined)return highlight(d.layer);
 if(d.word!==undefined)return selectNode(ACV.get(d.word),S.cumulative&&S.v>4);
 if(d.open!==undefined)return openPoly(ACV.get(d.open));
 if(d.eps!==undefined){C.eps=+d.eps;return renderConic()}
 if(d.act){
  switch(d.act){
    case 'about':return guide(S.mode==='conic'?1:0);
    case 'mass':return guide(2);
    case 'prev':return stepNode(-1);
    case 'next':return stepNode(1);
    case 'height':S.binary=true;S.spin=false;render(true);$('side').scrollTop=0;window.scrollTo(0,0);return;
    case 'focus':S.spin=false;render();poly.focus();return;
    case 'ungap':S.gap=null;return panelPoly();
    case 'intersect':{
     const n=S.selected;
     S.mode='conic';C.mode='grid';C.space=false;C.k=n.k;C.v=n.v;wordFocus=n;
     C.page=Math.floor(actual(n.k,n.v).indexOf(n)/pageSize);
     render();$('side').scrollTop=0;window.scrollTo(0,0);return;
    }
    case 'prevPage':return changePage(-1);
    case 'nextPage':return changePage(1);
    case 'tilt':C.mode='cut';C.B=Math.min(16,Math.max(1,C.k+C.v));C.eps=0;renderConic();$('side').scrollTop=0;return;
    case 'swap':return pickCell(C.v,C.k);
    case 'example':C.eps=-2;C.B=4;return pickCell(3,5);
    case 'pivot':C.B=4;return pickCell(2,2,listByX.get('17'));
  }
 }
 if(id==='binary'||id==='axis'){
   S.binary=id==='binary';S.spin=false;render(true);return;
 }
 if(['spin','hull','gaps','labels','bridges'].includes(id)){
   S[id]=!S[id];if(id==='gaps'&&!S.gaps)S.gap=null;return render();
 }
 if(['tree','sites','cumulative','blocks'].includes(id)){S.tree=id==='tree';S.blocks=id==='blocks';S.binary=false;S.cumulative=id==='cumulative'||S.blocks;S.layer=null;S.section=sectionFor(S.selected);S.spin=false;S.gap=null;render(true);return}
 if(id==='grid'||id==='cut'){C.mode=id;renderConic();$('side').scrollTop=0;return}
 if(id==='space'||id==='flat'){C.space=id==='space';return renderConic()}
 if(id==='region'){C.region=!C.region;return renderConic()}
 if(id==='reflect'){if(C.mode==='grid')C.mirror=!C.mirror;else C.reflectCut=!C.reflectCut;return renderConic()}
 if(id==='slicePrev'||id==='sliceNext')return chooseSection(S.section+(id==='slicePrev'?-1:1));
 if(id==='close')return $('guide').close();
 if(id==='info')return guide(S.mode==='conic'?1:0);
 if(id==='expand')return toggleFull();
 const cam=S.mode==='conic'?cone:poly;
 if(id==='plus'||id==='minus')cam.zoom(id==='plus'?1.25:.8);
 if(id==='reset')cam.reset();
});
document.addEventListener('input',e=>{
 const el=e.target;
 if(el.id==='eps'||el.id==='intercept'){
  if(el.id==='eps')C.eps=+el.value;else C.B=+el.value;
  renderConic();
 }
});
document.addEventListener('change',e=>{
 const el=e.target;
 if(S.mode==='launch'&&launchChange(el))return;
 switch(el.id){
   case 'scope':S.scope=el.value;panelPoly();break;
   case 'layerSelect':highlight(el.value);break;
   case 'slice':chooseSection(+el.value);break;
   case 'mod':S.mod=+el.value;render();break;
   case 'cx':case 'cv':setNumber(el,el.value);break;
 }
});
for(const id of ['cx','cv'])$(id).addEventListener('keydown',e=>{if(e.key==='Enter')e.target.blur()});
$('guide').addEventListener('click',e=>{
 const q=$('guide').getBoundingClientRect();
 if(e.target===$('guide')&&(e.clientX<q.left||e.clientX>q.right||e.clientY<q.top||e.clientY>q.bottom))$('guide').close()
});
function guide(i){
 const g=$('guide');document.querySelectorAll('[data-guide]').forEach(x=>x.setAttribute('aria-pressed',String(+x.dataset.guide===i)));
 $('article').innerHTML=guidePages[i];
 if(!g.open)g.showModal();g.scrollTop=0;
}


const guidePages=[
 `<h3>Orthogonal launches</h3>
 <p>The reduced path begins with V. Count the X moves after each V as <i>h</i><sub>1</sub>, <i>h</i><sub>2</sub>, … . The height is their sum. Each V writes one plus the preceding count on a new horizontal axis. Unused axes stay at zero. The first V writes 1 because the initial C loop is removed.</p>
 <p>The small entrance segment distinguishes the root from the first vertical run. V₂ goes along the violet axis. V₃ goes along the perpendicular mint axis. A projected angle changes with the camera. The two axes in space stay perpendicular. Double-click and drag, or drag with two fingers, to orbit. Pinch to zoom. Shift-drag to pan.</p>
 <p>For example, 1 → 5 → 3 → 13 → 17 → 11 → 45 has run lengths (1, 2, 0). Its horizontal address is (1, 2, 3) and its height is 3. Dashed lines link consecutive runs within the same diagonal. Crossed rings mark missing lattice sites inside a diagonal’s convex hull. Select one to see which multiple of 3 blocked it.</p>
 <h3>Reading the sections</h3>
 <p>At 4 V the two points of D₁ each start a new three-V section. At 5 V the six points of D₂ do the same, grouped by their ancestors 5 and 3. Select a family under the diagram to isolate the four-dimensional part at 5 or 3. Panels are translated and fitted independently for readability. Each uses local X height above its fixed root, with the full height in the inspector. Earlier endpoints appear once above the panels.</p>
 <p>Choose 3ⁿ V to change the ceiling through 1, 3, 9, 27, 81 and 243. Each block of three times the length is a composition of three smaller blocks. Every V still permits a legal X run of any available length, including zero. In the complete 3 and 9 views, V₂–V₃ share a horizontal axis and V₄–V₉ share a second axis. Each launch is ranked by its parent within a band for that V number. The three consecutive blocks 1–3, 4–6 and 7–9 contain 26, 570 and 15,461 endpoints. The root adds one. Select a root at 9 to recover the individual directions for its last three V actions.</p>
 <p>At 27 V and above, the display enumerates one complete final three-V section. Pick any earlier V and set its X count to change the root. Later prefix counts return to zero because their permitted lengths depend on the new root. Counts refer to that section only.</p>
 <h3>Explorer · One V opens one coordinate</h3>
 <p>Start at the odd integer 1. Delete the loop C(1) = 1. Read words from left to right. V always sends <i>x</i> to 4<i>x</i> + 1. Each X means the one A or C move allowed by the current residue.</p>
 <table><thead><tr><th>Phase</th><th>Residue mod 3</th><th>Next X</th></tr></thead><tbody>
 <tr><td>${tag('A')}</td><td>−1</td><td>(2<i>x</i> − 1) / 3</td></tr>
 <tr><td>${tag('B')}</td><td>0</td><td>Blocked</td></tr>
 <tr><td>${tag('C')}</td><td>+1</td><td>(4<i>x</i> − 1) / 3</td></tr></tbody></table>
 <h3>Read the diagonals</h3>
 <p>Each diagonal gathers every reduced word with exactly the same number of Vs. The largest diagonal index is the current V ceiling. Earlier diagonals stay in the picture.</p>
 ${equation('D<sub>j</sub> = { w ∣ #V(w) = j }<br>M<sub>v</sub> = D₀ ⊔ D₁ ⊔ ··· ⊔ D<sub>v</sub>')}
 <p><strong>V → X ↑</strong> draws a V step horizontally to a new column. Each consecutive A or C action then moves vertically upward in that column. The horizontal level of a word is its order after adding enough trailing Vs to reach the ceiling. Spacing leaves room for descendants. Only the direction of an edge encodes its letter.</p>
 <p>Read the columns from left to right and each column from bottom to top. At two Vs the diagonal starts with 21, crosses to 13, then climbs through 17, 11, 7 and 9. The dashed link between 21 and 13 marks the change of column. It spends no letter. The solid links represent legal steps.</p>
 <p>Select any diagonal below the plot. The arrows in the inspector now move between its members. Choose <strong>All</strong> to restore every diagonal at full brightness. The connecting line button toggles the dashed guides.</p>
 <h3>Binary height</h3>
 <p>The small chart in the inspector groups the endpoints by digit length, with the smallest values first. Dense rows show counts. Select the chart or <strong>Binary height</strong> to expand it and see the connections. Each band is one bit high. The selected band is shaded. For example, 17, 21 and 25 are all in the five-bit band. In the action view, mint rings mark other visible numbers of the same length. At small scales, zoom in for the individual labels and rings. A label of 5b means five binary digits.</p>
 ${equation('ℓ(x) = ⌊log₂ x⌋ + 1<br>2<sup>ℓ − 1</sup> ≤ x &lt; 2<sup>ℓ</sup>')}
 <p>V writes 01 on the right of the binary number and always adds two bits. That is why a V edge rises by two rows in this view. The same words, diagonals and selection pass between the two layouts. In the height view, horizontal spacing separates labels within each diagonal.</p>
 <h3>Rotate the diagonals</h3>
 <p>In the action view, depth measures binary length. In the binary view, depth measures the position in the highest diagonal after adding the unused Vs. Horizontal spacing is adjusted in each drawing to separate the labels.</p>
 <p>With 25 selected, rotate the drawing. The mint plane passes through 17, 19, 21, 23, 25 and 29 at a budget of three Vs. All six have five bits. Double-click to return to the front.</p>
 <h3>3D blocks · keep every endpoint</h3>
 <p>Each V begins a block. Count that V and the consecutive X letters that follow it. The length of an active block is 1 + <i>h</i>, where <i>h</i> counts only X. A zero marks an unused block. The numbers in the inspector are in chronological order.</p>
 ${equation('M₀ ⊂ M₁ ⊂ M₂ ⊂ M₃ ⊂ ···')}
 <p>The coordinates of a shorter word keep their values at every larger budget. All the older endpoints lie on the face where the newest coordinate is zero. At budget 3 the first segment is visible in gold.</p>
 <table><thead><tr><th>Word</th><th>Endpoint</th><th>Block lengths</th></tr></thead><tbody>
 ${['','V','VA','VV','VAV','VVV','VAVV'].map(w=>{const n=ACV.get(w);return `<tr><td>${w||'Root'}</td><td>${dot(n.phase)} ${n.x}</td><td class="mono">${tuple(blockAddress(n,3))}</td></tr>`}).join('')}</tbody></table>
 <p>Dashed edges spend a V. Solid edges take an X. Select <strong>Emphasize</strong> to trace an embedded polytope. The later endpoints fade and the selected subpolytope comes into focus. <strong>All</strong> restores the full view.</p>
 <p>In 3D blocks, the first three block directions are perpendicular, with spacing adjusted for readability. From dimension 4 on, each further axis has a fixed 3D direction. The outlines show the silhouettes of the projected hulls. Rotating or zooming separates nearby labels. Intersections between projected lines have no arithmetic meaning.</p>
 <h3>Sites · merge trailing Vs</h3>
 ${equation('V X<sup>h₁</sup> V X<sup>h₂</sup> ··· V X<sup>hᵥ</sup> &nbsp;↦&nbsp; (h₁, h₂, …, hᵥ)')}
 <p>Count consecutive X steps after each V, allowing zero. With <i>v</i> V steps, every site carries the endpoint at exactly that budget. Ending a word sooner and padding the unused coordinates with zeros gives the same site. The inspector retains every such label. For instance, 1, 5, 21 and 85 share the origin at budget 3.</p>
 <p><strong>Full tree</strong> separates the labels again. Each node is one endpoint. A dashed edge spends one V. In <strong>Sites</strong>, those edges contract and the previous polytope occupies the face with last coordinate zero.</p>
 <h3>What is inside the hull?</h3>
 <p>In Sites the first shapes are a point, a segment, a right triangle and a triangular prism with an inclined roof. For budget 3 the roof over (a, b) has height 2 + a + b/4. The hull contains 24 lattice points. Six are forbidden because 69 and 45 already block X. Click a crossed ring to see the obstruction.</p>
 <p>At budgets 4 through 9 the prefix selector fixes the early coordinates. The display takes the convex hull of legal sites in the last three coordinates of that section. Axis lengths are adjusted to separate columns. The arithmetic uses the integer coordinates in the inspector.</p>
 <table><thead><tr><th>V</th><th>Sites</th><th>Endpoints ≤ V</th><th>Max X</th></tr></thead><tbody>${ACV.rows.map((r,v)=>`<tr><td>${v}</td><td>${nf(r.length)}</td><td>${nf(ACV.capped(v).length)}</td><td>${limits[v]}</td></tr>`).join('')}</tbody></table>
 <p>All runs shown here were followed to their first B. These are computed maxima for the displayed budgets. No horizontal cutoff is imposed.</p>
 <h3>Move through the drawing</h3>
 <p>Drag to rotate. On a trackpad, use two fingers, or double-click and hold the second click while dragging. On a mouse, either button works. Hold Shift while dragging to pan the polytope. The tree stays flat and pans on drag.</p>
 <p>Pinch or turn the mouse wheel to zoom. You can also hold Option while scrolling. Double-click without dragging to fit the drawing. The curved arrow restores the starting view. The orbit button rotates continuously until you stop it or drag.</p>
 <p>Click a sphere to inspect its word. The arrow keys step between words. Hold Shift with an arrow key to rotate, or press Home to reset. The target button centers the selected endpoint.</p>
 <p class="note">Primorial Theory · Chapter 9 · Theorem 12 and Proposition 6</p>`,
 `<h3>One word, two budgets</h3>
 <p>Keep both counts before merging sites. Write <i>k</i> for the number of X letters and <i>v</i> for the number of V letters. Each pair can carry several words. Let the length of a word be the distance from the origin, and its excess of X over V be the first coordinate.</p>
 ${equation('<math><mi>T</mi><mo>=</mo><mi>k</mi><mo>+</mo><mi>v</mi><mo>,</mo><mspace width=".55em"/><mi>D</mi><mo>=</mo><mi>k</mi><mo>−</mo><mi>v</mi><mo>,</mo><mspace width=".55em"/><mi>Y</mi><mo>=</mo><mn>2</mn><msqrt><mi>k</mi><mi>v</mi></msqrt></math>')}
 ${equation('T² = D² + Y² &nbsp; &nbsp; T ≥ 0')}
 <p>This follows by subtracting the two squares. The surface is a cone. We count words on its half with Y ≥ 0. Reflecting across Y = 0 completes the geometry. The inverse formulas are <span class="mathline">k = (T + D)/2</span> and <span class="mathline">v = (T − D)/2</span>.</p>
 <h3>The same focus and a right angle</h3>
 <p>Fix <i>k</i> = K or <i>v</i> = L. The planes T + D = 2K and T − D = 2L project to the two families below for positive budgets.</p>
 ${equation('<span style="color:var(--blue)">Pascal &nbsp; Y² = 4K(K − D)</span><br><span style="color:var(--green)">Muhammad &nbsp; Y² = 4L(L + D)</span>')}
 <p>The origin is the common focus. Their normals (4K, 2Y) and (−4L, 2Y) have dot product −16KL + 4Y², which vanishes at the crossing. This right angle is measured in the plane. A positive ceiling changes the corresponding equality to ≤. Zero gives a ray.</p>
 <p>Each integer pair with <i>v</i> ≥ <i>k</i> has a witness. Take V before the first X. After that, each blocked X needs just one V to become legal. Spend the surplus V letters at the end. The other half contains both occupied and empty crossings.</p>
 <p>For 1 ≤ <i>k</i> ≤ <i>v</i>, the first VA reaches 3. After that, at most two V steps buy either specified direction, A or C. Spend an extra V allowance on each of the next <i>m</i> directions. Their choices give distinct words, padded at the end if necessary.</p>
 ${equation('m = min(k − 1, v − k) &nbsp; &nbsp; |W<sub>k,v</sub>| ≥ 2<sup>m</sup>')}
 <h3>Tilt a plane through the cone</h3>
 ${equation('(1 − ε)k + (1 + ε)v = T − εD = B')}
 <p>For B &gt; 0 substitute T = B + εD into the cone equation. The projected conic has eccentricity |ε|. Keep the branch with B + εD ≥ 0.</p>
 ${equation('(1 − ε²)D² − 2BεD + Y² = B²')}
 <table><thead><tr><th>Tilt</th><th>Section</th></tr></thead><tbody><tr><td>ε = 0</td><td>Circle of radius B</td></tr><tr><td>0 &lt; |ε| &lt; 1</td><td>Ellipse</td></tr><tr><td>ε = −1</td><td>Pascal parabola · k = B/2</td></tr><tr><td>ε = +1</td><td>Muhammad parabola · v = B/2</td></tr><tr><td>|ε| &gt; 1</td><td>One branch of a hyperbola</td></tr></tbody></table>
 <p>At ε = −2 and B = 4 the hyperbola is 3<i>k</i> − <i>v</i> = 4. For every integer <i>k</i> ≥ 3 we have <i>v</i> ≥ 2<i>k</i> − 1, so at least 2<sup>k − 1</sup> words occur at that point. The first example (3, 5) has ${actual(3,5).length} words.</p><h3>Why 17 stays put</h3>
 <div class="word">${ops('VAVC')}</div>
 <p>1 → 5 → 3 → 13 → 17. Here <i>k</i> = <i>v</i> = 2, so D = 0 and T = Y = 4. Every tilt at B = 4 passes through that point. Choose <strong>Through 17</strong> in Mixed cut and sweep the tilt.</p>
 <p class="note">Primorial Theory · Chapter 9 · Theorem 13 and Corollary 4</p>`,
 `<h3>Weigh the endpoints</h3>
 <p>Every positive odd endpoint <i>x</i> receives one weight. Its final residue decides which color receives that weight.</p>
 ${equation('<math><mi>w</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><msup><mrow><mo>(</mo><mn>3</mn><mi>x</mi><mo>+</mo><mn>1</mn><mo>)</mo></mrow><mrow><mo>−</mo><mfrac><mn>9</mn><mn>8</mn></mfrac></mrow></msup></math>')}
 <p><strong>Up to V</strong> includes every endpoint through the chosen ceiling. <strong>Exactly V</strong> uses the full-budget labels. Both cover every prefix, including those outside the displayed section. The counts in the bar legend are unweighted.</p>
 <p><strong>Outside cap</strong> subtracts the finite ceiling from all positive odd integers. For A, B and C respectively, sum the weights (18<i>j</i> + <i>b</i>)<sup>−9/8</sup> over <i>j</i> ≥ 0 with <i>b</i> equal to 16, 10 and 4. The tails are evaluated numerically by Euler–Maclaurin. This comparison makes no assumption that every odd integer is reachable.</p>
 <h3>How far are the colors from equal?</h3>
 <p>Divide each color mass by the total to obtain its share <i>p</i>. The deviation is the root mean square distance of the three shares from one third.</p>
 ${equation('<math><mi>σ</mi><mo>=</mo><msqrt><mfrac><mn>1</mn><mn>3</mn></mfrac><munder><mo>∑</mo><mrow><mi>i</mi><mo>∈</mo><mo>{</mo><mi>A</mi><mo>,</mo><mi>B</mi><mo>,</mo><mi>C</mi><mo>}</mo></mrow></munder><msup><mrow><mo>(</mo><msub><mi>p</mi><mi>i</mi></msub><mo>−</mo><mfrac><mn>1</mn><mn>3</mn></mfrac><mo>)</mo></mrow><mn>2</mn></msup></msqrt></math>')}
 <p>Endpoint arithmetic is exact. Masses and displayed percentages are floating-point approximations. Changing the residue palette changes the scene while the bar continues to measure A, B and C.</p>`
];
$('info').setAttribute('aria-label','Open field guide');
$('budgets').innerHTML=ACV.rows.map((_,i)=>`<button data-budget="${i}" aria-label="V budget ${i}">${i}</button>`).join('');
render(true);
if(typeof ResizeObserver==='function'){
 const observer=new ResizeObserver(()=>{if(!redraw)redraw=requestAnimationFrame(()=>{redraw=0;drawActive()})});
 observer.observe($('viewport'));
}
window.addEventListener('resize',drawActive);
