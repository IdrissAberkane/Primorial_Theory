/* The launch view keeps its own selection and camera preferences. */
const subDigits=n=>String(n).replace(/\d/g,d=>'₀₁₂₃₄₅₆₇₈₉'[d]);
const superDigits=n=>String(n).replace(/\d/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
const rowName=n=>'D'+subDigits(n);
function launchTip(hit){
 const n=hit.node;
 if(!n)return 'Blocked X at '+launchDraw.short(hit.gap.stopped.x,15)+' · V'+subDigits(hit.gap.stopped.step);
 return `${tag(n.phase)} <strong>${launchDraw.short(n.x,22)}</strong> · ${n.bits} bit${n.bits===1?'':'s'} · ${n.k} X · ${n.v} V<br><span class="mono">${compress(n.word)||'Root'}</span>`;
}
function launchCap(v,power=L.power){
 const deep=v>9,section=deep?powerSection.build(v):null;
 Object.assign(L,{v,power,part:-1,family:-1,layer:null,gap:null,range:null,cursor:0,spin:false,section});
 if(deep)L.selected=section.root;
 else if(!ACV.get(L.selected.word)||L.selected.v>v){
   let a=L.selected;while(a&&a.v>v)a=a.parent;
   L.selected=ACV.get(a?.word||'')||ACV.get('');
 }else L.selected=ACV.get(L.selected.word);
 render(true);$('side').scrollTop=0;
}
function launchPart(i,family=-1){
 Object.assign(L,{part:i,family,layer:null,range:null,gap:null,spin:false});
 render(true);$('side').scrollTop=0;
}
function launchLayer(j){
 L.layer=j==='all'?null:+j;L.range=null;L.gap=null;
 if(L.layer!==null&&L.selected.v!==L.layer)L.selected=launchModel.nodes.find(n=>n.v===L.layer);
 render();
}
function launchPick(o){
 L.gap=o.gap||null;
 if(o.node){
   L.selected=o.node;
   if(launchDraw.muted(L,o.node)){L.layer=null;L.range=null}
 }
 renderLaunch(false);$('side').scrollTop=0;
}
function launchStep(d){
 const row=launchModel.nodes.filter(n=>!launchDraw.muted(L,n));
 if(!row.length)return;
 const i=row.indexOf(L.selected);
 launchPick({node:row[(i+d+row.length)%row.length]});
}
function launchPrefixEditor(){
 const s=L.section,c=s.choices[L.cursor];
 return `<section class="panel prefixEditor">
 <div class="between"><div class="micro">Prefix · ${s.limit} fixed V</div><button data-la="clear">Reset</button></div>
 <div class="editPair"><label>V position<select id="prefixAt">${s.choices.map((a,i)=>`<option value="${i}"${i===L.cursor?' selected':''}>V${subDigits(i+1)} · ${a.run} X</option>`).join('')}</select></label>
 <label>X after V<select id="prefixRun">${c.values.map((x,i)=>`<option value="${i}"${i===c.run?' selected':''}>${i} X · ${launchDraw.short(x)}</option>`).join('')}</select></label></div>
 <div class="between"><button data-la="back" ${L.cursor===0?'disabled':''}>‹ Previous</button><button data-la="forward" ${L.cursor===s.limit-1?'disabled':''}>Next ›</button></div>
 <p class="note">Editing a run resets later prefix runs to zero. The last three V steps retain every legal X choice.</p>
 <div class="sectionLabel">Fixed word</div><div class="mono longVal">${compress(s.root.word)}</div><p role="status" id="prefixError"></p>
 </section>`;
}
function launchInspector(m){
 const n=L.selected,t=n.x%BigInt(L.mod),r=t>BigInt((L.mod-1)/2)?t-BigInt(L.mod):t;
 const chain=[];
 for(let a=n;a&&m.loc.has(a);a=a.parent)chain.push(a);
 const addr=launchAddress(n,L.v).slice(0,-1),compact=m.deep?addr.slice(-3):addr;
 const coord=compact.map((u,j)=>`<span class="slot ${j===compact.length-1&&u?'last':''}"><small>u${subDigits(j+1+addr.length-compact.length)}</small><b>${u||'·'}</b></span>`).join('');
 const p=n.phase,rule=n.x===1n?'The initial C loop is folded into 1. V opens the first column at 5.':p==='B'?'This multiple of 3 blocks X. V can open a new column.':`Next X &nbsp; ${p}(${launchDraw.short(n.x,11)}) = ${launchDraw.short(((p==='A'?2n:4n)*n.x-1n)/3n,11)}`;
 const trace=chain.reverse().map(a=>`<button data-node="${m.loc.get(a)}" aria-pressed="${a===n}" title="${a.x}">${dot(a.phase)}${launchDraw.short(a.x,6)}</button>`).join('<span class="small">→</span>');
 const full=m.deep?`<details><summary>Full integer and coordinates</summary><div class="mono longVal">${n.x}</div><div class="sectionLabel">Horizontal coordinates</div><div class="mono longVal">${tuple(addr)}</div><div class="sectionLabel">Binary</div><div class="mono longVal">${n.x.toString(2)}</div></details>`:'';
 const grouped=m.grouped?pair('Launch ranks',tuple(launches.ranks(n).slice(0,L.v===3?1:2))):'';
 return `<section class="panel">
 <div class="between"><div class="micro">Selected endpoint</div>${nav('prev','next')}</div>
 <div class="readout"><span class="ball" style="--dot:${colors[p]}"></span><span class="num ${n.x>999999n?'wideNum':''}">${launchDraw.short(n.x,9)}</span>${tag(p)}<button class="icon" data-act="focus" title="Center selected endpoint" aria-label="Center selected endpoint" style="margin-left:auto">${ico('focus')}</button></div>
 <p class="narrow">${rule}</p>
 <div class="sectionLabel">${m.deep?'Last three coordinates':'Horizontal address'} · X height</div>
 <div class="slots">${coord}<span class="slot sum"><small>Y</small><b>${n.k}</b></span></div>
 <div class="pairs">${pair('Diagonal',rowName(n.v)+' · '+n.v+' V')+pair('Binary length',n.bits+' bit'+(n.bits===1?'':'s'))+(!m.deep?pair('Binary value',n.x.toString(2)+'<sub>2</sub>'):'')+pair('Balanced mod '+L.mod,(r>0n?'+':'')+String(r).replace('-','−'))+grouped}</div>
 ${full}
 <div class="sectionLabel">Legal word from 1</div>
 ${m.deep?`<div class="mono longVal">${compress(n.word)}</div>`:`<div class="word">${ops(n.word)}</div>`}
 <div class="siteStack launchTrace">${trace}</div>
 ${m.v===9&&m.part===-1&&n.v>=6?`<button class="linkButton" data-part="${launches.partFor(n,9)}">Open this three-V section ${ico('right')}</button>`:''}
 ${m.deep||m.v<=3?'':`<button class="linkButton" data-la="cell">Pascal × Muhammad · (${n.k}, ${n.v}) ${ico('right')}</button>`}
 </section>`;
}
function launchGap(m){
 const g=L.gap,a=g.stopped;
 return `<section class="panel"><div class="between"><div class="micro">Forbidden site · ${rowName(g.v)}</div><button data-la="dismiss">Return</button></div>
 <h3 class="obstruction">X stops at ${launchDraw.short(a.x,14)}</h3>
 <p>After V${subDigits(a.step)}, the proposed run needs ${a.asked} X. Only ${a.done} can be taken. The value reached is divisible by 3.</p>
 <div class="sectionLabel">Requested X runs</div><div class="mono longVal">${tuple(g.h)}</div>
 <div class="sectionLabel">Blocking integer</div><div class="mono longVal">${a.x}</div>
 </section>`;
}
function launchReading(m){
 const notes=[
 'The zero budget leaves a single integer. The entire initial C loop has the same label, 1.',
 'The entrance V takes 1 to 5. Then A takes 5 to 3. The vertical segment stops there.',
 'V₂ starts two columns. The launch from 5 travels one unit to 21. From 3 it travels two units to 13. The upper endpoint is 9.',
 'V₂ follows the violet axis. V₃ turns through 90° onto the mint axis. Its distance is one plus the X count since V₂. The six columns on D₃ start at 85, 53, 69, 45, 29 and 37.',
 'Freeze the first X run. Its two possible lengths, 0 and 1, give the sections at 5 and 3. Their final diagonals contribute 8 + 33 = 41 endpoints.',
 'Fix two X runs to get six sections. The section at 21 descends from 5. The other five descend from 3. Their two families contribute 23 + 107 = 130 endpoints on D₅.'
 ];
 let title='Reading the axes',note=notes[m.v];
 if(m.source){
   title='4-tope at '+m.source.x;
   note='The first run has length '+m.family+'. Fixing the second run gives '+(m.family?'five sections at 13, 17, 11, 7 and 9.':'one section at 21.')+' Each shows the last three launches.';
 }else if(m.deep){
   title='One complete section';
   note='The first '+(m.v-3)+' V choices fix the root. The diagram shows all continuations up to three further V actions. The full D₂₇ alone has at least 36,280,797,709 endpoints.';
 }else if(m.grouped){
   title='Ternary scale';
   note='Each group keeps the rank of the latest launch. Violet covers V₂ and V₃.'+(m.v===9?' Mint covers V₄ through V₉. Pick a root to inspect its last three V steps.':'')+' X can occur after every V.';
 }else if(m.part!==-1){
   title='Section at '+m.panels[0].root.x;
   note='The prefix '+compress(m.panels[0].root.word)+' fixes the entrance. The two free horizontal axes are V'+subDigits(m.v-1)+' and V'+subDigits(m.v)+'. The vertical coordinate counts X above this root.';
 }
 return `<section class="panel"><h3>${title}</h3><p>${note}</p>${m.skipped?'<p>Large hulls are omitted. Every marked endpoint is shown.</p>':''}<button class="linkButton" data-act="about">Open field guide ${ico('right')}</button></section>`;
}
function launchBar(m){
 const v=m.v;
 if(m.deep)return `<span class="prefixTag">V${subDigits(v-3)} → V${subDigits(v)} · ${launchDraw.short(m.section.root.x,8)}</span><button data-la="edit">Edit prefix</button>`;
 if(v<=3)return `<div class="seg"><button data-la="face" aria-pressed="true">X height</button><button data-la="bits">Binary height</button></div><span class="orbitHint">Drag to orbit · Shift-drag to pan</span>`;
 const roots=launches.roots(v);
 const q=`<select aria-label="Select section root" id="partChoice"><option value="-1">All · ${roots.length} sections</option>${roots.map((n,i)=>`<option value="${i}"${i===L.part?' selected':''}>${i+1} · Root ${n.x}</option>`).join('')}</select>`;
 const opt=(i,x)=>`<button data-part="${i}" aria-pressed="${i===L.part}">${x}</button>`;
 return `<span class="orbitHint">Section root</span>`+(v===9?q+`<div class="navpair"><button data-part="${L.part-1}" ${L.part<0?'disabled':''} aria-label="Previous section">‹</button><button data-part="${L.part+1}" ${L.part===roots.length-1?'disabled':''} aria-label="Next section">›</button></div>`:
 `<div class="seg rootPills">${opt(-1,'All')+roots.map((n,i)=>opt(i,n.x)).join('')}</div><div class="rootList">${q}</div>`);
}
function renderLaunch(reset=false){
 const v=L.v,m=launchModel=launches.model(L);
 const {nodes,top,part,deep,grouped}=m;
 const local=deep||part!==-1;
 if(!m.loc.has(L.selected))L.selected=m.panels[0].root;
 const levels=Array.from({length:v-m.start+1},(_,i)=>m.start+i);
 const title=['0-tope · Root','1-tope · X segment','2-tope · Triangle','3-tope · Triangular prism','4-tope · Two sections','5-tope · Six sections'];
 $('stageTitle').textContent=m.source?'4-tope at '+m.source.x:local?'Section at '+launchDraw.short(m.panels[0].root.x,13):L.power?'Ternary level '+Math.round(Math.log(v)/Math.log(3))+' · '+v+' V':title[v];
 $('overline').textContent=(m.source?'5-tope · One family':local?'Three-V section':grouped?'Cumulative · Ranked launches':'Cumulative · Orthogonal')+'  /  V ≤ '+v;
 const j=L.layer??v,nb=j===v?top.length:nodes.filter(n=>n.v===j).length;
 $('caption').innerHTML=`<b style="color:#ffd08a">${rowName(j)}</b> · exactly ${j} V · <b>${nf(nb)}</b> endpoint${nb===1?'':'s'} · <b>${nf(nodes.length)}</b> ${m.source?'in family':local?'in section':'total'}`;
 $('capTitle').textContent=L.power?'V ceiling · 3'+superDigits(Math.round(Math.log(v)/Math.log(3))):'V ceiling';
 seg('powers',L.power);seg('linear',!L.power);
 $('caps').innerHTML=(L.power?[1,3,9,27,81,243]:[0,1,2,3,4,5]).map(i=>`<button data-cap="${i}" aria-pressed="${v===i}">${i}</button>`).join('');
 $('launchMod').value=L.mod;
 $('axisRow').hidden=false;$('launchBar').innerHTML=launchBar(m);
 $('sliceBox').hidden=true;$('zoomers').hidden=false;
 $('front').setAttribute('aria-label','Orthogonal launches. Drag to orbit. Shift-drag to pan. Arrows select endpoints. Plus or minus zooms. Home restores the view.');
 $('layerBox').hidden=!v;$('layerLabel').textContent='Diagonal';
 $('layerSelect').setAttribute('aria-label','Highlight one V diagonal');
 const key=L.range?'block':L.layer===null?'all':String(L.layer),keys=['all',...levels.map(String)];
 $('layerButtons').innerHTML=keys.map(z=>`<button data-row="${z}" aria-pressed="${z===key}">${z==='all'?'All':rowName(z)}</button>`).join('');
 $('layerSelect').innerHTML=keys.map(z=>`<option value="${z}">${z==='all'?'All':rowName(z)}</option>`).join('');
 if(L.range)$('layerSelect').innerHTML+=`<option value="block" disabled>${L.range.join('–')} V</option>`;
 $('layerSelect').value=key;
 const bandCount=L.range?nodes.filter(n=>!launchDraw.muted(L,n)).length:0;
 if(L.range)$('caption').innerHTML=`<b style="color:#ffd08a">${L.range.join('–')} V</b> · <b>${nf(bandCount)}</b> endpoints · <b>${nf(nodes.length)}</b> total`;
 $('layerTotal').textContent=key==='all'?'':nf(L.range?bandCount:nb)+' of '+nf(nodes.length);
 for(const id of ['spin','labels','hull','gaps','bridges'])seg(id,L[id]);
 $('spin').hidden=!v;$('hull').hidden=grouped||v<2;
 $('gaps').hidden=!m.holes.length;$('bridges').hidden=v<2;
 const axisName=(i,g)=>grouped?g:'V'+subDigits(i+m.panels[0].root.v);
 $('legend').innerHTML=(L.mod===3?phases.map(p=>`<span>${dot(p)}${p}</span>`).join(''):`<span>−${(L.mod-1)/2} <i class="scale"></i> +${(L.mod-1)/2}</span>`)
  +(v?'<span class="axisKey" style="--ink:#deefff">X</span>':'')
  +(v>=2?`<span class="axisKey" style="--ink:#b09af8">${axisName(2,'V₂–₃')}</span>`:'')
  +(v>=3&&(!grouped||v>3)?`<span class="axisKey" style="--ink:#74dfd0">${axisName(3,'V₄–₉')}</span>`:'')
  +(L.gaps&&m.holes.length?'<span><i class="hole">⊗</i> Blocked</span>':'');
 $('hint').textContent=v?'Two-finger drag to orbit · Pinch to zoom':'Pinch to zoom';
 $('lower').innerHTML=metric('V ceiling',v)+metric(m.source?'In family':local?'In section':'Cumulative',nf(nodes.length))+metric(rowName(v),nf(top.length))+metric('Max X',Math.max(...nodes.map(n=>n.k)))+
   (deep?`<button class="action" data-la="edit">Edit prefix ${ico('arrow')}</button>`:v<=3?`<button class="action" data-la="cell">View intersection ${ico('arrow')}</button>`:`<button class="action" data-la="bits">Binary height ${ico('arrow')}</button>`);
 $('familyRow').hidden=v!==5&&!(v===9&&grouped);
 if(v===9&&grouped){
   $('familyRow').innerHTML=`<span class="micro">Block</span><div class="seg">${['All','1–3 V','4–6 V','7–9 V'].map((t,i)=>`<button data-band="${i}" aria-pressed="${i===0?!L.range:L.range?.[1]===3*i}">${t}</button>`).join('')}</div><span class="familyNote">Three consecutive V steps</span>`;
 }
 if(v===5){
   $('familyRow').innerHTML=`<span class="micro">4-tope</span><div class="seg">${['Both','5 · 23','3 · 107'].map((t,i)=>`<button data-family="${i-1}" aria-pressed="${part===-1&&m.family===i-1}">${t}</button>`).join('')}</div><span class="familyNote">Root · endpoints on D₅</span>`;
 }
 $('side').innerHTML=(deep?launchPrefixEditor():'')+(L.gap?launchGap(m):launchInspector(m))+launchReading(m);
 poly.show(m,L,L.selected,reset);
}
function launchEdit(i){
 L.cursor=i;renderLaunch();
}
function launchClick(b){
 const {id,dataset:d}=b;
 if(d.cap!==undefined)launchCap(+d.cap);
 else if(d.family!==undefined)launchPart(-1,+d.family);
 else if(d.part!==undefined)launchPart(+d.part);
 else if(d.band!==undefined){
   const b=+d.band;
   L.layer=null;L.gap=null;L.range=b?[b*3-2,b*3]:null;
   if(launchDraw.muted(L,L.selected))L.selected=ACV.rows[L.range[0]][0];
   render();
 }
 else if(d.row!==undefined)launchLayer(d.row);
 else if(d.node!==undefined)launchPick({node:launchModel.nodes[+d.node]});
 else if(id==='powers'||id==='linear'){
   const use=id==='powers';
   if(L.power!==use)launchCap(use?L.v<=1?1:L.v<=3?3:9:Math.min(L.v,5),use);
 }else if(['labels','hull','gaps','spin','bridges'].includes(id)){
   L[id]=!L[id];if(!L.gaps)L.gap=null;render();
 }else if(d.act==='prev'||d.act==='next')launchStep(d.act==='prev'?-1:1);
 else if(d.act==='focus'){L.spin=false;render();poly.focus()}
 else if(d.la==='bits'){
   S.v=L.v;S.binary=true;S.mod=L.mod;$('mod').value=L.mod;openPoly(L.selected);
 }else if(d.la==='cell'){
   const n=L.selected;
   S.mode='conic';C.mode='grid';C.space=false;C.k=n.k;C.v=n.v;wordFocus=n;
   C.page=Math.floor(actual(n.k,n.v).indexOf(n)/pageSize);render();$('side').scrollTop=0;window.scrollTo(0,0);
 }else if(d.la==='edit'){
   $('side').scrollTop=0;$('prefixAt').focus();
 }else if(d.la==='face')poly.reset();
 else if(d.la==='back'||d.la==='forward')launchEdit(L.cursor+(d.la==='back'?-1:1));
 else if(d.la==='clear')launchCap(L.v);
 else if(d.la==='dismiss'){L.gap=null;renderLaunch()}
 else return false;
 return true;
}
function launchChange(el){
 if(el.id==='layerSelect')launchLayer(el.value);
 else if(el.id==='partChoice')launchPart(+el.value);
 else if(el.id==='launchMod'){L.mod=+el.value;render()}
 else if(el.id==='prefixAt')launchEdit(+el.value);
 else if(el.id==='prefixRun'){
   try{
     const s=powerSection.setRun(L.section,L.cursor,+el.value);
     Object.assign(L,{section:s,selected:s.root,layer:null,gap:null,spin:false});render(true);
   }catch(e){if(!(e instanceof RangeError))throw e;el.value=L.section.h[L.cursor];$('prefixError').textContent=e.message}
 }else return false;
 return true;
}
