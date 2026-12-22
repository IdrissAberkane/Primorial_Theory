(()=>{
  const lab=document.getElementById('records-lab');
  if(!lab)return;
  const [primes,tails,order,alphabet]=JSON.parse(document.getElementById('records-data').textContent);
  const el=id=>lab.querySelector('#rec-'+id);
  const n=order.length/2, gamma=0.5772156649015329;
  const logSize=[0],logGain=[0],members=tails.map(()=>[]);
  const group=new Uint16Array(n+1), place=new Uint16Array(n+1);
  primes.forEach(p=>{
    logSize.push(logSize.at(-1)+Math.log(p));
    logGain.push(logGain.at(-1)+Math.log1p(1/p));
  });
  // Each pair gives a tail. Its occurrences in integer order have successive widths.
  for(let rank=1;rank<=n;rank++){
    const i=alphabet.indexOf(order[2*rank-2])*64+alphabet.indexOf(order[2*rank-1]);
    group[rank]=i;
    place[rank]=members[i].length;
    members[i].push(rank);
  }
  const width=r=>tails[group[r]][1]+place[r];
  function score(r){
    if(r<3)return null;
    const [t,,,v]=tails[group[r]], k=width(r);
    return logGain[k]+Math.log(v)-Math.log(Math.log(logSize[k]+Math.log(Number(t))));
  }
  const fmt=x=>x===null?'Undefined':x.toFixed(9).replace('-','−');
  function plot(r){
    const low=Math.max(3,Math.min(n-16,r-8));
    const vals=Array.from({length:17},(_,j)=>score(low+j));
    const a=Math.min(...vals),b=Math.max(...vals), area=el('plot');
    area.replaceChildren();
    vals.forEach((v,j)=>{
      const key=document.createElement('button');
      key.type='button';
      key.dataset.rec=low+j;
      key.title='Rank '+(low+j)+' · '+fmt(v);
      key.setAttribute('aria-label',key.title);
      if(low+j===r)key.setAttribute('aria-current','true');
      key.style.setProperty('--pos',(5+90*(v-a)/(b-a||1))+'%');
      area.append(key);
    });
    el('axis').textContent='Ranks '+low+'–'+(low+16)+' · F from '+fmt(a)+' to '+fmt(b);
  }
  let rank=95;
  function show(r){
    rank=Math.max(1,Math.min(n,Math.round(r)));
    const [t,l,h]=tails[group[rank]], k=width(rank), v=score(rank);
    el('rank').value=el('slider').value=rank;
    el('prev').disabled=rank===1;
    el('next').disabled=rank===n;
    el('left').disabled=k===l;
    el('right').disabled=k===h;
    el('prime').textContent=primes[k-1]||'None';
    el('width').textContent=k;
    el('t').textContent=t;
    el('score').textContent=fmt(v);
    el('gap').textContent=fmt(v===null?null:gamma-v);
    el('run').textContent=l===h?'This residual wins only at width '+l+' in the census.':
      'This residual wins at widths '+l+' through '+h+' in the census. This is win '+(k-l+1)+' of '+(h-l+1)+'.';
    const delta=rank<n?width(rank+1)-k:null;
    el('compare').textContent=delta===null?'Last record in the census.':
      'At rank '+(rank+1)+' the width '+(delta===0?'stays at '+k:(delta>0?'rises':'falls')+' by '+Math.abs(delta)+' to '+(k+delta))+
      (v===null?'.':'. The score '+(score(rank+1)>v?'rises':'falls')+' to '+fmt(score(rank+1))+'.');
    plot(rank);
  }
  lab.addEventListener('click',e=>{
    const jump=e.target.closest('button[data-rec]');
    if(!jump)return;
    const focusBack=jump.parentNode===el('plot');
    show(Number(jump.dataset.rec));
    if(focusBack)el('plot').querySelector('[aria-current]').focus({preventScroll:true});
  });
  el('rank').onchange=e=>show(e.target.valueAsNumber||rank);
  el('slider').oninput=e=>show(e.target.valueAsNumber);
  el('prev').onclick=()=>show(rank-1);
  el('next').onclick=()=>show(rank+1);
  el('left').onclick=()=>show(members[group[rank]][place[rank]-1]);
  el('right').onclick=()=>show(members[group[rank]][place[rank]+1]);
  show(rank);
  lab.hidden=false;
})();
