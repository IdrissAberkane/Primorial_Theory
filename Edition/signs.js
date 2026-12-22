(() => {
  'use strict';
  const lab=document.getElementById('signs-lab');
  if(!lab) return;
  const get=id=>document.getElementById('sg-'+id);
  const labels=lab.querySelectorAll('[data-sg]');
  const pass=x=>x%3!==0 && x%5!==0;
  const rows=Array.from({length:15},(_,u)=>{
    const terms=[9,7,23].map(x=>x+16*u);
    const [a,b,c]=terms.map(x=>Number(pass(x)));
    return {u,terms,i:a,j:b+c};
  });
  let L=1, shift=0;
  // Each record contains BOTH observations at u. Reflection changes a label only.
  const record=({u,i,j})=>[u%L,i,(14-u)%L,j];
  const swap=([r,i,s,j])=>[s,j,r,i];
  const describe=([r,i,s,j])=>L===1?'('+i+', '+j+')':
    '(label '+r+', count '+i+') and (label '+s+', count '+j+')';
  const buttons=rows.map(({u,i,j})=>{
    const button=document.createElement('button'), counts=document.createElement('b');
    button.type='button';
    button.setAttribute('aria-label','Shift '+u+', plus '+i+', minus '+j);
    counts.textContent='('+i+', '+j+')';
    button.append('u = '+u,counts);
    button.addEventListener('click',()=>{shift=u;show();});
    get('shifts').append(button);
    return button;
  });
  function show(){
    labels.forEach(button=>button.setAttribute('aria-pressed',String(Number(button.dataset.sg)===L)));
    buttons.forEach((button,u)=>button.setAttribute('aria-pressed',String(u===shift)));
    const hist=new Map();
    for(const row of rows){
      const key=record(row).join(',');
      hist.set(key,(hist.get(key)||0)+1);
    }
    // Sum the minimum multiplicity once per distinct original record.
    const count=r=>hist.get(r.join(','))||0;
    let matched=0;
    for(const [key,n] of hist) matched+=Math.min(n,count(swap(key.split(','))));
    const lost=rows.length-matched;
    let a=lost,b=rows.length;
    while(b) [a,b]=[b,a%b];
    get('match').textContent=String(matched);
    get('loss').textContent=String(lost);
    get('tv').textContent=(lost/a)+'/'+(rows.length/a);
    const row=rows[shift], r=record(row);
    const [plus,minus,extra]=row.terms.map(x=>x+(pass(x)?' passes':' fails'));
    get('terms').textContent='At shift '+shift+' the plus value '+plus+
      '. On the minus row '+minus+' and '+extra+'.';
    get('record').textContent='The record '+describe(r)+' occurs '+count(r)+
      ' time'+(count(r)===1?'':'s')+' before the exchange and '+count(swap(r))+' after it.';
  }
  labels.forEach(button=>button.addEventListener('click',()=>{
    L=Number(button.dataset.sg);
    show();
  }));
  show();
  lab.hidden=false;
})();
