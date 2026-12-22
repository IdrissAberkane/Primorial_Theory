(() => {
  'use strict';
  const id = s => document.getElementById('pr-'+s);
  const number = new Intl.NumberFormat('en');
  const fmt = n => number.format(n);
  const cost = (hits,total) => hits ? Math.log2(total/hits).toFixed(2)+' bits' : '∞';
  const period=30030;
  const early=new Uint16Array(period+91),late=new Uint16Array(period+91);
  const strike=n=>[2,3,5,7,11,13].find(q=>!(n%q)||!((n+2)%q))||0;
  for(let i=0;i<early.length-1;i++){
    const q=strike(i);
    early[i+1]=early[i]+Number(!q||q>7);
    late[i+1]=late[i]+Number(!q);
  }
  let groups, h;
  function bar(label,n,total){
    const row=document.createElement('div'),count=document.createElement('b');
    const track=document.createElement('span'), fill=document.createElement('i');
    fill.style.width=100*n/total+'%';
    track.append(fill); count.textContent=fmt(n);
    row.append(String(label),track,count);
    return row;
  }
  function select(key){
    for(const b of id('early').children)
      b.setAttribute('aria-pressed',String(b.value===String(key)));
    const g=groups.get(key), hits=g.hist[0]||0;
    id('late').replaceChildren(...Array.from({length:g.hist.length},
      (_,j)=>bar(j,g.hist[j]||0,g.n)));
    id('caption').textContent=fmt(hits)+' of '+fmt(g.n)+' empty. Conditional price '+cost(hits,g.n)+'.';
    const u=g.first;
    id('example').textContent='First start with the fewest survivors in this group is '+fmt(u)+
      '. Window '+fmt(u)+' – '+fmt(u+h-1)+'.';
    const chips=id('sites'); chips.replaceChildren();
    for(let i=u;i<u+h;i++){
      const q=strike(i);
      if(q>0 && q<=7)continue;
      const chip=document.createElement('span');
      chip.textContent=fmt(i)+(q?' → '+q:' ✓');
      if(!q)chip.className='pr-pass';
      chips.append(chip);
    }
    if(!chips.children.length)chips.textContent='Every pair was already struck by 7 or earlier.';
  }
  function update(){
    h=Number(id('length').value);
    groups=new Map();
    function add(key,n,u){
      let g=groups.get(key);
      if(!g){g={n:0,hist:[],low:Infinity};groups.set(key,g)}
      g.n++;g.hist[n]=(g.hist[n]||0)+1;
      if(n<g.low){g.first=u;g.low=n}
    }
    for(let u=0;u<period;u++){
      const a=early[u+h]-early[u],n=late[u+h]-late[u];
      add(-1,n,u); add(a,n,u);
    }
    const empty=groups.get(-1).hist[0]||0;
    id('mean').textContent=(h*late[period]/period).toFixed(3);
    id('void').textContent=fmt(empty)+' / '+fmt(period);
    id('cost').textContent=cost(empty,period);
    id('h').textContent=h;
    for(const b of id('lab').querySelectorAll('[data-pr]'))
      b.setAttribute('aria-pressed',String(+b.dataset.pr===h));
    const host=id('early'); host.replaceChildren();
    for(const j of [...groups.keys()].sort((a,b)=>a-b)){
      const n=groups.get(j).n, b=document.createElement('button');
      b.type='button'; b.value=String(j);
      b.setAttribute('aria-label',(j<0?'All starts':j+' survivors through seven')+', '+fmt(n)+' starts');
      b.append(bar(j<0?'All':j,n,period));
      b.addEventListener('click',()=>select(j)); host.append(b);
    }
    select(-1);
  }
  id('length').addEventListener('input',update);
  for(const b of id('lab').querySelectorAll('[data-pr]'))
    b.addEventListener('click',()=>{id('length').value=b.dataset.pr;update()});
  update(); id('lab').hidden=false;
})();
