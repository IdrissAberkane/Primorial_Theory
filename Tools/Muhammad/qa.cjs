/*
 * Offline smoke runner. Run from this directory using
 * NODE_PATH="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules" node qa.cjs
 * Optionally supply the generated HTML path to verify the assembled companion.
 * This tests DOM events, numeric output, Canvas2D fallback and SVG construction,
 * leaving real browser CSS layout, accessibility tree and WebGL to browser testing.
 */
'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const {createCanvas}=require('@napi-rs/canvas');
const read=file=>fs.readFileSync(file,'utf8');
const bundle=process.argv[2]?read(process.argv[2]):null;
process.chdir(__dirname);
const source=read('page.tpl'),tpl=bundle||source;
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
const appScript=html=>html.split(/<script>\s*'use strict';/)[1].split('</script>')[0];
const code=appScript(source).replace(/\/\*([A-Z]+)\*\//g,(_,name)=>read(name.toLowerCase()+'.js'));
if(bundle){
  assert(appScript(bundle)===code,'The generated program differs from the current source');
  assert(bundle.includes(read('style.css')),'Missing or stale embedded stylesheet');
  assert(!/<(?:img|link|script|iframe)\b[^>]*\b(?:src|href)\s*=/i.test(bundle),'Unexpected external resource');
  const lib=bundle.split('<script>')[1].split('</script>')[0],scope={};
  require('node:vm').runInNewContext(lib,scope,{timeout:2000});
  assert(scope.THREE?.Matrix4&&scope.THREE?.Vector3,'Missing embedded Three.js');
  window.THREE=scope.THREE;
  console.log('Checked assembled code, CSS and bundled Three.js r'+scope.THREE.REVISION);
}
function qa(){
 const fresh=(text,where)=>{assert.doesNotMatch(text,/undefined|NaN|Infinity|\[object Object\]/,where);return text};
 function polyChecks(){
   const screen=poly.getScreen(),labels=screen.filter(a=>a.value);
   assert.equal(poly.getRenderer(),'Canvas 2D');
   assert(model.nodes.includes(viewNode),'Selected node must be in displayed model');
   assert.equal(labels.length,model.nodes.length,'Fitted site count');
   assert.equal(screen.length-labels.length,S.gaps?model.hull.holes.length:0,'Fitted gap count');
   assert(labels.some(o=>o.value===viewNode.x.toString()),'Missing selected node');
   assert(screen.every(o=>[o.x,o.y,o.r].every(Number.isFinite)&&o.r>0),'Invalid projection');
   assert(fresh($('side').innerHTML,'Inspector').includes('>'+S.selected.x+'</span>'),'Missing inspector label');
   for(const id of ['caption','legend','lower'])fresh($(id).innerHTML,id);
 }
 function pointer(o){
   const f=$('front'),e={clientX:o.x,clientY:o.y,pointerType:'mouse',pointerId:1,button:0};
   f.fire('pointermove',e);assert(!$('tooltip').hidden);fresh($('tooltip').innerHTML,'Tooltip');
   f.fire('pointerdown',e);f.fire('pointerup',e);drain();
 }
 const edge=(a,b)=>a.x+','+a.y+' -> '+b.x+','+b.y;
 // Record actual strokes and first-generation labels in the fitted canvas.
 function fittedDrawing(){
   const ctx=$('back').getContext('2d'),fg=$('front').getContext('2d'),lines=new Set(),labels=new Set();
   let start,pending;
   const remember={
     beginPath(){start=null;pending=[]},
     moveTo(x,y){start=[x,y]},
     lineTo(x,y){if(start)pending.push(start.join(',')+' -> '+x+','+y);start=[x,y]},
     stroke(){if(ctx.globalAlpha>0&&ctx.lineWidth>0)for(const edge of pending||[])lines.add(edge)}
   };
   const saved={};
   for(const method of Object.keys(remember)){
     saved[method]=ctx[method];
     ctx[method]=function(...args){
       remember[method](...args);
       return saved[method].apply(this,args);
     };
   }
   const drawText=fg.fillText;
   fg.fillText=function(value,...args){labels.add(String(value));return drawText.call(this,value,...args)};
   try{poly.reset();drain()}finally{Object.assign(ctx,saved);fg.fillText=drawText}
   return {lines,labels};
 }
 function checkCumulative(){
   assert(S.cumulative&&model.cumulative&&!S.tree&&!S.blocks&&model.diagonal&&!S.binary,'Diagonals should be the initial view');
   assert.equal($('cumulative').getAttribute('aria-pressed'),'true');
   checkDiagonalCamera();
   checkProjection(false);
   checkBinary();
   $('blocks').click();drain();
   assert(S.blocks&&S.cumulative&&!model.diagonal&&!S.tree);
   assert.equal($('blocks').getAttribute('aria-pressed'),'true');
   checkProjection(true);
   $('sites').click();drain();assert(!S.cumulative&&!S.tree);polyChecks();
 }
 function checkDiagonalCamera(){
   const f=$('front'),selection=S.selected;
   const capture=()=>new Map(poly.getScreen().map(o=>[o.value,o]));
   const distance=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
   const mouse={clientX:32,clientY:100,pointerId:1,pointerType:'mouse',button:0,buttons:1};
   function drag(extra={}){
     const start={...mouse,...extra},end={...start,clientX:start.clientX+57,clientY:start.clientY+33};
     f.fire('pointerdown',start);
     if(start.button===2)assert(f.fire('contextmenu',start).defaultPrevented,'Secondary drag opened a menu');
     f.fire('pointermove',{...end,button:-1});drain();
     f.fire('pointerup',{...end,buttons:0});drain();
     assert(S.selected===selection,'Dragging selected a different word');
     return capture();
   }
   for(const view of ['axis','binary']){
     $(view).click();drain();
     const front=capture();
     assert.equal(front.size,27);
     if(view==='axis'){
       assert.equal(front.get('1').y,front.get('5').y);
       assert.equal(front.get('5').x,front.get('3').x);
     }else assert.equal(front.get('17').y,front.get('25').y);
     function restore(home=false){
       if(home)f.fire('keydown',{key:'Home'});else $('reset').click();
       drain();assert.deepEqual(capture(),front,'Reset lost the '+view+' front projection');
     }
     // These triples line up from the front. Their third coordinates differ,
     // so they span area after an oblique turn. Tilting a flat page cannot do this.
     function orbit(screen){
       const [p,q,r]=(view==='axis'?['17','7','9']:['17','21','25']).map(v=>screen.get(v));
       const area=(q.x-p.x)*(r.y-p.y)-(r.x-p.x)*(q.y-p.y);
       assert(Math.abs(area)>1,'Expected a 3D orbit in '+view);
     }
     orbit(drag());
     highlight('3');drain();assert.equal(capture().size,27);orbit(capture());
     highlight('all');drain();orbit(capture());restore(true);
     $('spin').click();tick();tick();tick();assert(S.spin);
     orbit(drag());assert(!S.spin,'A manual drag must stop automatic rotation');restore();
     orbit(drag({button:2,buttons:2}));restore();
     f.fire('pointerdown',mouse);f.fire('pointerup',{...mouse,buttons:0});
     const turned=drag({detail:2});orbit(turned);
     f.fire('dblclick',{...mouse,buttons:0,detail:2,clientX:89,clientY:133});drain();
     assert.deepEqual(capture(),turned,'Double-click drag snapped back');
     const target=[...turned.values()].find(o=>o.value!==String(selection.x)&&o.x>0&&o.y>0&&
       o.x<f.clientWidth&&o.y<f.clientHeight&&distance(o,front.get(o.value))>8);
     assert(target);pointer(target);assert.equal(S.selected.x.toString(),target.value,'Missed a rotated endpoint');
     selectNode(selection);drain();
     f.fire('dblclick',{...mouse,buttons:0,detail:2});drain();assert.deepEqual(capture(),front,'Stationary double-click should fit');
     const pan=drag({shiftKey:true}),dx=pan.get('1').x-front.get('1').x,dy=pan.get('1').y-front.get('1').y;
     assert(dx>10&&dy>10);
     for(const [v,o] of pan)assert(Math.hypot(o.x-front.get(v).x-dx,o.y-front.get(v).y-dy)<1e-6);
     restore();
     const zoomed=()=>{const z=capture();assert(distance(z.get('5'),z.get('17'))>distance(front.get('5'),front.get('17')))};
     const wheel={clientX:450,clientY:240,deltaMode:0,deltaX:0,deltaY:-25};
     assert(f.fire('wheel',{...wheel,deltaX:-40}).defaultPrevented);drain();orbit(capture());restore();
     f.fire('wheel',{...wheel,deltaMode:1,deltaY:-3});drain();zoomed();restore();
     f.fire('wheel',{...wheel,ctrlKey:true});drain();zoomed();restore();
     f.fire('gesturestart',{scale:1});f.fire('gesturechange',{scale:1.15});f.fire('gestureend');drain();zoomed();restore();
     const touch=(type,pointerId,clientX)=>f.fire(type,{pointerId,clientX,clientY:240,pointerType:'touch',button:0});
     touch('pointerdown',2,350);touch('pointerdown',3,550);
     touch('pointermove',2,335);touch('pointermove',3,565);drain();
     touch('pointerup',2,335);touch('pointerup',3,565);drain();zoomed();restore();
     assert(S.selected===selection);
   }
   $('axis').click();drain();
   console.log('Both diagonal cameras passed drag, secondary drag, double-click drag, picking, pan, fit and zoom');
 }
 function checkBinary(){
   // Derive bit lengths from the endpoints, independently of any displayed
   // height, word length or floating-point estimate.
   for(const [w,h] of [[900,480],[370,335]]){
     size(w,h);
     for(let v=0;v<=9;v++){
       chooseV(v);drain();
       if(v)$('layerButtons').querySelector('[data-layer="'+(v-1)+'"]').click();
       drain();
       const selected=S.selected,layer=S.layer;
       if(v){
         const key=$('side').querySelector('[data-act="height"]');
         assert(key,'Inspector needs a simultaneous binary-height overview');
         const band=ACV.capped(v).filter(n=>n.x.toString(2).length===selected.bits);
         assert(key.getAttribute('aria-label').includes(nf(band.length)+' endpoints of length '+selected.bits));
         if(v<=3)for(const item of band)assert(heightKey(selected).includes('>'+item.x+'</text>'));
         if(w===370)key.click();else $('binary').click();
       }else $('binary').click();
       drain();polyChecks();
       assert(S.binary&&model.binary&&S.selected===selected&&S.layer===layer);
       assert.equal($('binary').getAttribute('aria-pressed'),'true');
       const {lines}=fittedDrawing(),bands=new Map(),centers=new Set(),at=new Map();
       for(const o of poly.getScreen()){
         const n=model.nodes[o.index],bits=n.x.toString(2).length;
         at.set(n,o);
         assert.equal(n.bits,bits,'Wrong binary length for '+n.x);
         if(bands.has(bits))assert.equal(o.y,bands.get(bits),'Misaligned binary row at '+n.x);
         else bands.set(bits,o.y);
         assert(o.x>=0&&o.x<=w&&o.y>=0&&o.y<=h,'Binary row outside viewport at '+n.x);
         centers.add(o.x+','+o.y);
       }
       assert.equal(centers.size,ACV.capped(v).length,'Collapsed binary centers at budget '+v);
       for(const [n,o] of at){
         const prev=n.idx?ACV.rows[n.v][n.idx-1]:null;
         for(const from of new Set([n.parent,prev]))if(from){
           const p=at.get(from);
           assert(lines.has(edge(p,o))||lines.has(edge(o,p)),'Missing link to '+n.x+' in binary projection');
         }
       }
       let below=Infinity;
       for(const bits of [...bands.keys()].sort((a,b)=>a-b)){
         assert(bands.get(bits)<below,'Larger binary lengths must appear higher on screen');
         below=bands.get(bits);
       }
       $('axis').click();drain();
       assert(!S.binary&&!model.binary&&model.diagonal&&S.selected===selected&&S.layer===layer);
       assert.equal($('axis').getAttribute('aria-pressed'),'true');
     }
     $('binary').click();drain();$('cumulative').click();drain();
     assert(model.diagonal&&!S.binary&&!model.binary,'Cumulative should reopen the direct axes');
     console.log('Exact binary lengths, row order and alignment passed at',w+'×'+h,'for budgets 0–9');
   }
   size(900,480);chooseV(3);selectNode(listByX.get('25'));drain();
 }
 function checkProjection(blocks){
   // Exercise each endpoint of M3 through the actual pointer handler.
   for(const o of poly.getScreen()){
     pointer(o);assert.equal(S.selected.x.toString(),o.value);
     assert.equal(viewNode,S.selected);
   }
   const counts=[1,3,9,27,68,198,597,1783,5374,16058];
   for(const [w,h] of [[900,480],[370,335]]){
     size(w,h);chooseV(0);drain();
     let previous=[];
     for(let v=0;v<=9;v++){
       const before=S.selected;
       $('budgets').querySelector('[data-budget="'+v+'"]').click();drain();
       assert.equal(S.v,v);assert(S.cumulative&&model.cumulative&&!S.tree);
       assert.equal(S.blocks,blocks);assert.equal(Boolean(model.diagonal),!blocks);
       assert(S.selected===before&&viewNode===before,'Growing the budget changed the selected endpoint');
       const {lines,labels}=fittedDrawing();polyChecks();
       for(const x of v?['1','5','3']:['1'])assert(labels.has(x),'Missing label '+x+' at budget '+v);
       const screen=poly.getScreen(),at=new Map(screen.map(o=>[o.value,o]));
       assert.equal(screen.length,counts[v]);assert.equal(at.size,counts[v]);
       assert.deepEqual(model.layers,counts.slice(0,v+1));
       if(blocks){
         assert.deepEqual(model.points.slice(0,previous.length),previous,'A previous polytope moved in 3D');
         previous=model.points.map(p=>p.slice());
       }
       const centers=new Set();
       for(const n of ACV.capped(v)){
         const o=at.get(String(n.x));
         assert(o,'Missing endpoint '+n.x+' at budget '+v);
         assert(model.nodes[o.index]===n);
         const address=model.coords[o.index];
         assert.deepEqual(address,n.h.map(x=>1+x).concat(Array(v-n.v).fill(0)));
         assert(o.x-o.r>=0&&o.y-o.r>=0&&o.x+o.r<=w&&o.y+o.r<=h,
             'Clipped endpoint '+n.x+' at budget '+v+' in '+w+'×'+h);
         centers.add(o.x+','+o.y);
         if(n.parent){
           const p=at.get(String(n.parent.x));
           const parent=model.coords[p.index];
           assert(address.every((q,i)=>q-parent[i]===Number(i===n.v-1)),'Non-unit edge to '+n.x);
           assert(lines.has(edge(p,o))||lines.has(edge(o,p)),'Undrawn link '+n.parent.x+' → '+n.x+' at budget '+v);
           if(!blocks){
             if(n.word.endsWith('V'))assert(o.x>p.x&&Math.abs(o.y-p.y)<1e-7,'Expected V rightward to '+n.x);
             else assert(o.y<p.y&&Math.abs(o.x-p.x)<1e-7,'Expected X upward to '+n.x);
           }
         }
       }
       assert.equal(centers.size,counts[v],'Collapsed endpoints at budget '+v);
       if(!blocks){
         // Follow each entire exact-V row, including bridges that are not
         // parent-child links. Checking only the arithmetic tree misses these.
         let traced=0,bridges=0;
         for(let j=0;j<=v;j++){
           const row=ACV.rows[j];
           assert.equal(row.length,counts[j]-(counts[j-1]||0));
           for(let k=1;k<row.length;k++){
             const a=at.get(String(row[k-1].x)),b=at.get(String(row[k].x));
             assert(lines.has(edge(a,b))||lines.has(edge(b,a)),
               'Missing diagonal '+j+' segment '+a.value+' → '+b.value+' at budget '+v);
             traced++;
             if(row[k].parent!==row[k-1])bridges++;
           }
         }
         assert.equal(traced,counts[v]-(v+1));
         assert.equal(bridges,v?counts[v-1]-v:0);
         const buttons=$('layerButtons').querySelectorAll('[data-layer]').map(b=>b.dataset.layer);
         if(v)assert.deepEqual(buttons,['all',...Array.from({length:v+1},(_,i)=>String(i))]);
         if(v===3){
           // M3 has 26 parent links and six extra bridges. Removing bridges
           // must preserve the arithmetic graph, all word positions and focus.
           assert(S.bridges);$('bridges').click();drain();
           assert(!S.bridges&&S.selected===before);
           const tree=fittedDrawing().lines;
           for(const n of ACV.capped(v)){
             const o=at.get(String(n.x));
             if(n.parent){
               const p=at.get(String(n.parent.x));
               assert(tree.has(edge(p,o))||tree.has(edge(o,p)),'Disabling bridges lost the edge to '+n.x);
             }
             if(n.idx&&n.word.endsWith('V')){
               const q=at.get(String(ACV.rows[n.v][n.idx-1].x));
               assert(!tree.has(edge(q,o))&&!tree.has(edge(o,q)),'Bridge to '+n.x+' was not disabled');
             }
           }
           $('bridges').click();drain();assert(S.bridges&&S.selected===before);
           assert.deepEqual(fittedDrawing().lines,lines,'Toggling bridges changed the drawing');
         }
       }
       if(v===1)pointer(at.get('3'));
       if(v>=1)assert.equal(S.selected.x,3n);
     }
     // Block emphasis selects the embedded M_j. Diagonal emphasis selects
     // precisely the words with j V letters, leaving the full family in view.
     for(const j of blocks?[1,0,2,3,4,5,6,7,8]:[1,0,2,3,4,5,6,7,8,9]){
       if(j===1)$('layerButtons').querySelector('[data-layer="1"]').click();
       else{$('layerSelect').value=String(j);$('layerSelect').fire('change')}
       drain();
       assert.equal(S.layer,j);assert.equal(S.v,9);assert.equal(model.nodes.length,counts[9]);
       assert.equal($('layerSelect').value,String(j));assert(S.selected.v<=j);
       assert.equal($('layerTotal').textContent,nf(blocks?counts[j]:ACV.rows[j].length)+' of '+nf(counts[9]));
       const shown=new Set(poly.getScreen().filter(o=>o.x>=0&&o.x<=w&&o.y>=0&&o.y<=h).map(o=>o.value));
       for(const n of ACV.capped(blocks?j:9))assert(shown.has(String(n.x)),'Emphasis cropped '+n.x+' in M'+j);
       if(!blocks){
         const row=ACV.rows[j],first=S.selected,index=row.indexOf(first);
         assert(index>=0,'Emphasis did not choose a member of diagonal '+j);
         $('side').querySelector('[data-act="next"]').click();drain();
         assert(S.selected===row[(index+1)%row.length]&&S.layer===j,'Next left diagonal '+j);
         $('side').querySelector('[data-act="prev"]').click();drain();
         assert(S.selected===first&&S.layer===j,'Previous left diagonal '+j);
       }
     }
     $('layerButtons').querySelector('[data-layer="all"]').click();drain();
     assert.equal(S.layer,null);assert.equal(poly.getScreen().length,counts[9]);
     console.log(blocks?'Nested 3D blocks':'Horizontal V, vertical X and 16,048 same-budget segments',
       'at',w+'×'+h,'passed for budgets 0–9 through 16,058 endpoints and 16,057 links');
   }
   size(900,480);chooseV(3);selectNode(listByX.get('25'));drain();
 }
 function checkAllGaps(){
   let holes=0,groups=0,sites=0;
   for(let v=0;v<=9;v++){
     S.v=v;sections=getSections(v);
     sections.forEach((g,idx)=>{
       S.section=idx;groups++;sites+=g.nodes.length;
       const h=siteHull(g.nodes.map(n=>[...n.h.slice(-3),0,0,0].slice(0,3)));
       for(S.gap of h.holes){
         const text=fresh(gapPanel(),'Gap '+v+'/'+idx),word=text.match(/data-word="([AVC]*)"/)?.[1];
         const b=ACV.get(word);assert(b&&b.phase==='B'&&b.x%3n===0n);
         assert(text.includes(String(b.x)));holes++;
       }
     })
   }
   assert.deepEqual([groups,sites,holes],[600,16058,17988]);
   console.log('Validated',holes,'gap explanations across',groups,'sections for',sites,'sites');
   S.gap=null;S.v=3;S.section=0;previousKey='';selectNode(listByX.get('25'));drain();
 }
 render(true);drain();
 assert.equal(S.selected.x,25n);assert.equal(S.v,3);polyChecks();
 checkCumulative();
 assert.deepEqual([model.nodes.length,model.hull.faces.length,model.hull.edges.length,model.hull.holes.length],[18,8,9,6]);
 for(const o of poly.getScreen()){
   pointer(o);
   if(o.gap){assert.deepEqual(S.gap,o.gap);assert.match($('side').innerHTML,/Forbidden site/)}
   else {assert.equal(S.selected.x.toString(),o.value);assert.equal(S.gap,null)}
 }
 checkAllGaps();
 for(let v=0;v<=9;v++){
   chooseV(v);drain();polyChecks();
   assert.equal(S.v,v);assert.equal(ACV.rows[v].length,[1,2,6,18,41,130,399,1186,3591,10684][v]);
   for(const idx of new Set([0,sections.length-1,Math.floor(sections.length/2)])){
     chooseSection(idx);drain();polyChecks();
     assert.equal(S.section,idx);assert(model.nodes===sections[idx].nodes);
     selectNode(model.nodes.at(-1));drain();polyChecks();
     stepNode(1);drain();assert(S.selected===model.nodes[0]);stepNode(-1);drain();
     assert(S.selected===model.nodes.at(-1));
   }
   for(const n of [ACV.get(''),ACV.rows[v].at(-1),ACV.rows[v][0]]){
     selectNode(n);drain();polyChecks();assert(S.selected===n);assert(viewNode===siteOf(n,v));
   }
   for(const mode of ['cap','exact','rest']){S.scope=mode;fresh(massPanel(),mode)}
   S.tree=true;render(true);drain();polyChecks();assert.equal(model.nodes.length,ACV.capped(v).length);
   selectNode(ACV.rows[v].at(-1),true);drain();
   assert(poly.getScreen().some(o=>o.value===S.selected.x.toString()),'Tree focus');
   S.tree=false;render(true);drain();polyChecks();assert(!model.tree);
   console.log('V =',v,ACV.rows[v].length,'sites,',sections.length,'sections,',ACV.capped(v).length,'tree nodes');
 }
 chooseV(3);drain();
 size(370,335);render(true);drain();polyChecks();size(900,480);render(true);drain();
 for(const mod of [3,9,27,81]){S.mod=mod;render();drain();polyChecks()}
 S.scope='cap';S.mod=3;render();drain();
 console.log('Projection, selecting, stepping, gap picking, focus, residues and mass passed');
 conicChecks(fresh);
 interactionChecks(fresh);
 guideChecks();
}
function conicChecks(fresh){
 S.mode='conic';C.mode='grid';C.space=false;
 render(true);drain();
 function check(){
  fresh($('side').innerHTML,'Conic inspector');fresh($('lower').innerHTML,'Metrics');fresh($('caption').innerHTML,'Conic caption');
  if(C.space){assert($('cone').width>0);return}
  const text=fresh($('plot').innerHTML,'SVG');
  const dots=$('plot').querySelectorAll('.bc-dot');
  assert.equal(dots.length,(C.limit+1)*(Math.min(9,C.limit)+1));
  for(const node of dots){
   const {k,v,n}=node.dataset;assert.equal(+n,ACV.cell(+k,+v).length);
   assert.equal(node.getAttribute('aria-pressed'),String(+k===C.k&&+v===C.v));
  }
  if(C.mode==='cut')assert.match(text,/#edc17c/);
 }
 for(const mirror of [false,true])for(const space of [false,true]){
   C.space=space;C.mirror=mirror;C.mode='grid';
   for(const [k,v] of [[0,0],[0,2],[4,0],[2,2],[1,3],[9,9],[46,9],[12,0],[5,6]]){
     pickCell(k,v);drain();assert.deepEqual([C.k,C.v],[k,v]);check()
   }
   C.mode='cut';
   for(const eps of [-2,-1.001,-1,-.999,-.5,0,.5,.999,1,1.001,2]){
    C.eps=eps;C.B=eps===0?1:4;renderConic();drain();check();
   }
 }
 C.mode='grid';C.space=false;C.mirror=false;pickCell(2,2);drain();check();
 $('plot').querySelector('[data-k="1"][data-v="3"]').click();drain();
 assert.deepEqual([C.k,C.v],[1,3]);
 const dot=$('plot').querySelector('[data-k="1"][data-v="3"]');dot.focus();
 dot.fire('keydown',{key:'ArrowRight'});document.activeElement.fire('keydown',{key:'Enter'});drain();
 assert.deepEqual([C.k,C.v],[2,3]);check();
 console.log('Grid, cuts, reflection, SVG pointer and keyboard selection, cone passed');
}
function interactionChecks(fresh){
 function click(sel,root=document){
   const el=root.querySelector(sel);
   assert(el,'Missing '+sel);assert(!el.disabled,'Disabled '+sel);
   el.click();drain();fresh($('side').innerHTML,'Inspector for '+sel);
 }
 function change(id,value,ev='change'){$(id).value=value;$(id).fire(ev);drain()}
 function act(a){click('[data-act="'+a+'"]')}
 click('#polyTab');assert.equal(S.mode,'poly');assert(!$('scene').hidden&&$('plot').hidden);
 const buttons=$('budgets').querySelectorAll('button');
 assert.equal(buttons.length,10);
 for(let n=0;n<10;n++){click('[data-budget="'+n+'"]');assert.equal(S.v,n)}
 chooseV(4);drain();
 change('slice',1);assert.equal(S.section,1);click('#sliceNext');assert.equal(S.section,0);
 click('#slicePrev');assert.equal(S.section,1);
 for(const mod of [9,27,81,3]){change('mod',mod);assert.equal(S.mod,mod)}
 for(const scope of ['exact','rest','cap']){change('scope',scope);assert.equal(S.scope,scope)}
 for(const prop of ['hull','gaps','labels']){
   const v=S[prop];click('#'+prop);assert.equal(S[prop],!v);click('#'+prop);assert.equal(S[prop],v);
 }
 const start=S.selected;act('next');act('prev');assert(S.selected===start);
 click('#tree');assert(S.tree);act('focus');click('#reset');click('#sites');assert(!S.tree);
 const point=poly.getScreen()[0];$('spin').click();tick();tick();tick();assert(S.spin);
 assert.notEqual(point.x,poly.getScreen()[0].x);click('#spin');assert(!S.spin);
 click('#plus');click('#minus');click('#reset');
 chooseV(3);drain();
 for(const gap of poly.getScreen().filter(o=>o.gap)){
   const e={clientX:gap.x,clientY:gap.y,pointerType:'mouse',pointerId:1,button:0};
   $('front').fire('pointerdown',e);$('front').fire('pointerup',e);drain();
   assert.deepEqual(S.gap,gap.gap);
   click('[data-word]',$('side'));assert.equal(S.selected.phase,'B');assert.equal(S.gap,null);
 }
 selectNode(ACV.get(''));drain();assert.equal(viewNode.v,3);
 click('[data-word="V"]',$('side'));assert.equal(S.selected.x,5n);
 click('[data-word=""]',$('side'));assert.equal(S.selected.x,1n);
 click('#cumulative');assert(S.cumulative&&viewNode===S.selected&&viewNode.x===1n);
 click('#tree');assert(S.tree&&!S.cumulative&&viewNode.x===1n);
 click('#cumulative');assert(!S.tree&&S.cumulative&&viewNode.x===1n);
 // Round-trip a root, a small cell, a paginated cell, and maximum X.
 const many=ACV.cell(8,9),last=ACV.cell(46,9);
 assert(many.length>5&&last.length>0);
 for(const n of [ACV.get(''),ACV.get('V'),ACV.get('VA'),listByX.get('17'),listByX.get('25'),many.at(-1),last.at(-1),ACV.get('V')]){
   const retain=Math.max(S.v,n.v);
   selectNode(n);drain();act('intersect');assert.equal(S.mode,'conic');
   assert.equal(C.mode,'grid');assert(!C.space);assert($('scene').hidden&&!$('plot').hidden);
   assert.deepEqual([C.k,C.v],[n.k,n.v]);
   assert.equal(C.page,Math.floor(ACV.cell(C.k,C.v).indexOf(n)/pageSize));
   const cellEl=()=>$('side').querySelector('[data-open="'+n.word+'"]');
   assert(cellEl()&&cellEl().getAttribute('aria-pressed')==='true');
   if(C.page>0){const orig=C.page;act('nextPage');assert.equal(C.page,0);act('prevPage');assert.equal(C.page,orig)}
   click('[data-open="'+n.word+'"]',$('side'));
   assert.equal(S.mode,'poly');assert.equal(S.v,retain);assert(S.selected===n&&viewNode===n&&!S.tree&&S.cumulative&&model.diagonal);
   const chosen=poly.getScreen().find(o=>o.value===n.x.toString());
   assert(chosen,'Missing selected endpoint on return from conics');
   if(retain>4)assert(Math.hypot(chosen.x-$('front').clientWidth/2,chosen.y-$('front').clientHeight/2)<1);
 }
 // Also enter directly from a conic cell above the current V ceiling.
 chooseV(1);drain();click('#conicTab');pickCell(2,2);drain();
 click('[data-open="VAVC"]',$('side'));assert.equal(S.v,2);assert(S.cumulative&&S.selected.x===17n);
 click('#conicTab');
 change('cx',100);assert.equal(C.k,46);change('cv',100);assert.equal(C.v,9);
 change('cx',-1);change('cv',-1);assert.deepEqual([C.k,C.v],[0,0]);
 assert($('plot').querySelector('[data-k="0"][data-v="0"]'));
 click('[data-adj="cx,1"]');click('[data-adj="cv,1"]');assert.deepEqual([C.k,C.v],[1,1]);
 click('#region');assert(C.region);assert.equal($('plot').querySelectorAll('[data-within="true"]').length,4);click('#region');
 act('tilt');assert.equal(C.mode,'cut');assert.equal(C.B,2);assert.equal(C.eps,0);
 act('pivot');assert.deepEqual([C.B,C.k,C.v],[4,2,2]);assert.equal(wordFocus.x,17n);
 for(const [eps,label] of presets){
   click('[data-eps="'+eps+'"]');assert.equal(C.eps,eps);assert.equal($('stageTitle').textContent,classify(eps));
   assert(onCut(2,2));
   const count=$('plot').querySelectorAll('.bc-dot').filter(o=>o.getAttribute('aria-label').includes('on the cut')).reduce((n,o)=>n+Number(o.dataset.n),0);
   assert($('side').innerHTML.includes('Legal words on cut</span><span>'+nf(count)+'</span>'));
 }
 act('example');assert(onCut(3,5));act('swap');assert.deepEqual([C.k,C.v],[5,3]);
 change('intercept',16,'input');assert.equal(C.B,16);
 change('eps',-1.95,'input');assert.equal(C.eps,-1.95);click('#reflect');assert(!C.reflectCut);
 click('#space');assert($('plot').hidden&&!$('cone').hidden);
 const e={clientX:55,clientY:100,pointerId:1,button:0};
 $('cone').fire('pointerdown',e);$('cone').fire('pointermove',{...e,clientX:84});$('cone').fire('pointerup',e);drain();
 click('#plus');click('#minus');click('#reset');click('#flat');assert(!$('plot').hidden&&$('cone').hidden);
 click('#grid');assert.equal(C.mode,'grid');size(320,300);render();drain();
 assert.equal($('plot').getAttribute('viewBox'),'0 0 320 300');
 size(1400,850);render();drain();assert.equal($('plot').getAttribute('viewBox'),'0 0 1400 850');
 size(900,480);click('#polyTab');
 console.log('Controls, mixed-cut counts, word and gap links, round trips and resizing passed');
}
function guideChecks(){
 for(let n=0;n<3;n++){
   guide(n);drain();const article=$('article').innerHTML;
   assert(article.length>120);assert.doesNotMatch(article,/undefined|NaN|Infinity/);$('guide').close();
 }
 console.log('Guide passed');
}
const run=Function(...Object.keys(api),"'use strict';\n"+code+'\n'+[qa,conicChecks,guideChecks,interactionChecks].join('\n')+'\nqa();');
run(...Object.values(api));
