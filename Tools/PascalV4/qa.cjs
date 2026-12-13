// Test the actual offline scripts, with DOM events and a CPU Canvas2D renderer.
// The small DOM shim is adapted from the adjacent Muhammad companion tests.
// This does not exercise browser CSS, native MathML layout, or accessibility APIs.
// node qa.cjs [directory containing both Pascal_Polytope_V3.html and Pascal_Polytope_V4.html]
'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const {createCanvas,Path2D}=require('@napi-rs/canvas');
const read=f=>fs.readFileSync(f,'utf8');
const target=process.argv[2]||require('path').resolve(__dirname,'../../..');
const tpl=read(target+'/Pascal_Polytope_V4.html');
let width=900,height=480,clock=0,frameId=0;
const frames=new Map(),resizers=[];
const requestAnimationFrame=f=>{frames.set(++frameId,f);return frameId};
const cancelAnimationFrame=i=>frames.delete(i);
function tick(){
 const scheduled=[...frames];clock+=16;
 for(const [id,f] of scheduled)if(frames.delete(id))f(clock);
}
function drain(){for(let i=0;frames.size;i++){assert(i<8,'Unexpected RAF loop');tick()}}
function size(w,h){width=w;height=h;resizers.forEach(f=>f([]));drain()}
class ResizeObserver{
 constructor(f){this.f=f}
 observe(){resizers.push(this.f)} disconnect(){}
}
class Events{
 constructor(){this.listeners={}}
 addEventListener(ev,fn){(this.listeners[ev]??=[]).push(fn)}
 removeEventListener(ev,fn){this.listeners[ev]=(this.listeners[ev]||[]).filter(f=>f!==fn)}
 fire(type,details={}){
  const event={target:this,type,defaultPrevented:false,cancelBubble:false,
    preventDefault(){this.defaultPrevented=true},stopPropagation(){this.cancelBubble=true},...details};
  for(let n=this;n&&!event.cancelBubble;n=n.parentNode){
   event.currentTarget=n;
   if(n['on'+type])n['on'+type].call(n,event);
   for(const f of n.listeners[type]||[]) f.call(n,event);
  }
  return event;
 }
}
const dataKey=name=>name.slice(5).replace(/-([a-z])/g,(_,x)=>x.toUpperCase());
const attrs=/([^\s=/>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g;
const tags=/<(\/?)([a-zA-Z][\w-]*)((?:[^>"']|"[^"]*"|'[^']*')*)>/g;
class El extends Events{
 get parentElement(){return this.parentNode}
 constructor(tag,parentNode,attrs={}){
  super();this.parentNode=parentNode;this.tagName=tag.toUpperCase();this.attrs={};
  this.children=[];this.dataset={};this.style={setProperty(k,v){this[k]=v}};
  this.scrollTop=0;this.hidden=false;this.disabled=false;this.id='';this.className='';
  this.classList={
   contains:s=>this.className.split(/\s+/).includes(s),
   toggle:(s,v=!this.classList.contains(s))=>{this.className=this.className.split(/\s+/).filter(x=>x&&x!==s).concat(v?[s]:[]).join(' ');return !!v},
   add:s=>this.classList.toggle(s,true),remove:s=>this.classList.toggle(s,false)};
  Object.entries(attrs).forEach(([k,v])=>this.setAttribute(k,v));
  if(this.tagName==='CANVAS')this.canvas=createCanvas(300,150);
 }
 setAttribute(k,v){
  this.attrs[k]=String(v);
  if(k.startsWith('data-'))this.dataset[dataKey(k)]=String(v);
  else if(['id','value','type','min','max','step','name'].includes(k))this[k]=String(v);
  else if(['hidden','disabled','selected','checked'].includes(k))this[k]=true;
  else if(k==='class')this.className=String(v);
  else if(k==='width'&&this.canvas)this.width=+v;
  else if(k==='height'&&this.canvas)this.height=+v;
 }
 getAttribute(k){return this.attrs[k]??null}
 toggleAttribute(k,val=!(k in this.attrs)){if(val)this.setAttribute(k,'');else this.removeAttribute(k);return !!val}
 removeAttribute(k){delete this.attrs[k];if(['hidden','disabled','selected','checked'].includes(k))this[k]=false}
 get value(){return this._value??this.children.find(x=>x.selected)?.value??this.children[0]?.value??''}
 set value(v){this._value=String(v)}
 get valueAsNumber(){return +this.value}
 get innerHTML(){return this._html||''}
 set innerHTML(v){
  const str=this._html=String(v);this.children=[];let parent=this,last=0;
  for(const a of str.matchAll(tags)){
   const [full,close,t,s]=a,tag=t.toLowerCase();
   if(close){
    if(parent!==this&&tag===parent.tagName.toLowerCase()){
     parent._html=str.slice(parent._start,a.index);parent=parent.parentNode;
    }
   }else{
    const options={};for(const [,name,a,b,c] of s.matchAll(attrs))options[name]=a??b??c??'';
    const node=new El(tag,parent,options);parent.children.push(node);
    if(!['br','meta','input','hr','link','img'].includes(tag)&&!full.endsWith('/>')){
     parent=node;node._start=a.index+full.length;
    }
   }last=a.index+full.length;
  }
 }
 get textContent(){return this.innerHTML.replace(/<[^>]*>/g,'')}
 set textContent(s){this._html=String(s);this.children=[]}
 get clientWidth(){return width} get clientHeight(){return height}
 get offsetWidth(){return 160} get offsetHeight(){return 52}
 get width(){return this.canvas.width} set width(n){this.canvas.width=n}
 get height(){return this.canvas.height} set height(n){this.canvas.height=n}
 getBoundingClientRect(){return {width,height,left:0,top:0,right:width,bottom:height}}
 getContext(type){return type==='2d'?this.canvas.getContext(type):null}
 setPointerCapture(){} releasePointerCapture(){} scrollIntoView(){}
 contains(n){for(;n;n=n.parentNode)if(n===this)return true;return false}
 matches(query){return query.split(/,(?![^\[]*\])/).some(selector=>{
   const s=selector.trim();
   const tag=s.match(/^[a-zA-Z]+/);if(tag&&tag[0].toUpperCase()!==this.tagName)return false;
   for(const [,p,t] of s.split('[')[0].matchAll(/([.#])([a-zA-Z0-9_-]+)/g)){
     if(p==='#'?this.id!==t:!this.classList.contains(t))return false;
   }
   for(const [,p,t] of s.matchAll(/\[([a-zA-Z0-9_-]+)(?:=["']?([^\]"']*)["']?)?\]/g)){
     if(!(p in this.attrs)||t!==undefined&&this.attrs[p]!==t)return false;
   }
   return true;
 })}
 closest(selector){for(let n=this;n instanceof El;n=n.parentNode)if(n.matches(selector))return n;return null}
 querySelectorAll(selector){
  const all=[];function visit(n){for(const node of n.children){if(node.matches(selector))all.push(node);visit(node)}}
  visit(this);return all
 }
 querySelector(selector){return this.querySelectorAll(selector)[0]||null}
 click(){if(!this.disabled)this.fire('click')}
 focus(){document.activeElement=this}
 showModal(){this.open=true}close(){this.open=false}
}
const window=new Events();
const document=new El('document',window);
Object.assign(window,{document,devicePixelRatio:1,requestAnimationFrame,cancelAnimationFrame,ResizeObserver,location:{hash:''},scrollTo(){}});
document.innerHTML=tpl.slice(0,tpl.indexOf('<script>'))+'</body></html>';
document.body=document.querySelector('body');document.documentElement=document.querySelector('html');
document.activeElement=document.body;document.createElement=tag=>new El(tag,null);
const ids=new Map(document.querySelectorAll('[id]').map(x=>[x.id,x]));
document.getElementById=id=>ids.get(id)||document.querySelector('#'+id);
assert.equal(ids.size,document.querySelectorAll('[id]').length);
const api={window,document,ResizeObserver,requestAnimationFrame,cancelAnimationFrame,devicePixelRatio:1,
 assert,tick,drain,size,location:window.location};
const lib=tpl.split('<script>')[1].split('</script>')[0];
api.THREE=Function('exports','module','define',lib+';return globalThis.THREE')();
api.Path2D=Path2D;
const code=tpl.split('<script>')[2].split('</script>')[0];
Function(...Object.keys(api),code)(...Object.values(api));
drain();
const $=id=>document.getElementById(id);
const app=window.PascalPolytope;

const section=()=>app.getSection();
const click=s=>{const el=document.querySelector(s);assert(el,s);el.click();drain()};
const change=(id,v,ev='change')=>{const el=$(id);el.value=v;el.fire(ev);drain()};
const apiClock=app.clock,E=app.engine;
const seq=()=>section().children.map(x=>x.phase);
const health=()=>assert.doesNotMatch($(app.getState().tab).innerHTML,/NaN|undefined|Infinity|\[object Object\]|\\frac|\\sum/);
const near=(x,y)=>assert(Math.abs(x-y)<1e-12,[x,y]);
const v3=read(target+'/Pascal_Polytope_V3.html');
const oldCode=v3.split('/* Exact affine arithmetic.')[1].split('const PascalEngine = ')[1].split('if(typeof module')[0];
const old=Function('const PascalEngine = '+oldCode+';return InfiniteHurwitz;')();
assert.equal(lib,v3.split('<script>')[1].split('/* Exact affine arithmetic.')[0]);
assert(!/<(?:script|link|img|iframe|video|audio)\b[^>]*\b(?:src|href)\s*=/i.test(tpl));
assert.deepEqual(seq(),[1,3,2,8,9,1]);
assert.deepEqual(section().children.map(x=>x.seed),['1','3','113','227','7281','14563']);
let ticks=0;
for(let k=1;k<=12;k++){
 const wheel=apiClock.wheel(k),m=3n**BigInt(k);
 assert.deepEqual([1n,5n,21n].map(y=>wheel.label(y)),[1,2,3]);
 let y=1n;
 for(let j=1;j<=wheel.q;j++){
  assert.equal(wheel.residue(j),Number(y));assert.equal(wheel.label(y),j);
  assert.equal(Number(y%3n),j%3);assert.equal(wheel.shift(j,1),1+j%wheel.q);
  y=(y*4n+1n)%m;ticks++;
 }
 assert.equal(y,1n);
 change('precision',k);health();
 if(k<=4)assert.deepEqual(seq(),[[1,3,2,2,3,1],[1,3,2,8,9,1],[1,12,2,17,18,10],[1,12,29,71,45,64]][k-1]);
}
assert.deepEqual(Array.from({length:9},(_,i)=>apiClock.wheel(2).label(i)),[9,1,8,3,4,2,6,7,5]);
console.log(ticks,'V positions verified');
let census=0;
for(let n=0;n<=4;n++){
 click('[data-dim="'+n+'"]');
 assert.equal(section().root.phase,1);
 assert.equal(section().addresses,[1,9,42,126,301][n]);
 for(let N=0;N<=48;N++){
  const h=app.getHurwitz();
  change('budget',N,'input');health();
  const c=section();assert.equal(c.root.phase,1);assert.equal(c.root.budget,N);
  assert.deepEqual(h,app.getHurwitz());
  if(n>1){
   assert.equal(c.children.length,N+1-Math.floor((N+1)/3));
   assert.equal(c.children[0].word,'C');
   let count=N+1;
   for(const o of c.children){
    assert.equal(o.n,n-1);assert.equal(o.budget,N-o.t);
    const x=(4n**BigInt(o.t+1)-1n)/3n;
    const seed=((o.op==='A'?2n:4n)*x-1n)/3n;
    assert.equal(o.seed,String(seed));
    assert.equal(o.phase,apiClock.wheel(12).label(seed));
    count+=apiClock.count(seed,n-1,o.budget);
   }
   assert.equal(count,c.addresses);
  }
  if(N<=12||N===48){
    const ref=E.generate(n,N);assert.equal(c.addresses,ref.nodes.length);
    assert.deepEqual(c.children.map(o=>o.word),ref.nodes.filter(x=>x.d===1&&x.runs[1]===0).map(x=>x.word));
  }
  census++;
 }
 app.setBudget(8);
}
console.log(census,'top-level budget and dimension settings');
app.setDimension(4);app.setPrecision(2);drain();
const lines=[];
function checkTree(){
 const snapshot=section(),r=snapshot.root;
 if(r.n)lines.push(r.word);
 for(const child of snapshot.children){
   app.selectWord(child.word);app.open();drain();
   const sub=section();
   for(const field of ['phase','seed','word','budget','n'])assert.equal(sub.root[field],child[field]);
   health();checkTree();app.back();drain();
   assert.equal(section().selected.word,child.word);
 }
}
checkTree();assert.equal(lines.length,85);assert.equal(new Set(lines).size,85);
console.log('Visited all 85 V-lines in the 4-tope at N=8');
for(const [w,h] of [[374,412],[390,375],[755,510],[1010,650],[1600,790]]){
 size(w,h);
 for(let d=0;d<=4;d++){
   app.setDimension(d);drain();
   const items=app.getScreen();assert.equal(items.length,d>=2?7:1,'all initial phase labels at '+w+'px and dim '+d);
   for(const t of items){
     const details={clientX:t.x,clientY:t.y,pointerId:1,pointerType:'mouse',button:0};
     $('canvas').fire('pointerdown',details);$('canvas').fire('pointerup',details);drain();
     assert.equal(section().selected.word,t.o.word);
   }
   click('#zoomIn');click('#zoomOut');click('#front');click('#reset');health();
 }
}
app.setDimension(3);app.setPrecision(2);drain();click('#inspectOpen');assert.deepEqual(seq(),[5,5,3,7,7]);
click('[data-id="1"]');click('[data-open]');assert.equal(section().root.n,1);
click('[data-wait="1"]');assert($('waitValue').textContent.includes('Phase 6'));
click('[data-up="0"]');assert.equal(section().root.phase,1);assert.deepEqual(app.getState().path,['']);
click('[data-tab="cycle"]');change('convert','5','input');assert.match($('conversion').textContent,/Phase 2 .*Residue 5/);
change('convertType','phase');change('convert',9,'input');assert.match($('conversion').textContent,/Residue 0 .*Next phase 1/);
click('[data-tab="pascal"]');change('pascalInput',48);health();click('[data-row="6"]');health();
click('#help');assert($('guide').open);click('#close');assert(!$('guide').open);click('#expand');click('#expand');
for(let n=0;n<=4;n++){
 app.setDimension(n);click('[data-tab="mass"]');
 for(const s of [1.5,1.125]){
   change('exponent',s);
   for(const diag of ['all',...Array.from({length:n},(_,i)=>String(i+1))]){
    change('diagonal',diag);health();const x=app.getHurwitz();
    if(s===1.5)assert.deepEqual(x,old.get(n,diag));
    if(n===0)near(x.reached.total,4**(-s));
    if(n===1)near(x.reached.total,1/(4**s-1));
    for(let i=0;i<3;i++)assert(x.reached.mass[i]>=0&&x.unreached.mass[i]>=0);
    for(const a of [x.reached,x.unreached,x.abstract])near(a.proportions.reduce((a,b)=>a+b),1);
   }
 }
}
change('field','gradient');health();
app.setDimension(4);app.setBudget(48);app.setPrecision(12);size(1000,620);health();
const screen=app.getScreen();
for(const a of screen)for(const b of screen)if(a!==b)assert(Math.abs(a.x-b.x)>(a.w+b.w)/2||Math.abs(a.y-b.y)>(a.h+b.h)/2);
console.log('Canvas2D, navigation, positions, Pascal arithmetic, mass scopes and V3 consistency passed.');
