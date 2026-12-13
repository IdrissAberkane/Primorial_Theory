(() => {
 'use strict';
 const $=s=>document.getElementById(s), G=Graft,phase=G.phase, colors=G.colors;
 const paths={
  undo:'M9 5 3 11l6 6 M4 11h10a6 6 0 0 1 6 6v2',
  redo:'m15 5 6 6-6 6 M20 11H10a6 6 0 0 0-6 6v2',
  reset:'M3 11a9 9 0 1 1 2.4 7.1M3 4v7h7',
  help:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M9 9a3 3 0 1 1 4.7 2.45C12 12.5 12 13 12 14m0 3h.01',
  disc:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
  tree:'M14.4 5a2.4 2.4 0 1 1-4.8 0 2.4 2.4 0 1 1 4.8 0M12 8v3H5v4m7-4h7v4M7.4 18a2.4 2.4 0 1 1-4.8 0 2.4 2.4 0 1 1 4.8 0M21.4 18a2.4 2.4 0 1 1-4.8 0 2.4 2.4 0 1 1 4.8 0',
  target:'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0M1 12h6m10 0h6M12 1v6m0 10v6m0-11h.01',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0m-2 5 6 6',
  plus:'M5 12h14M12 5v14',minus:'M5 12h14',fit:'M9 4H4v5m11-5h5v5M4 15v5h5m6 0h5v-5',
  play:'M6 4v16l13-8Z',pause:'M6 5h4v14H6z M14 5h4v14h-4z',step:'m5 5 10 7L5 19z M19 5v14',
  down:'m6 9 6 6 6-6',right:'m9 6 6 6-6 6',prev:'m15 6-6 6 6 6',arrow:'M3 12h18m-7-7 7 7-7 7',
  close:'M6 6l12 12M6 18 18 6',history:'M4 11a8.5 8.5 0 1 1 2 7M3 5v6h6m3-4v5l3 2',
  info:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 11v5m0-9h.01',
  grab:'M9 5h.01M9 12h.01M9 19h.01M15 5h.01M15 12h.01M15 19h.01',
  add:'M8 16V4m-4 4 4-4 4 4M8 14l9-5M20 8a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0M11 19a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
  cross:'m12 2 2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5z'
 };
 function icon(n,w=18) {
   return '<svg aria-hidden="true" width="'+w+'" height="'+w+'" viewBox="0 0 24 24" fill="'+(['play','pause'].includes(n)?'currentColor':'none')+'" stroke="currentColor" stroke-width="'+(n==='grab'?3.2:1.75)+'" stroke-linecap="round" stroke-linejoin="round"><path d="'+paths[n]+'"/></svg>';
 }
 document.querySelectorAll('[data-i]').forEach(e=>e.innerHTML=icon(e.dataset.i,e.dataset.i==='down'?14:18));
 const nf=x=>x.toLocaleString('en-US'),dot=x=>'<i class="pip '+phase(x)+'"></i>';
 const out=x=>'<span class="out">'+dot(x)+x+'</span>';
 const pl=(x,unit)=>nf(x)+' '+unit+(x===1?'':'s');
 const title=t=>t.n===1?t.key:t.leaves.length>1?'Tree at '+t.root:'Word '+t.leaves[0];
 const names=t=>t.leaves.join(' · ');
 const describe=t=>t.n===1?'Letter '+t.key:title(t);
 const any=t=>t.k===0?'All starts':'<i>x</i> ≡ '+t.r+' &nbsp;(mod '+nf(t.mod)+')';
 const modInfo=t=>'<span class="math">'+any(t)+'</span>';
 const colorsAt=v=>colors[phase(v)];
 const blank='V.VV.VVA.VVV';
 const opening=[['V',0],['V',1],['A',5],['V',5]];
 let s=G.update(G.create()),selected='V',target=0,redo=[],auto=null,intro=null,tab='play',take=30,action=null;
 let dragged=null,source=null,manual=false,notifyTimer=0;
 const tNow=()=>s.trees.get(selected),sites=()=>s.targets.get(selected)||[];
 function planAt(v=target){return v!=null&&s.board.has(v)&&tNow()?G.evaluate(tNow(),v,s.board):null}
 const field=createField($('board'),()=>({state:s,t:tNow(),sites:sites(),plan:intro?null:planAt(),target: intro?null:target,dragging:!!dragged,source}));
 function miniature(t,width=66,height=60,actual=null){
   const full=t.nodes,large=width>95,cut=large?48:19,nodes=full.slice(0,cut);
   const max=Math.max(1,...nodes.map(n=>n.word.length));
   let leaves=0;
   const places=[];
   function layout(i){
     const n=nodes[i],ch=n.children.filter(k=>k<nodes.length);
     const xs=ch.map(layout);
     const x=xs.length?xs.reduce((a,b)=>a+b)/xs.length:leaves++;
     places[i]={x,y:n.word.length};return x;
   }
   layout(0);
   const radius=Math.min(large?9:4.7,(height-6)/(max+1)*.39,(width-8)/leaves*.38),pad=radius+3;
   const span=Math.min(width-2*pad,(leaves-1)*(large?51:29));
   const pts=places.map(p=>({x:(width-span)/2+(leaves>1?span*p.x/(leaves-1):0),y:pad+p.y*(height-2*pad)/max}));
   let edges='',dots='';
   nodes.forEach((nd,i)=>{
     const {x,y}=pts[i],v=actual?actual[i]:nd.x;
     if(i){
       const p=pts[nd.p],isV=nd.op==='V';
       edges+='<path d="M'+p.x+' '+p.y+' L'+x+' '+y+'" stroke="'+(isV?'#bdb4e6':'#b6b9d1')+'" '+(isV?'':'stroke-dasharray="1 3.2"')+' stroke-width="'+(large?2:1.5)+'" stroke-linecap="round"/>';
     }
     dots+='<circle cx="'+x+'" cy="'+y+'" r="'+radius+'" fill="'+colorsAt(v)+'" stroke="#181927" stroke-width=".8"/>';
     if(large&&radius>6&&v<1000)dots+='<text x="'+x+'" y="'+(y+.6)+'" font-size="'+(v>=100?7:9)+'" text-anchor="middle" dominant-baseline="middle" font-weight="680" fill="#121324">'+v+'</text>';
   });
   return '<svg width="'+width+'" height="'+height+'" viewBox="0 0 '+width+' '+height+'" aria-hidden="true">'+edges+dots+(nodes.length<full.length?'<text x="'+(width-11)+'" y="'+(height-2)+'" fill="#ccc">…</text>':'')+'</svg>';
 }
 function toast(html,time=2100){
   clearTimeout(notifyTimer);const e=$('toast');e.innerHTML=html;e.hidden=false;
   notifyTimer=setTimeout(()=>e.hidden=true,time);
 }
 function stats(){
   for(const [id,x] of [['points',s.board.size],['trees',s.trees.size],['drops',s.count],['moves',s.moves.length]]){
     const e=$(id);if(e.textContent===nf(x))continue;
     e.textContent=nf(x);e.classList.remove('flash');void e.offsetWidth;e.classList.add('flash');
   }
   $('undo').disabled=!s.moves.length;$('redo').disabled=!redo.length;
   $('auto').disabled=$('step').disabled=!s.count;
   $('auto').innerHTML=icon(auto?'pause':'play',15)+(auto?'Pause':'Auto-grow');
 }
 function choose(key,x=null){
   if(!s.trees.has(key))key='V';
   selected=key;
   target=x!==null&&sites().some(o=>o.x===x)?x:(sites()[0]?.x??null);
 }
 function suggest(){
   const pick=G.best(s);
   if(s.moves.length===4&&s.trees.has(blank)&&s.targets.get(blank).some(a=>a.x===3))choose(blank,3);
   else if(s.moves.length===5&&s.targets.get('A.V')?.some(a=>a.x===35))choose('A.V',35);
   else choose(pick?.key||'V',pick?.x??null);
   manual=false;
 }
 function reason(result,t=tNow()){
   if(!result)return 'Only reached points can host a tree.';
   return {residue:'Needs a start congruent to '+t.r+' modulo '+t.mod+'.',loop:'C fixes 1. Its self-loop is folded.',duplicate:'All these branches are already here.',range:'Point '+nf(result.y||0)+' is past the board limit of '+nf(G.limit)+'.'}[result.why]||'';
 }
 function chips(key,limit=5){
   const starts=s.targets.get(key);
   if(!starts.length)return '';
   const first=starts.slice(0,limit);
   if(key===selected&&target!=null&&!first.some(o=>o.x===target))first[limit-1]=starts.find(o=>o.x===target);
   return '<div class="tags">'+first.map(o=>'<button data-site="'+o.x+'" class="'+(o.x===target&&key===selected?'active':'')+'" title="Preview at '+o.x+' · '+pl(o.n,'new point')+'">'+dot(o.x)+o.x+'</button>').join('')+(starts.length>limit?'<button data-info="'+key+'" title="See all drop sites">+'+(starts.length-limit)+'</button>':'')+'</div>';
 }
 function card(t){
   const active=t.key===selected,sites=s.targets.get(t.key).length,name=title(t);
   const last=s.moves.length>4?s.moves.at(-1):null,delta=last?.changes.get(t.key);
   const change=last?.unlocks.includes(t.key)?'<b class="fresh">NEW</b>':delta?'<b class="fresh '+(delta<0?'spent':'')+'">'+(delta>0?'+':'')+delta+'</b>':'';
   return '<div class="card'+(active?' selected':'')+'"><button class="face" data-tree="'+t.key+'" aria-pressed="'+active+'" title="'+names(t)+' · '+pl(t.n,'edge')+'"><i class="handle">'+icon('grab',15)+'</i><span class="mini">'+miniature(t)+'</span><span class="meta"><span class="name">'+name+'</span><span class="words">'+(t.leaves.length===1?'from '+t.root+' · '+pl(t.n,'step'):names(t))+'</span><span class="sites'+(!sites?' empty':'')+'">'+pl(sites,'drop site')+change+'</span></span></button><button class="icon info" aria-label="Inspect '+name+'" data-info="'+t.key+'" title="See subtrees and outputs">'+icon('info',17)+'</button>'+
     (active?'<div class="details"><div class="row">'+modInfo(t)+'<small>'+pl(t.n,'edge')+'</small></div>'+chips(t.key,innerWidth<=760?2:4)+'</div>':'')+'</div>';
 }
 function renderCollection(reset=false){
   const el=$('collection'),left=el.scrollLeft,top=el.scrollTop;
   $('letters').innerHTML=G.ops.map(op=>{
     const count=s.targets.get(op).length;
     return '<button class="letter '+op+(op===selected?' selected':'')+'" data-tree="'+op+'" aria-pressed="'+(op===selected)+'" title="Letter '+op+' · '+pl(count,'drop site')+'"><i class="op">'+op+'</i><span class="count">'+count+'</span></button>';
   }).join('');
   document.querySelectorAll('[data-tab]').forEach(e=>{e.classList.toggle('active',e.dataset.tab===tab);e.setAttribute('aria-pressed',String(e.dataset.tab===tab))});
   const q=$('query').value.trim().toUpperCase();
   let items=Array.from(s.trees.values()).filter(t=>t.n>1&&(tab==='all'||s.targets.get(t.key).length||t.key===selected)&&(!q||(t.root+''===q||t.leaves.some(w=>w.includes(q)))));
   const sorter=$('sort').value;
   if(sorter==='new')items.reverse();else items.sort((a,b)=>sorter==='uses'?s.targets.get(b.key).length-s.targets.get(a.key).length||b.n-a.n:sorter==='small'?a.n-b.n:b.n-a.n||b.leaves.length-a.leaves.length||a.root-b.root);
   if(reset||el.scrollTop<30||innerWidth<=760)items.sort((a,b)=>(b.key===selected)-(a.key===selected));
   const empty=q?'No matches in this view.':s.board.size<3?'Grow your first word.':tab==='play'?'No more playable trees.':'Your collection is empty.';
   el.innerHTML=items.slice(0,take).map(card).join('')+(items.length>take?'<button id="loadMore" class="soft moreCards">Show more</button>':'')+
     (!items.length?'<div class="emptyNote"><strong>'+empty+'</strong>'+(q?'Try a different root or switch to All trees.':s.count?'Use a single letter to add a point. Every new path and branching tree is saved here.':'You reached every point accessible inside the board.')+'</div>':'');
   el.scrollTop=reset?0:top;el.scrollLeft=reset?0:left;
 }
 function preview(){
   const t=tNow(),plan=planAt(),e=$('preview');
   let big='',line='',action='',symbol='tree';
   if(intro){
     big='Growing from 0';line='Collecting the first fork at 5…';action='<button class="soft" data-do="skip">Skip intro</button>';
   }else if(!s.count){
     big='Board complete';line=nf(s.board.size)+' points reached in '+pl(s.moves.length,'move')+'.';action='<button class="primary" data-do="restart">Play again</button>';symbol='cross';
   }else if(!plan||plan.why){
     big=describe(t).slice(0,22);line=dragged?'Drop on a ringed point.':'Choose another tree to grow.';
     action='<button class="soft" data-info="'+selected+'">Inspect</button>';
   }else{
     big='<button id="focusMove" data-info="'+selected+'" title="Inspect this tree">'+(t.n>1&&t.leaves.length===1?'Word '+t.leaves[0].slice(0,9)+(t.n>9?'…':''):describe(t))+'</button>'+icon('arrow',17)+'<span>Point '+target+'</span>';
     const cut=innerWidth<410?3:innerWidth<1020?4:6;
     line='<span class="prefix">New points</span>'+plan.added.slice(0,cut).map(out).join('')+(plan.added.length>cut?'<span>+'+(plan.added.length-cut)+'</span>':'');
     action=(sites().length>1?'<div class="cycle"><button data-do="previous" class="icon" aria-label="Previous drop site" title="Previous drop site">'+icon('prev',16)+'</button><button class="icon" data-do="next" aria-label="Next drop site" title="Next drop site">'+icon('right',16)+'</button></div>':'')+'<button class="primary" data-do="apply" title="Add '+pl(plan.added.length,'point')+' at '+target+'">Graft at '+target+icon('arrow',17)+'</button>';symbol='add';
   }
   e.innerHTML='<div class="previewSymbol">'+icon(symbol,24)+'</div><div class="previewCopy"><div class="big">'+big+'</div><div class="line">'+line+'</div></div>'+action;
   document.querySelectorAll('[data-site]').forEach(e=>e.classList.toggle('active',+e.dataset.site===target));
 }
 function render(reset=true){
   stats();renderCollection(reset);preview();field.draw();
 }
 function stop(){
   if(auto){clearInterval(auto);auto=null;stats()}
   if(intro){clearInterval(intro);intro=null;preview();field.draw()}
 }
 function move(key,x,mode='user'){
   const d=G.commit(s,key,x);if(!d)return;
   if(mode!=='redo')redo=[];
   const old=selected;
   if(mode==='intro'){choose('V',s.board.has(5)?5:1)}
   else{
     if(mode==='user'){
       const gained=d.unlocks.length,change=s.count-d.before;
       toast('<b>+'+pl(d.added.length,'point')+'</b> &nbsp;·&nbsp; +'+pl(gained,'tree')+' &nbsp;·&nbsp; '+nf(d.before)+' → '+nf(s.count)+' drops',2500);
     }
     if(mode==='user'&&manual&&s.targets.get(old)?.length&&!(key===blank&&x===3&&s.board.size===9))choose(old);else suggest();
   }
   if(!s.count)stop();
   if(mode!=='intro'){$('query').value='';take=30}
   render();field.burst(d.added);
 }
 function playIntro(instant=false){
   stop();s=G.update(G.create());redo=[];choose('V');manual=false;tab='play';
   let k=0;
   function advance(){
     if(k<opening.length){const [op,x]=opening[k++];move(op,x,'intro')}
     if(k===opening.length){stop();suggest();render()}
   }
   if(instant){while(k<opening.length)advance();return}
   intro=setInterval(advance,390);render();
 }
 function reset(){
   stop();s=G.update(G.create());redo=[];tab='play';take=30;
   $('query').value='';$('toast').hidden=true;$('searchBar').hidden=true;
   choose('V');manual=false;field.scale(1);render();
 }
 function step(){
   if(!s.count)return;
   const pick=G.best(s);
   if(!manual&&target!==null)move(selected,target,'auto');else move(pick.key,pick.x,'auto');
 }
 function toggleAuto(){
   if(auto){stop();return}
   stop();if(!s.count)return;
   manual=false;suggest();auto=setInterval(step,1180);stats();step();
 }
 function undo(){
   stop();const d=G.undo(s);if(!d)return;
   $('toast').hidden=true;redo.push(d);choose(d.key,d.x);manual=false;render();
 }
 function forward(){
   stop();const d=redo.pop();if(!d)return;
   $('toast').hidden=true;move(d.key,d.x,'redo');
 }
 function select(key,x=null){
   stop();manual=true;choose(key,x);render();
   if(!sites().length)inspect(key);
 }
 function switchSite(delta){
   stop();const a=sites();if(!a.length)return;
   target=a[(a.findIndex(o=>o.x===target)+delta+a.length)%a.length].x;preview();field.draw();
 }
 function show(title,html){
   stop();$('bubble').hidden=true;$('modalTitle').textContent=title;$('content').innerHTML=html;
   if(!$('modal').open)$('modal').showModal();$('modal').scrollTop=0;
 }
 function close(){if($('modal').open)$('modal').close()}
 function inspect(key,x=null){
   const t=s.trees.get(key);if(!t)return;
   const starts=s.targets.get(key);
   const other={duplicate:[],loop:[],range:[]};
   for(const v of s.board.keys()){
     if(v%t.mod!==t.r)continue;
     const test=G.evaluate(t,v,s.board);
     if(other[test.why])other[test.why].push(v);
   }
   const dest=x??(key===selected?target:null)??starts[0]?.x;
   const p=dest!=null?G.evaluate(t,dest,s.board):null;
   const children=[];
   for(const i of t.nodes[0].children){
     const ch=t.nodes[i],suffix=t.words.filter(w=>w.length>1&&w.startsWith(ch.word)).map(w=>w.slice(1));
     if(suffix.length&&s.trees.has(suffix.join('.')))children.push([ch.x,s.trees.get(suffix.join('.'))]);
   }
   const subwords=t.leaves.map(w=>[t.root,s.trees.get([...w].map((_,i)=>w.slice(0,i+1)).join('.'))]).filter(([x,m])=>m&&m.key!==key);
   const nested=[...children,...subwords];
   const figures=miniature(t,128,119)+(p?.added?icon('arrow',22)+miniature(t,128,119,p.values):'');
   let html='<div class="inspectFig">'+figures+'</div><div class="row"><strong>'+pl(t.n,'edge')+' · '+nf(t.leaves.length)+' '+(t.leaves.length===1?'leaf':'leaves')+'</strong>'+modInfo(t)+'</div>';
   html+='<p>Certified at '+t.root+'. '+(t.k?'The most A and C steps on one branch is '+t.k+'. The whole tree fits this residue class.':'Only V steps. Every input passes the arithmetic test.')+'</p>';
   if(starts.length){
     html+='<h3>'+pl(starts.length,'drop site')+'</h3><div class="tags">'+starts.map(o=>'<button data-dest="'+o.x+'" data-key="'+key+'" class="'+(o.x===dest?'active':'')+'">'+dot(o.x)+o.x+'</button>').join('')+'</div>';
     html+='<button class="primary" data-place="'+dest+'" data-key="'+key+'">Graft at '+dest+' · +'+pl(p.added.length,'point')+'</button>';
   }else html+='<p>No reached start adds points within this board yet.</p>';
   const covered=other.duplicate.length;
   html+='<details class="other"><summary>'+nf(covered)+' complete '+(covered===1?'copy':'copies')+' already on the board</summary>';
   for(const [id,caption] of [['duplicate','Already present'],['loop','Folded at 1'],['range','Beyond this board']])if(other[id].length)
     html+='<p><strong>'+caption+'</strong></p><div class="tags">'+other[id].sort((a,b)=>a-b).map(v=>'<button data-point="'+v+'">'+dot(v)+v+'</button>').join('')+'</div>';
   html+='</details>';
   if(nested.length){
     html+='<h3>Inside this tree</h3><div class="nested">'+nested.map(([v,m])=>'<button data-info="'+m.key+'" title="'+names(m)+'">'+miniature(m,41,43)+(m.leaves.length>1?'Tree at '+v:names(m).slice(0,13))+'</button>').join('')+'</div>';
   }
   if(starts.length)html+='<button class="soft" style="margin-left:0" data-pick="'+key+'" data-at="'+dest+'">Select on board</button>';
   html+='<h3>Every prefix</h3><table><thead><tr><th>Word</th><th>From '+t.root+'</th>'+(p?.added?'<th>From '+dest+'</th>':'')+'</tr></thead><tbody>'+t.nodes.map((n,i)=>'<tr><td><code>'+(n.word||'∅')+'</code></td><td>'+out(n.x)+'</td>'+(p?.added?'<td>'+out(p.values[i])+(s.board.has(p.values[i])?'':' +')+'</td>':'')+'</tr>').join('')+'</tbody></table>';
   if(t.n>=48)html+='<p>The miniature shows the first 48 vertices. The table includes every vertex.</p>';
   show(describe(t),html);
 }
 function point(v){
   const a=s.board.get(v),t=G.at(s,v);
   if(!a)return;
   let html='<p>'+out(v)+' &nbsp; '+phase(v)+' · residue '+v%3+' modulo 3</p><h3>Word from 0</h3><code>'+(a.word||'∅')+'</code>';
   let chain=[],u=v;
   while(u!==null){chain.unshift(out(u));u=s.board.get(u).parent}
   html+='<div class="callout">'+chain.join(' → ')+'</div>';
   if(t)html+='<h3>Subtree here</h3><div class="nested"><button data-info="'+t.key+'">'+miniature(t,63,59)+pl(t.n,'edge')+' · '+pl(s.targets.get(t.key).length,'drop site')+'</button></div>';
   html+='<h3>Single steps</h3>';
   for(const op of G.ops){
     const y=G.step(v,op);if(y===null)continue;
     const test=G.evaluate(s.trees.get(op),v,s.board);
     html+='<div class="logEntry"><strong>'+op+' → '+y+'</strong> '+(test.why?'<small>'+reason(test,s.trees.get(op))+'</small>':'<button class="soft" data-place="'+v+'" data-key="'+op+'">Add '+y+'</button>')+'</div>';
   }
   show('Point '+v,html);
 }
 function history(){
   const moves=s.moves.map((d,i)=>'<div class="logEntry"><div class="row"><strong>'+(i+1)+'. '+describe(s.trees.get(d.key))+' → '+d.x+'</strong><b>+'+d.added.length+' '+(d.added.length===1?'point':'points')+'</b></div><small>'+d.added.map(out).join(' &nbsp; ')+'</small><small>'+pl(d.unlocks.length,'new tree')+' · '+d.before+' → '+(s.moves[i+1]?.before??s.count)+' legal drops</small>'+(d.unlocks.length?'<details><summary>New trees</summary><div class="nested">'+d.unlocks.map(k=>'<button data-info="'+k+'">'+names(s.trees.get(k)).slice(0,28)+'</button>').join('')+'</div></details>':'')+'</div>').reverse().join('');
   show('Move history',moves||'<p>Start by placing V at 0.</p>');
 }
 function help(){
   show('How to play',`
    <h3>Grow a tree from 0</h3>
    <p>Drag a letter or a saved tree onto a ringed point. You can also select a tree, choose a point and press <strong>Graft</strong>. Hollow circles preview the new points. A drop copies the whole tree and keeps the original.</p>
    <div class="callout"><strong>Try the first fork</strong>@@fork.svg@@<p>From 0, <code>VVA</code> and <code>VVV</code> end at 3 and 21. Drop this tree at 3. It grows through 13 and 53 to 35 and 213. The little <code>A · V</code> fork at 5 now fits 35.</p><button class="soft" style="margin-left:0" data-do="intro">Replay opening</button></div>
    <h3>Collect and reuse</h3>
    <p>Each move saves the changed subtrees all the way back to 0, plus new words along the path. Identical sets of words share a card. Earlier versions stay in <strong>All trees</strong>. Use the information icon to explore smaller trees and compare outputs.</p>
    <p>Drag a reached point with children to copy its current subtree. Click a point outside the rings to inspect its word. A green number shows how many extra drop sites a tree has gained since your last move. The history lists each tree you collected.</p>
    <h3>Read the colours</h3>
    <p>V is always legal and runs straight down. A and C are the two dotted X moves. Words run from left to right.</p>
    <div class="callout">
      <div class="helpRow"><b>V</b><span>Every start</span><span class="math">4<i>x</i> + 1</span></div>
      <div class="helpRow"><b>A</b><span><i class="pip A"></i>2 mod 3</span><span class="math">(2<i>x</i> − 1) / 3</span></div>
      <div class="helpRow"><b>C</b><span><i class="pip C"></i>1 mod 3</span><span class="math">(4<i>x</i> − 1) / 3</span></div>
      <div class="helpRow"><b>B</b><span><i class="pip B"></i>0 mod 3</span><span>V only</span></div>
    </div>
    <h3>Why does the whole tree fit?</h3>
    <p>Let <i>k</i> be the largest number of X steps on any one branch. If a tree works at <i>r</i>, its words are legal exactly at <span class="math"><i>x</i> ≡ <i>r</i> (mod 3<sup><i>k</i></sup>)</span>. A V multiplies differences by four. Each X consumes one factor of three. A longest branch needs all <i>k</i> factors, and that covers every shorter requirement.</p>
    <p><strong>Legal drops</strong> counts tree and reached-start pairs that add at least one point. Shared edges count once. The fixed loop C(1) = 1 is folded. The first V takes 0 to 1, then all values are odd.</p>
    <h3>The binary board</h3>
    <p>Row <i>n</i> holds the 2<sup><i>n</i></sup> integers from 2<sup><i>n</i></sup> − 1 through 2<sup><i>n</i>+1</sup> − 2. Positions within each row keep V vertical. Thin grey branches show the binary grid. A grey point is unreached in this game.</p>
    <p>The board expands through row 10. Every intermediate result must fit between 0 and 2,046. Completion means every point reachable inside that window has been found.</p>
    <p>Scroll to zoom and drag empty space to pan. Use the arrow keys to browse drop sites, Enter to graft, Space to grow automatically, and ⌘/Ctrl Z to undo.</p>`);
 }
 function hideBubble(){field.hover(null);$('bubble').hidden=true}
 function bubble(v,clientX,clientY){
   const b=$('bubble');if(v===null){hideBubble();return}
   const node=s.board.get(v),a=node?planAt(v):null;
   let html=node?dot(v)+'<b>'+v+' · '+phase(v)+'</b><code>'+(node.word||'Root 0')+'</code>':'<b>'+v+'</b> · unreached';
   if(a?.added)html+='<span>Graft here · +'+pl(a.added.length,'point')+'</span>';
   else if(node)html+='<span>'+reason(a)+'</span>'+(G.at(s,v)?'Drag to copy this subtree.':'Click to inspect.');
   b.innerHTML=html;b.hidden=false;
   const box=b.getBoundingClientRect();
   b.style.left=Math.max(6,Math.min(innerWidth-box.width-8,clientX+16))+'px';
   b.style.top=Math.max(5,Math.min(innerHeight-box.height-8,clientY-box.height-13))+'px';
   field.hover(v);
 }
 function hit(e,strict=false){
   const b=$('board').getBoundingClientRect();
   if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)return null;
   return field.hit(e.clientX-b.left,e.clientY-b.top,e.pointerType!=='mouse',strict);
 }
 function endGesture(){
   $('ghost').hidden=true;action=null;dragged=null;source=null;hideBubble();field.draw();
 }
 function down(e){
   if(e.button!==0||action||$('modal').open)return;
   const face=e.target.closest('[data-tree]'),board=e.target===$('board');
   if(!face&&!board)return;
   if(auto||intro)stop();
   const v=board?hit(e,true):null;
   action={id:e.pointerId,x:e.clientX,y:e.clientY,v,board,face,key:face?.dataset.tree||(v!=null?G.at(s,v)?.key:null),cam:field.cam(),startTarget:target,startKey:selected,startManual:manual};
   if(board||face?.classList.contains('letter')||e.target.closest('.handle'))e.preventDefault();
 }
 function motion(e){
   if(!action){
     if(e.target===$('board')&&e.pointerType!=='touch'&&!intro&&!auto&&!$('modal').open){
       const v=hit(e);$('board').style.cursor=v!==null&&s.board.has(v)?'pointer':field.cam().zoom>1?'grab':'default';
       if(v!==null&&sites().some(o=>o.x===v)&&target!==v){target=v;preview();field.draw()}
       bubble(v,e.clientX,e.clientY);
     }else if(!$('bubble').hidden)hideBubble();
     return;
   }
   if(e.pointerId!==action.id)return;
   const ax=e.clientX-action.x,ay=e.clientY-action.y;
   if(!action.moved&&Math.hypot(ax,ay)<(e.pointerType==='touch'?8:5))return;
   if(!action.moved){
     action.moved=true;
     if(action.key){
       if(document.body?.setPointerCapture){try{document.body.setPointerCapture(e.pointerId)}catch{}}
       manual=true;dragged=action.key;source=action.v;
       choose(action.key);action.defaultSite=target;
       $('ghost').innerHTML=miniature(tNow(),40,37)+describe(tNow()).slice(0,19);$('ghost').hidden=false;
       renderCollection();preview();field.draw();
     }
   }
   if(dragged){
     const x=hit(e,true),valid=sites().some(o=>o.x===x);
     const next=valid?x:x===null?action.defaultSite:null;
     if(target!==next){target=next;preview();field.draw()}
     $('ghost').style.left=Math.min(e.clientX,innerWidth-190)+'px';
     $('ghost').style.top=Math.min(e.clientY,innerHeight-70)+'px';
     bubble(x,e.clientX,e.clientY);
   }else if(action.board){
     field.pan(action.cam.dx+ax,action.cam.dy+ay);hideBubble();
   }
   if(e.cancelable)e.preventDefault();
 }
 function up(e){
   if(!action||action.id!==e.pointerId)return;
   const {v,board,moved,key,face,startKey,startTarget,startManual}=action;
   if(dragged){
     const x=hit(e,true),valid=sites().some(o=>o.x===x);
     endGesture();
     if(valid)move(key,x);
     else{
       const error=x===null?'Drop on a ringed point.':reason(planAt(x));
       choose(startKey,startTarget);manual=startManual;render(false);toast(error);
     }
   }else{
     endGesture();
     if(moved)return;
     if(board&&v!==null){
       if(sites().some(o=>o.x===v))move(selected,v);
       else point(v);
     }else if(face&&key)select(key);
   }
 }
 function cancel(){
   if(action){choose(action.startKey,action.startTarget);manual=action.startManual;endGesture();render(false)}
 }
 document.addEventListener('pointerdown',down);
 window.addEventListener('pointermove',motion,{passive:false});
 window.addEventListener('pointerup',up);
 window.addEventListener('pointercancel',cancel);window.addEventListener('blur',cancel);
 $('board').addEventListener('pointerleave',hideBubble);
 $('board').addEventListener('wheel',e=>{
   e.preventDefault();hideBubble();
   const r=$('board').getBoundingClientRect();
   field.scale(field.cam().zoom*Math.exp(-e.deltaY*(e.ctrlKey?.012:.002)),e.clientX-r.left,e.clientY-r.top);
 },{passive:false});
 $('board').addEventListener('dblclick',e=>{if(hit(e,true)===null)field.scale(1)});
 $('more').onclick=()=>field.scale(field.cam().zoom*1.35);
 $('less').onclick=()=>field.scale(field.cam().zoom/1.35);
 $('fit').onclick=$('scale').onclick=()=>field.scale(1);
 $('auto').onclick=toggleAuto;$('step').onclick=()=>{stop();step()};
 $('undo').onclick=undo;$('redo').onclick=forward;$('reset').onclick=reset;
 $('history').onclick=history;$('help').onclick=help;
 $('close').onclick=close;
 $('sort').onchange=()=>{stop();take=30;renderCollection(true)};
 $('searchBtn').onclick=()=>{stop();$('searchBar').hidden=false;$('query').focus()};
 $('closeSearch').onclick=()=>{$('query').value='';$('searchBar').hidden=true;renderCollection(true)};
 $('query').oninput=()=>{take=30;renderCollection(true)};
 $('modal').onclick=e=>{if(e.target===$('modal')){
   const r=$('modal').getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)close();
 }};
 document.addEventListener('click',e=>{
   const b=e.target.closest('button');if(!b)return;
   const d=b.dataset;
   if(d.tree&&e.detail===0)select(d.tree);
   else if(d.tab){stop();tab=d.tab;take=30;renderCollection(true)}
   else if(d.info)inspect(d.info);
   else if(d.point!=null)point(+d.point);
   else if(d.dest!=null)inspect(d.key,+d.dest);
   else if(d.pick){close();select(d.pick,+d.at)}
   else if(d.place!=null){close();manual=false;choose(d.key,+d.place);move(d.key,+d.place)}
   else if(d.site!=null){stop();target=+d.site;preview();field.draw()}
   else if(b.id==='loadMore'){take+=30;renderCollection()}
   else if(d.do==='skip'||d.do==='intro'){close();reset();playIntro(d.do==='skip')}
   else if(d.do==='apply'){stop();if(target!==null)move(selected,target)}
   else if(d.do==='previous'||d.do==='next')switchSite(d.do==='next'?1:-1);
   else if(d.do==='restart')reset();
 });
 window.addEventListener('keydown',e=>{
   if($('modal').open||e.target.matches('input,select'))return;
   if(e.key==='Escape'){cancel();stop();hideBubble();return}
   if(e.key.toLowerCase()==='z'&&(e.ctrlKey||e.metaKey)){e.preventDefault();e.shiftKey?forward():undo();return}
   if(e.target.closest('button')&&(e.key===' '||e.key==='Enter'))return;
   if(e.key===' '){e.preventDefault();toggleAuto()}
   if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();switchSite(e.key==='ArrowRight'?1:-1)}
   if(e.key==='Enter'&&target!=null){stop();move(selected,target)}
   if(['v','a','c'].includes(e.key)&&!e.metaKey&&!e.ctrlKey)select(e.key.toUpperCase());
 });
 document.addEventListener('visibilitychange',()=>{if(document.hidden&&auto)stop()});
 new ResizeObserver(()=>field.resize()).observe($('board'));
 window.addEventListener('resize',()=>{preview();renderCollection()});
 field.resize();field.scale(1);
 playIntro(matchMedia('(prefers-reduced-motion: reduce)').matches);
})();
