(()=>{
const $=id=>document.getElementById(id), E=PascalEngine, names=['Point','Line','Triangle','Tetrahedron','Pentatope'], plural=['points','lines','triangles','tetrahedra'];
const icon=n=>`<svg aria-hidden="true"><use href="#i-${n}"/></svg>`;
const num=x=>Number(x).toLocaleString('en-US'), pct=(x,d=3)=>(x*100).toFixed(d)+'%';
const state={dim:3,N:8,k:2,path:[''],selected:'VA',tab:'inspect',field:'abc',labels:true,guides:true,row:4,diag:'all',s:9/8};
const clamp=(x,l,h)=>Math.max(l,Math.min(h,Math.round(Number(x)||0)));
let wheel,section,pick,model,ambient;
const word=w=>(w.match(/V+|A|C/g)||[]).map(t=>t.length===1?t:`V<sup>${t.length}</sup>`).join(' ')||'1';
const seedName=o=>o===section.root&&o.n?'V-line':o.n===1?'V-line':names[o.n];
const formatV=t=>t===0?'':t===1?'V':`V<sup>${t}</sup>`;
const badge=o=>`<span class="mark ${o.type}"><i class="swatch"></i>${o.phase}</span>`;
const current=()=>state.path.at(-1);
const same=()=>pick===section.root;
const publicO=o=>({n:o.n,t:o.t,op:o.op,word:o.word,seed:String(o.y),phase:o.phase,residue:o.r,type:o.type,budget:o.N});
const gCycle=(c)=>`<div class="gridclip"><div class="gridwheel" style="grid-template-columns:auto repeat(${Math.min(c.q,9)},1fr)">
<span class="caption">Phase</span>${Array.from({length:Math.min(c.q,9)},(_,i)=>`<span class="chip ${Clock.abc(BigInt(i+1))}">${i+1}</span>`).join('')}
<span class="caption">Mod ${c.q}</span>${Array.from({length:Math.min(c.q,9)},(_,i)=>`<span>${c.residue(i+1)}</span>`).join('')}</div></div>`;
const layers=()=>section.items.length?section.items:[section.root];
const scene=makeScene($('canvas'),{
 describe:o=>`${o===section.root&&o.n?'V-line':names[o.n]} · Phase ${o.phase} · ${o.type} · Seed ${o.y}`,
 select:o=>select(o,true),open:o=>openChild(o||pick),move:d=>move(d),back:()=>back()
});
$('guideWheel').innerHTML=gCycle(Clock.wheel(2));
$('dimSteps').innerHTML=names.map((name,i)=>`<button data-dim="${i}" aria-label="${i} · ${name}" title="${i}-tope · ${name}">${icon(['dot','line','tri','tet','pent'][i])}${i}</button>`).join('');
$('precision').innerHTML=Array.from({length:12},(_,i)=>`<option value="${i+1}">k = ${i+1}</option>`).join('');
function resetTop(d=state.dim){
 state.dim=clamp(d,0,4);state.path=[''];state.selected=state.dim>=2?'VA':'';state.diag='all';
 state.tab='inspect';render();
}
function setBudget(n){
 state.N=clamp(n,0,48);
 while(state.path.length>1&&Clock.fromWord(current()).v>state.N)state.path.pop();
 render();
}
function setPrecision(k){state.k=clamp(k,1,12);render(false);}
function openChild(o){
 if(!o||o===section.root||o.n<1||!section.items.includes(o))return;
 state.path.push(o.word);state.selected=null;state.tab='inspect';render();
}
function back(i=state.path.length-2){
 if(i<0||i>=state.path.length-1)return;
 state.selected=state.path[i+1];state.path=state.path.slice(0,i+1);state.tab='inspect';render();
}
function select(o,reveal=false){
 if(!o)return;
 pick=o;state.selected=o.word;state.row=Math.max(...o.addr.runs);scene.select(o.word);
 if(reveal)state.tab='inspect';
 panel(!reveal);quick();
}
function move(d){
 const arr=layers();let j=arr.indexOf(pick);if(j<0)j=d>0?-1:0;select(arr[(j+d+arr.length)%arr.length],true);
}
function setTab(tab){state.tab=tab;panel(false);}
function render(reset=true){
 wheel=Clock.wheel(state.k);
 const addr=Clock.fromWord(current()), n=state.dim-state.path.length+1;
 section=Clock.section(addr,n,state.N-addr.v,wheel);
 pick=[section.root,...section.items].find(o=>o.word===state.selected)||section.items[0]||section.root;
 state.selected=pick.word;
 model=Clock.count(section.root.y,n,section.root.N);
 for(const b of $('dimSteps').children)b.setAttribute('aria-pressed',+b.dataset.dim===state.dim);
 $('precision').value=state.k;$('qLabel').innerHTML=`3<sup>${state.k}</sup> = ${num(wheel.q)}`;
 $('budget').value=state.N;$('budget').style.setProperty('--v',100*state.N/48+'%');$('budgetLabel').value=state.N;
 $('budget').disabled=state.dim===0;
 $('guidesLabel').hidden=!section.items.length;
 const r=section.root, deep=state.path.length>1;
 const crumbs=state.path.slice(0,-1).map((w,i)=>`<button data-up="${i}" title="Return to ${names[state.dim-i]}">${i===0?icon('back'):''}${state.dim-i}D</button>`).join(' / ');
 let desc=n<2?(n?'One V-closure':'Fixed root'):section.items.length===1?'1 embedded '+names[n-1].toLowerCase():section.items.length+' embedded '+plural[n-1];
 $('headline').innerHTML=`${deep?`<div class="crumb">${crumbs} <span> / ${n}D</span></div>`:`<div class="over">${n}-tope</div>`}<h2>${names[n]}</h2><p><strong class="${r.type}">Phase ${r.phase}</strong><span class="sep">·</span>${desc}${deep?`<span class="sep">·</span>${r.N} V left`:''}</p>`;
 $('key').innerHTML=state.field==='abc'?['C','A','B'].map((l,i)=>`<span class="${l}"><i class="swatch"></i><b>${l}</b> <span class="legendvalue">${[1,2,0][i]} mod 3</span></span>`).join(''):`<span>−${num((wheel.q-1)/2)}</span><span class="ramp"></span><span>+${num((wheel.q-1)/2)}</span><span>mod ${wheel.q}</span>`;
 scene.update(section,state,pick.word,reset);
 panel(!reset);quick();
}
function quick(){
 $('action').hidden=same();
 $('action').innerHTML=!same()?`<button class="primary" data-open>Open ${names[pick.n].toLowerCase()} ${icon('right')}</button>`:'';
}
function panel(keep=false){
 const panel=$('panels'),prev=panel.scrollTop;
 for(const t of document.querySelectorAll('[data-tab]')){
   const yes=t.dataset.tab===state.tab;
   t.setAttribute('aria-selected',yes);t.tabIndex=yes?0:-1;$(t.dataset.tab).hidden=!yes;
 }
 const body=$(state.tab),opened=keep?Array.from(body.querySelectorAll('details[open]')).map(x=>x.id):[];
 body.innerHTML=({inspect,cycle,pascal,mass})[state.tab]();
 opened.forEach(id=>{if(id&&$(id))$(id).open=true;});
 if(state.tab==='cycle')decode();
 if(state.tab==='pascal'&&state.row>7){const pt=body.querySelector('.pascals');pt.scrollTop=pt.scrollHeight;}
 panel.scrollTop=keep?prev:0;
 const row=body.querySelector('.listrow[aria-pressed=true]');
 if(row){const m=row.parentElement;if(row.offsetTop+row.offsetHeight>m.clientHeight||row.offsetTop<28)m.scrollTop=Math.max(0,row.offsetTop-m.clientHeight/2);}
}
function launchTable(){
 const r=section.root, lines=r.n===1;
 if(!r.n)return '';
 if(!lines&&!section.items.length)return '<p>No legal X-step is available within this budget.</p>';
 const head=lines?'V-steps':'Launch', sy=lines?'Value':'Seed';
 const rows=lines?section.rows:section.items;
 return `<div class="matrix"><div class="listrow head"><span>${head}</span><span>${sy}</span><span title="Modulo ${wheel.q}">${wheel.q>999?"Residue":"Mod "+wheel.q}</span><span>Phase</span></div>${rows.map((o,i)=>{
   const y=lines?o.x:o.y;
   return `<button class="listrow" ${lines?`data-wait="${i}"`:`data-id="${i}"`} aria-pressed="${lines?i===0:o===pick}" title="${lines?'V-step '+i:o.word} · ${y} · phase ${o.phase}"><span>${lines?i:formatV(o.t)+o.op}</span><span class="num" title="${y}">${y}</span><span class="num">${o.r}</span>${badge(o)}</button>`;
 }).join('')}</div>`;
}
function inspect(){
 const r=section.root, many=r.n>1,onlyLine=r.n===1,d=pick.n,addr=pick.addr;
 const title=many?'Embedded '+plural[r.n-1]:onlyLine?'Positions on the V-line':'Root point';
 const launch=same()?(r.n?`V-line starting at <strong>${r.y}</strong>`:'The fixed point has seed 1.'):
 `${pick.t?`${formatV(pick.t)}(${r.y}) = ${pick.pre} <span class="go">→</span> `:''}${pick.op}(${pick.pre}) = <strong>${pick.y}</strong>`;
 const detail=`<div class="between selectedtop"><h3>${seedName(pick)} <span class="dotsep">·</span><span class="phasenumber ${pick.type}">Phase ${pick.phase}</span></h3>
 ${many&&section.items.length>1?`<div class="jump"><button id="prev" title="Previous" aria-label="Previous object">${icon('prev')}</button><button id="next" title="Next" aria-label="Next object">${icon('next')}</button></div>`:''}</div>
 <div class="launch">${launch}</div>
 <div class="facts"><div><span>Residue mod ${wheel.q}</span><b>${pick.r}</b></div><div><span>Type</span><b class="${pick.type}">${pick.type}</b></div><div><span>V left</span><b>${r.n?pick.N:'—'}</b></div></div>
 ${same()?`<button class="subtle" data-showcycle>View V-cycle ${icon('right')}</button>`:`<button class="primary" id="inspectOpen" data-open>Open ${names[d].toLowerCase()} ${icon('right')}</button>`}`;
 return `<div class="between sectionhead"><h3>${title}</h3>${r.n?`<span class="counter">${onlyLine?section.rows.length:section.items.length}</span>`:''}</div>
 ${launchTable()}
 ${onlyLine?'<p class="small">Choose a position to inspect its exact value. The line keeps its initial phase.</p><div id="waitValue"></div>':''}
 <div class="${r.n?'block':''}" aria-live="polite">${detail}</div>
 <details id="addresses"><summary>Address and multiplier height</summary>
 <p>Address <b>${addr.word?word(addr.word):'Root 1'}</b> · ${addr.d} X · ${addr.v} V</p>
 <div class="formula"><i>h</i> = 2 × ${addr.v} − ${addr.aa} log<sub>2</sub>(3/2) + ${addr.cc} log<sub>2</sub>(4/3)<br>≈ ${pick.h.toFixed(7)} bits</div>
 <p>${num(model)} formal addresses in this ${r.n}-tope within budget. ${!same()?num(Clock.count(pick.y,d,pick.N))+' belong to the selected child.':''} The C(1) branch has its own address. Multiplier height is the base-two logarithm of the affine slope.</p>
 ${state.path.length>1?`<p>Parent seed ${r.y} · phase ${r.phase}. Launch words in the table start here.</p>`:''}</details>
 <details id="interference"><summary>Ternary interference and carries</summary>${interference(addr)}</details>
 ${many?`<p class="small">The launch gives the steps from this parent. The phase belongs to the resulting seed. B sites have no X-step.</p>`:''}`;
}
function interference(addr){
 const f=E.interference(addr,state.k);
 const formula=f.free.map(x=>` ${x.coeff<0n?'−':'+'} ${x.coeff<0n?-x.coeff:x.coeff}<i>t</i><sub>${x.j}</sub>`).join('');
 const chain=[1];let a=E.root();
 for(const op of addr.word){a=E.step(a,op);chain.push(wheel.label(E.lift(a)));}
 return `<p>Address <b>${addr.word?word(addr.word):'Root 1'}</b>. Each of the ${addr.d} X-divisions uses a root trit. At the root, <i>t</i><sub>1</sub> = 1 and every higher trit is zero.</p>
 <div class="formula"><i>w</i>(<i>x</i>) = (${addr.a}<i>x</i> ${addr.b<0n?'−':'+'} ${addr.b<0n?-addr.b:addr.b}) / 3<sup>${addr.d}</sup><br>
 ≡ ${f.constant}${formula}<br>≡ ${f.unsigned} (mod ${wheel.q})</div>
 <p>Phases along this address</p><div class="sequence">${chain.map(j=>`<span class="${Clock.abc(BigInt(j))}">${j}</span>`).join('')}</div>
 <p>Next trit orientation ${f.response>0?'+1':'−1'}. The ordinary residue in base 3 is <b>${f.digits.join('')}</b>.</p>
 <table class="exact"><tr><th>Term</th><th>Numerator</th></tr>${f.terms.map(t=>`<tr><td>${t.label.replace(/V\^(\d+)/g,'V<sup>$1</sup>').replace(/t(\d+)/g,'<i>t</i><sub>$1</sub>')}</td><td>${t.value}</td></tr>`).join('')}<tr><td>Sum</td><td>${f.sum}</td></tr><tr><td>Divide by ${f.den}</td><td>${f.quotient}</td></tr></table>
 <h4>Base-three carries</h4><table><tr><th>Place</th><th>Sum</th><th>In</th><th>Digit</th><th>Out</th></tr>
 ${f.ledger.map(v=>`<tr class="${v.consumed?'muted':''}"><td>${v.i}</td><td>${v.raw}</td><td>${v.carry}</td><td>${v.out}</td><td>${v.next}</td></tr>`).join('')}</table>`;
}

function cycle(){
 const rows=[];let y=1n;
 for(let t=0;t<Math.min(9,wheel.q);t++){
   rows.push(`<tr><td class="${Clock.abc(y)}">${t+1}</td><td>${y}</td><td>${y%wheel.m}</td><td class="${Clock.abc(y)}">${Clock.abc(y)}</td></tr>`);y=4n*y+1n;
 }
 return `<h3>Positions on the V-cycle</h3>
 <p>Start at 1. Each application of <i>V</i>(<i>x</i>) = 4<i>x</i> + 1 adds one to the phase. After ${num(wheel.q)}, the phase returns to 1.</p>
 <table><thead><tr><th>Phase</th><th>Value</th><th>Mod ${wheel.q}</th><th>Type</th></tr></thead><tbody>${rows.join('')}</tbody></table>
 <p class="small">${wheel.q>9?'First nine positions. ':''}5 occupies position 2 and 21 occupies position 3. Phase and residue agree modulo 3. At higher precision they can differ.</p>
 <div class="block"><h3>Phase converter</h3><div class="lookup mt">
 <select id="convertType" aria-label="Convert from"><option value="seed">Seed</option><option value="phase">Phase</option></select>
 <input id="convert" aria-label="Value to convert" inputmode="numeric" maxlength="256" type="text" value="${pick.y}"></div>
 <div class="mathbox" id="conversion" aria-live="polite"></div></div>
 <div class="block"><h4>Why every position is unique</h4>
 <div class="formula"><math display="block"><mrow><msup><mi>V</mi><mi>t</mi></msup><mo>(</mo><mn>1</mn><mo>)</mo><mo>=</mo><mfrac><mrow><msup><mn>4</mn><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msup><mo>−</mo><mn>1</mn></mrow><mn>3</mn></mfrac></mrow></math></div>
 <p>Two positions a distance <i>d</i> apart have the same residue when 4<sup><i>d</i></sup> − 1 is divisible by 3<sup><i>k</i>+1</sup>. Cubing a power of 4 adds exactly one factor of 3 to its difference from 1. Raising it to a power coprime to 3 adds none. The first return takes 3<sup><i>k</i></sup> steps.</p></div>`;
}
function decode(){
 const raw=$('convert').value.trim(),phase=$('convertType').value==='phase',out=$('conversion');
 if(!/^\d{1,256}$/.test(raw)){out.textContent='Enter a nonnegative integer.';return;}
 const y=BigInt(raw);
 if(phase&&(y<1n||y>wheel.m)){out.textContent='Choose a phase from 1 to '+num(wheel.q)+'.';return;}
 const j=phase?Number(y):wheel.label(y),r=wheel.residue(j),c=Clock.abc(BigInt(r));
 out.innerHTML=`<b class="${c}">Phase ${j} · ${c}</b><br>Residue ${r} modulo ${wheel.q}<br>${formatV(j-1)||'V<sup>0</sup>'}(1) ≡ ${r} (mod ${wheel.q})<br>Next phase ${wheel.shift(j,1)}`;
}
function pascal(){
 const row=clamp(state.row,0,48),m=wheel.m,a=[];
 for(let i=0;i<=Math.max(7,row);i++){
   const cells=[];for(let j=0;j<=i;j++){const h=E.choose(i,j);cells.push(`<span class="${Clock.abc(h)}" title="${h}">${h%m}</span>`);}
   a.push(`<button class="pascalrow ${row===i?'active':''}" data-row="${i}" aria-label="Row ${i}">${cells.join('')}</button>`);
 }
 let x=section.root.y,seq=[];
 for(let t=0;seq.length<Math.min(2*wheel.q,54);t++){
   const c=x%3n;
   if(c!==0n){const y=((c===1n?4n:2n)*x-1n)/3n;
     seq.push(`<span class="${Clock.abc(y)}" title="${c===1n?'C':'A'} after ${t} V">${wheel.label(y)}</span>`);}
   x=4n*x+1n;
 }
 const terms=Array.from({length:Math.min(row+1,state.k)},(_,j)=>`${E.choose(row,j)} · 3<sup>${j}</sup>`).join(' + ');
 return `<h3>Pascal’s triangle</h3><p>Each V-step multiplies by 4. Expanding (1 + 3)<sup><i>t</i></sup> gives the coefficients below, reduced modulo ${wheel.q}.</p>
 <div class="pascals">${a.join('')}</div>
 <div class="between"><label for="pascalInput">Row <i>t</i></label><input id="pascalInput" type="number" min="0" max="48" value="${row}"></div>
 <div class="formula">4<sup>${row}</sup> = ${4n**BigInt(row)}<br>≡ ${terms}<br>≡ <b>${4n**BigInt(row)%m}</b> (mod ${wheel.q})</div>
 <div class="block"><h3>First X-outputs</h3><p>From seed ${section.root.y}, each legal A or C launches a new line. Its first phase is shown below at precision <i>k</i> = ${state.k}.</p><div class="sequence">${seq.join('')}</div>
 <p class="small">${seq.length===2*wheel.q?'One complete sampling cycle.':`First ${seq.length} of ${num(2*wheel.q)} outputs in one sampling cycle.`} The X-output needs one more input trit, so 3<sup><i>k</i>+1</sup> V-steps give 2 · 3<sup><i>k</i></sup> legal launches.</p>
 <h4 class="mt">The C and A pair</h4><div class="formula"><i>u</i> = C(<i>z</i>)<br>A(V(<i>z</i>)) = 2<i>u</i> + 1</div>
 <p>For the root 1, the first six output colors are <b>CB · AA · BC</b>. Every new line starts the same construction at its own phase.</p></div>`;
}
const totals=new Map(),types=['A','B','C'];
function mass(){
 if(!totals.has(state.s))totals.set(state.s,infiniteMass(state.s));
 ambient=totals.get(state.s);
 const h=ambient.get(state.dim,state.diag),s=state.s===9/8?'9/8':'3/2';
 function comparison(title,a,abstract=false){
   const ps=a.proportions;
   return `<div class="block"><div class="between"><h4>${title}</h4><span class="weight">σ ${pct(a.sigma,4)}</span></div>
   <div class="small">${abstract?'Relative mass '+a.total.toPrecision(8):pct(a.total/ambient.ambient.total,4)+' of ambient mass'}</div>
   <div class="track">${types.map((l,i)=>`<span class="${l}" style="width:${100*ps[i]}%"></span>`).join('')}</div>
   <div class="between massparts">${types.map((l,i)=>`<span class="${l}">${l} ${pct(ps[i],2)}</span>`).join('')}</div></div>`;
 }
 const scope=state.diag==='all'?state.dim+'-tope':'D'+state.diag;
 return `<h3>Infinite Hurwitz mass</h3><p>ACV(1) · top-level ${scope}. These sums include every allowed V-wait, independently of the visible budget or the open child.</p>
 <div class="between mt"><label for="diagonal">Scope</label><div class="pick"><select id="diagonal"><option value="all">Whole ${state.dim}-tope</option>${Array.from({length:state.dim},(_,i)=>`<option value="${i+1}" ${String(i+1)===state.diag?'selected':''}>D${i+1} · ${i===0?'V-line':i+' X ending'}</option>`).join('')}</select></div></div>
 <div class="between mt"><label for="exponent">Exponent <i>s</i></label><div class="pick"><select id="exponent"><option value="1.125" ${s==='9/8'?'selected':''}>9/8</option><option value="1.5" ${s==='3/2'?'selected':''}>3/2 · V3</option></select></div></div>
 ${comparison('Reached',h.reached)}${comparison('Unreached',h.unreached)}${comparison('Formal addresses',h.abstract,true)}
 <div class="formula"><i>μ</i>(<i>y</i>) = (3<i>y</i> + 1)<sup>−${s}</sup>
 <math display="block"><mrow><mi>σ</mi><mo>=</mo><msqrt><mfrac><mn>1</mn><mn>3</mn></mfrac><munder><mo>∑</mo><mi>c</mi></munder><msup><mrow><mo>(</mo><msub><mi>p</mi><mi>c</mi></msub><mo>−</mo><mfrac><mn>1</mn><mn>3</mn></mfrac><mo>)</mo></mrow><mn>2</mn></msup></msqrt></mrow></math></div>
 <p>Reached counts distinct odd lifts. Unreached is the complement among all positive odds at this depth. Formal addresses retain C(1) and use weight 2<sup>−<i>sh</i></sup>.</p>
 <details id="mathDetails"><summary>Color totals and error bound</summary><table><tr><th>Type</th><th>Reached</th><th>Unreached</th><th>All</th></tr>
 ${types.map((l,i)=>`<tr><td class="${l}">${l}</td>${[h.reached,h.unreached,ambient.ambient].map(a=>`<td>${a.mass[i].toFixed(7)}</td>`).join('')}</tr>`).join('')}</table>
 <p>The ambient A, B and C masses are 18<sup>−<i>s</i></sup> ζ(<i>s</i>, <i>b</i>/9) with <i>b</i> = 5, 8 and 2, respectively. Their sum is ${ambient.ambient.total.toPrecision(12)}.</p>
 <p>Every V multiplies mass by <i>r</i> = 4<sup>−<i>s</i></sup>. For a seed, each color recurs every three steps, so its geometric tail has denominator 1 − <i>r</i><sup>3</sup>. Earlier waits use 24 sample positions each. With <i>j</i> X-steps, each X reduces 3<i>y</i> + 1 by a factor no worse than 1/2. Bounding all waits of 24 or more gives at most <i>r</i> · 2<sup><i>sj</i></sup> · <i>j r</i><sup>24</sup> / (1 − <i>r</i>)<sup><i>j</i></sup> omitted seed mass. Terminal V-padding adds a factor 1/(1 − <i>r</i>).</p>
 <p>Omitted physical mass ≤ ${h.reached.tail.toExponential(4)}, excluding floating-point rounding. Formal sums use complete ternary sampling periods.</p></details>
 <details id="diags"><summary>Infinite diagonals</summary><p>D<sub>1</sub> is the root V-line. D<sub><i>j</i>+1</sub> ends at the <i>j</i>th X, before terminal V-steps. Initial C(1) loops identify lower-depth seed lifts in the physical calculation.</p>
 <table><tr><th>Scope</th><th>Reached σ</th><th>Unreached σ</th><th>Formal σ</th></tr>${Array.from({length:state.dim},(_,i)=>{const a=ambient.diagonals[i+1];return `<tr><td>D${i+1}</td><td>${pct(a.reached.sigma)}</td><td>${pct(a.unreached.sigma)}</td><td>${pct(a.abstract.sigma)}</td></tr>`;}).join('')}</table></details>`;
}

function expand(){
 const yes=$('view').classList.toggle('expanded');
 $('expand').innerHTML=icon(yes?'close':'expand');
 $('expand').title=yes?'Exit expanded drawing':'Expand drawing';
 $('expand').setAttribute('aria-label',$('expand').title);
 quick();scene.resize();
}
$('budget').addEventListener('input',e=>setBudget(e.target.value));
$('precision').addEventListener('change',e=>setPrecision(e.target.value));
$('field').addEventListener('change',e=>{state.field=e.target.value;render(false);});
for(const key of ['labels','guides'])$(key).addEventListener('change',e=>{state[key]=e.target.checked;scene.refresh();});
$('panels').addEventListener('change',e=>{
 switch(e.target.id){
 case 'diagonal':state.diag=e.target.value;panel(true);break;
 case 'exponent':state.s=Number(e.target.value);panel(true);break;
 case 'pascalInput':state.row=clamp(e.target.value,0,48);panel(true);break;
 case 'convertType':$('convert').value=e.target.value==='phase'?pick.phase:pick.y;decode();break;
 }
});
$('panels').addEventListener('input',e=>{if(e.target.id==='convert')decode();});
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return;
 const a=b.dataset;
 if('dim'in a)resetTop(+a.dim);
 else if('up'in a)back(+a.up);
 else if('tab'in a)setTab(a.tab);
 else if('id'in a)select(section.items[+a.id]);
 else if('showcycle'in a)setTab('cycle');
 else if('row'in a){state.row=+a.row;panel(true);}
 else if('open'in a){openChild(pick); if(!$('view').classList.contains('expanded')&&$('stage').getBoundingClientRect().top<0)$('view').scrollIntoView({block:'start'});}
 else if('wait'in a){
   const o=section.rows[+a.wait];
   for(const r of $('inspect').querySelectorAll('[data-wait]'))r.setAttribute('aria-pressed',r===b);
   $('waitValue').innerHTML=`<div class="formula">${formatV(o.t)||'V<sup>0</sup>'}(${section.root.y}) = ${o.x}<br><span class="${o.type}">Phase ${o.phase} · ${o.type}</span> · residue ${o.r} mod ${wheel.q}</div><details><summary>Arithmetic at this position</summary>${interference(o.addr)}</details>`;
 }else switch(b.id){
 case 'help':$('guide').showModal();break;case 'close':$('guide').close();break;
 case 'expand':expand();break;case 'reset':scene.home();break;case 'front':scene.home(true);break;case 'zoomIn':scene.zoom(1.2);break;case 'zoomOut':scene.zoom(1/1.2);break;
 case 'prev':move(-1);break;case 'next':move(1);break;
 }
});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&$('view').classList.contains('expanded')&&!$('guide').open)expand();
 if(!e.target.dataset?.tab||!['ArrowLeft','ArrowRight'].includes(e.key))return;
 const tabs=Array.from(document.querySelectorAll('[data-tab]'));
 const b=tabs[(tabs.indexOf(e.target)+(e.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length];b.focus();setTab(b.dataset.tab);e.preventDefault();
});
$('guide').addEventListener('click',e=>{if(e.target===$('guide')){const b=e.target.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)e.target.close();}});
render();
window.PascalPolytope={engine:E,clock:Clock,getState:()=>({...state,p:state.k,path:state.path.slice()}),
 getSection:()=>({root:publicO(section.root),children:section.items.map(publicO),selected:publicO(pick),addresses:model}),
 getScreen:()=>scene.labels().map(a=>({...a,o:publicO(a.o)})),getGraph:()=>E.generate(state.dim,state.N),
 setDimension:resetTop,setPrecision,setBudget,back,open:()=>openChild(pick),
 selectWord:w=>select([section.root,...section.items].find(o=>o.word===w),true),
 getHurwitz:()=>{if(!totals.has(state.s))totals.set(state.s,infiniteMass(state.s));return totals.get(state.s).get(state.dim,state.diag);}
};
})();
