/* node qa.cjs [ACV_Graft.html] [optional PNG directory]
   Uses @napi-rs/canvas. Simulates pointer, keyboard, and control events offline. */
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('node:assert/strict');
const {createCanvas}=require('@napi-rs/canvas');
const file=process.argv[2]||path.resolve(__dirname,'../../../ACV_Graft.html'),folder=process.argv[3];
const html=fs.readFileSync(file,'utf8');
assert(!html.includes('@@')&&!/https?:\/\//.test(html.replaceAll('http://www.w3.org/2000/svg','')));
let code=html.match(/<script>([\s\S]*)<\/script>/)[1];
for(const part of ['style.css','math.js','field.js','app.js'])assert(html.includes(fs.readFileSync(path.resolve(__dirname,part),'utf8').replace('@@fork.svg@@',fs.readFileSync(path.resolve(__dirname,'fork.svg'),'utf8'))));
const hook='globalThis.check = {field,get s(){return s},get key(){return selected},get target(){return target},suggest,inspect,show,point,step,render,select,move,history,help,opening,playIntro,switchSite,choose,reset,undo,forward,cancel,close};';
code=code.trim().slice(0,-5)+hook+'\n})();\nglobalThis.M=Graft;globalThis.L=Lanes;';
function test(w,h,dpr=1){
  const ev={},ids={},timers=new Map(),drawing=createCanvas(w*dpr,h*dpr),c=drawing.getContext('2d');
  const on=(e,f)=>ev[e]=f;
  const classes={add(){},remove(){},toggle(){},contains(){return false}};
  function elem(id){
    return {id,dataset:{},classList:classes,hidden:false,textContent:'',style:{},value:'',innerHTML:'',addEventListener:on,scrollTop:0,scrollLeft:0,
      focus(){},showModal(){this.open=true},close(){this.open=false},setAttribute(){},matches(){return false},closest(sel){return sel==='button'&&this.btn||null},
      getBoundingClientRect(){return {width:w,height:h,left:0,top:0,bottom:h,right:w}}};
  }
  for(const [,id] of html.matchAll(/ id="(\w+)"/g))ids[id]=elem(id);
  const el=id=>{assert(id in ids,'Missing #'+id);return ids[id]};
  ids.board.getContext=()=>c;
  ids.sort.value='size';
  const env={document:{querySelectorAll:()=>[],getElementById:el,addEventListener:on,hidden:false},window:null,addEventListener:on,performance:{now:()=>1500},innerWidth:w>550?w+340:w,innerHeight:h+170,matchMedia:()=>({matches:true}),devicePixelRatio:dpr,
    ResizeObserver:class{observe(){}},requestAnimationFrame:()=>{},cancelAnimationFrame(){},console,setInterval(f){timers.set(f,f);return f},clearInterval(f){timers.delete(f)},setTimeout(){},clearTimeout(){}};
  env.window=env;
  vm.runInNewContext(code,env);
  const a=env.check,b=ids.board;
  const save=name=>{if(folder){
    const pic=createCanvas(w*dpr,h*dpr),bg=pic.getContext('2d');
    bg.fillStyle='#11121d';bg.fillRect(0,0,pic.width,pic.height);bg.drawImage(drawing,0,0);
    fs.writeFileSync(path.join(folder,name+w+'.png'),pic.toBuffer('image/png'));
  }};
  const numbers=(...e)=>assert.deepEqual(['points','trees','drops'].map(id=>Number(ids[id].textContent.replaceAll(',',''))),e);
  const evt=(e,el,pt,extras={})=>ev[e]({button:0,pointerId:1,pointerType:'mouse',target:el,clientX:pt.x,clientY:pt.y,preventDefault(){},...extras});
  // Fake DOM closest for button delegate.
  const click=dataset=>ev.click({target:{closest:()=>({dataset})},detail:1});
  function drag(from,dest,invalid=false){
    const src=typeof from==='string'?elem('face'):b;
    if(src!==b){src.dataset.tree=from;src.closest=sel=>sel==='[data-tree]'?src:null}
    const xy=src===b?a.field.at(from):{x:w+1,y:36};
    evt('pointerdown',src,xy);evt('pointermove',b,{x:10,y:15});
    let p=dest===null?{x:-1,y:-1}:a.field.at(dest);
    evt('pointermove',b,p);
    if(!invalid)assert.equal(a.target,dest);
    evt('pointerup',b,p);
    assert(ids.ghost.hidden);
  }
  numbers(5,10,13);assert.equal(a.target,3);save('start');
  assert(ids.collection.innerHTML.includes('VVA · VVV'));
  a.inspect(a.key);assert(ids.content.innerHTML.includes('Inside this tree')&&ids.content.innerHTML.includes('213'));a.close();
  const anchor=a.field.at(21);
  evt('pointermove',b,anchor);assert.equal(a.target,21);assert.equal(a.field.at(21).y,anchor.y);
  evt('pointermove',b,a.field.at(3));assert.equal(a.target,3);assert.equal(a.field.at(21).y,anchor.y);
  drag(a.key,1,true);numbers(5,10,13);
  drag(a.key,null,true);numbers(5,10,13);
  drag(0,3);numbers(9,25,26);assert.equal(a.key,'A.V');assert.equal(a.target,35);save('first');
  assert.equal(a.s.board.get(213).word,'VVAVVV');assert.equal(a.s.moves.at(-1).changes.get('A.V'),1);
  ids.undo.onclick();numbers(5,10,13);ids.redo.onclick();numbers(9,25,26);
  drag('A.V',35);numbers(11,40,36);
  click({info:'A.V'});assert(ids.modal.open);click({place:'23',key:'A.V'});assert(!ids.modal.open);
  assert(a.s.board.has(15));save('fork');
  ids.history.onclick();assert(ids.content.innerHTML.includes('new tree'));a.close();
  ids.help.onclick();assert(ids.content.innerHTML.includes('Why does the whole tree fit?'));a.close();
  ids.more.onclick();assert(a.field.cam().zoom>1);
  ids.fit.onclick();assert.equal(a.field.cam().zoom,1);
  ids.reset.onclick();numbers(1,3,1);drag('V',0);numbers(2,3,1);drag('V',1);numbers(3,4,4);
  drag('A',5);drag('V',5);numbers(5,10,13);
  drag('V.VV.VVA.VVV',3);numbers(9,25,26);
  a.reset();a.playIntro(false);for(let i=0;i<4;i++)[...timers.keys()][0]();numbers(5,10,13);
  ev.keydown({target:b,key:'ArrowRight',preventDefault(){}});assert.equal(a.target,21);
  ev.keydown({target:b,key:'Enter',preventDefault(){}});assert(a.s.board.has(85));a.undo();
  ids.auto.onclick();assert(timers.size===1);
  for(let i=0;i<7;i++)[...timers.keys()][0]();
  ids.auto.onclick();assert(timers.size===0);save('auto');
  assert(a.s.board.size>25);
  console.log('PASS events & render',w,h,dpr);
  return env;
}
let {M,L}=test(1030,660);if(process.env.BOARD_ONLY)process.exit(0);
test(768,540);test(375,380,2);test(1330,890);
let count=0;
for(let n=0;n<=10;n++){
  const row=L.rows[n];assert.equal(row.length,2**n);
  for(let i=0;i<row.length;i++){
    const p=row[i];assert(p.v>=2**n-1&&p.v<=2**(n+1)-2);
    assert(p.u>0&&p.u<1&&(!i||p.u>row[i-1].u));
    if((p.v%2===1||p.v===0)&&M.step(p.v,'V')<=M.limit){
      assert.equal(p.u,L.lane[M.step(p.v,'V')].u);count++;
    }
  }
}
assert.equal(new Set(L.lane.map(o=>o.v)).size,2047);
console.log('PASS complete rows and',count,'vertical V rails');
const s=M.update(M.create());
const replay=[];
for(;;){
  const pick=M.best(s);
  if(!pick)break;
  const d=M.commit(s,pick.key,pick.x);
  assert(d&&d.added.length>0);replay.push(pick);
  for(const x of d.added){
    const a=s.board.get(x);
    assert.equal(M.step(a.parent,a.op),x);assert.equal(s.board.get(a.parent).word+a.op,a.word);
    let u=x;
    while(u!==null){
      if(u!==x)assert(M.at(s,u));
      u=s.board.get(u).parent;
    }
  }
}
const actual=[0],seen=new Set(actual);
for(const x of actual){
  for(const y of [4*x+1,(2*x-1)/3,(4*x-1)/3]){
    if(Number.isInteger(y)&&y>=0&&y<2047&&!seen.has(y)){seen.add(y);actual.push(y)}
  }
}
assert.equal(s.board.size,seen.size);assert([...s.board.keys()].every(x=>seen.has(x)));assert.equal(s.count,0);
console.log('PASS closure',s.board.size,'vertices',s.trees.size,'cards',s.moves.length,'moves');
let tests=0;
for(const t of s.trees.values()){
  for(const x of [0,1,3,5,7,9,13,17,21,35,53,85,129,257,513,923,1457,2045]){
    const values=[BigInt(x)];let legal=true;
    for(const n of t.nodes.slice(1)){
      const p=values[n.p],y=n.op==='V'?4n*p+1n:(n.op==='A'?2n:4n)*p-1n;
      if(n.op!=='V'&&y%3n!==0n){legal=false;break}
      values.push(n.op==='V'?y:y/3n);
    }
    assert.equal(legal,x%t.mod===t.r);tests++;
  }
}
console.log('PASS independent branch and congruence comparisons',tests);
while(s.moves.length)M.undo(s);
assert.equal(s.board.size,1);assert.equal(s.trees.size,3);assert.equal(s.count,1);
console.log('PASS undo to zero');
