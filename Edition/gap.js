(() => {
  'use strict';
  const id = s => document.getElementById('gap-'+s);
  const vectors = JSON.parse(id('data').textContent);
  const axes = [2,3,5,7];
  const K = Array.from({length:210}, (_,i) =>
    BigInt((i===0?210:0)-axes.reduce((a,p)=>a*(i%p===0?p-1:-1),1)));
  function fraction(n,d){
    let u=n,v=d;
    while(v)[u,v]=[v,u%v];
    return v===0n && d===u ? String(n/u) : String(n/u)+' / '+String(d/u);
  }
  function show(L){
    id('size').value=L;
    id('length').textContent=L;
    const word=vectors[Math.max(0,L-42)].map(BigInt);
    while(word.length<210-L)word.push(0n);
    const total=word.reduce((x,y)=>x+y);
    const prices=word.map((_,i)=>word.reduce((a,x,j)=>a+x*K[(210+i-j)%210],0n));
    const h=prices.reduce((a,x)=>x<a?x:a);
    if(!word.every((x,j)=>x>=0n && (!x || prices[j]===h)) || total<=0n || h<total)
      throw Error('Invalid arc certificate for length '+L);
    const visible=fraction(h-total,total);
    id('cost').textContent=visible;
    id('sites').textContent=L===0?'All sites available':'Gap from '+word.length+' to 209';
    const largest=word.reduce((a,x)=>x>a?x:a);
    const peak=Number(largest);
    id('mask').setAttribute('x',4*word.length);
    id('mask').setAttribute('width',4*L);
    id('bars').setAttribute('d',word.map((x,i)=>'M'+4*i+' 144v-'+(138*Number(x)/peak).toFixed(2)+'h3.5V144Z').join(''));
    id('alt').textContent=word.filter(x=>x>0n).length+' occupied positions. Total weight '+total+'. Largest weight '+largest+'.';
    id('faces').replaceChildren(...axes.map(p=>{
      const q=210/p, a=Array(q).fill(0n);
      word.forEach((v,j)=>a[j%q]+=v);
      const n=BigInt(q)*a.reduce((s,x)=>s+x*x,0n)-total*total;
      const row=document.createElement('span'), entry=document.createElement('b');
      entry.textContent=(Number(n)/Number(total*total)).toLocaleString('en',{maximumSignificantDigits:5});
      row.append('Mod '+q,entry);
      return row;
    }));
    id('verify').textContent='Total T = '+total+'. Minimum h = '+h+' over '+word.length+' available sites. Every positive weight attains that minimum. The exact cost is (h − T) / T.';
    id('weights').textContent=word.join(', ');
  }
  id('size').addEventListener('input',e=>show(Number(e.target.value)));
  id('lab').querySelectorAll('[data-gap]').forEach(b=>b.addEventListener('click',()=>show(Number(b.dataset.gap))));
  show(43);
  id('lab').hidden=false;
})();
