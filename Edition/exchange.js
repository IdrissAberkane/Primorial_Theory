(()=>{
'use strict';
const byId=id=>document.getElementById(id);
const panel=byId('ex-wheel');
if(!panel)return;
const Q=[7,11,13,17];
const E=Array.from({length:45},(_,j)=>6*(4+j)).filter(x=>![1,4].includes(x%5));
const controls=Q.map(q=>{
  const label=document.createElement('label');
  label.textContent='Prime '+q;
  const select=document.createElement('select');
  select.id='ex-phase-'+q;
  for(let t=0;t<q;t++)select.add(new Option('t = '+t,t));
  select.addEventListener('change',render);
  label.append(select);
  byId('ex-controls').append(label);
  return select;
});
function hit(x,t,q){const u=(x-t)%q;return u===1||u===q-1;}
function outcome(x,ts){return Q.find((q,i)=>hit(x,ts[i],q));}
function render(){
  const ts=controls.map(sel=>Number(sel.value));
  const physical=ts.every(t=>t===0);
  const hits=Q.map((q,i)=>E.filter(x=>hit(x,ts[i],q)).length);
  const kept=E.filter(x=>!outcome(x,ts));
  const floor=Math.max(0,E.length-hits.reduce((a,b)=>a+b,0));
  byId('ex-score').textContent=(physical?'Physical count · '+kept.length+' twin pairs':'Shifted mask · '+kept.length+' passing centres')+' · Union bound guarantees '+floor;
  byId('ex-grid').replaceChildren(...E.map(x=>{
    const prime=outcome(x,ts);
    const site=document.createElement('div'),word=document.createElement('span');
    site.textContent=x;
    word.textContent=prime?'hit by '+prime:'passes';
    if(!prime)site.className='ex-pass';
    site.append(word);
    return site;
  }));
  byId('ex-explain').textContent='Strike counts on the initial 27 centres are '+hits.join(', ')+'. The grid shows only the first strike at each site. '+(physical?'Each passing centre gives two prime neighbours.':'Use the physical origin to test primality.');
}
function show(ts){controls.forEach((s,i)=>s.value=String(ts[i]));render();}
byId('ex-origin').onclick=()=>show([0,0,0,0]);
let minimum;
byId('ex-least').onclick=()=>{
  if(!minimum){
    let best=Infinity;
    function scan(i,ts,remaining){
      if(i===Q.length){
        if(remaining.length<best){best=remaining.length;minimum=ts.slice();}
        return;
      }
      for(let t=0;t<Q[i];t++){
        ts[i]=t;
        scan(i+1,ts,remaining.filter(x=>!hit(x,t,Q[i])));
      }
    }
    scan(0,[],E);
  }
  show(minimum);
};
render();
panel.hidden=false;
})();
