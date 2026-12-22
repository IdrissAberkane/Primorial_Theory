(() => {
  'use strict';
  const id = s => document.getElementById(s);
  const number = n => new Intl.NumberFormat('en').format(n);
  const primeAxes=[2,3,5,7];
  const pass = x => primeAxes.every(p => x%p && (x+2)%p);
  const totals=[0];
  for(let i=0;i<210;i++) totals.push(totals[i]+Number(pass(i)));
  const sum=end=>15*Math.floor(end/210)+totals[end%210];
  const count=(a,h)=>sum(a+h)-sum(a);
  const faces=Array.from({length:14},(_,j)=>{
    const primes=primeAxes.filter((_,k)=>(j+1)&(1<<k)), sums=[0];
    for(let n=0;n<210;n++)sums.push(sums[n]+Number(primes.every(p=>n%p&&(n+2)%p)));
    const prefix=x=>sums[210]*Math.floor(x/210)+sums[x%210];
    return {name:primes.join(' · '),sector:primes.length,
      delta:(a,L)=>210*(prefix(a+L)-prefix(a))-L*sums[210]};
  }).sort((u,v)=>u.sector-v.sector);
  function projections(a,L){
    const table=id('lab-projections');
    const errors=faces.map(f=>f.delta(a,L));
    const maximum=Math.max(...errors.map(Math.abs));
    const attaining=faces.filter((_,j)=>Math.abs(errors[j])===maximum).map(f=>f.name);
    id('lab-max').textContent=maximum?'Largest error  '+fraction(maximum,210)+'  on  '+attaining.join('  /  '):'Every proper test matches its mean.';
    table.replaceChildren();
    faces.forEach((f,j)=>{
      const row=document.createElement('div'), label=document.createElement('span');
      label.textContent=f.name;
      const bar=document.createElement('meter');
      bar.min=0;bar.max=maximum||1;bar.value=Math.abs(errors[j]);
      bar.setAttribute('aria-label','Absolute error on '+f.name+' relative to maximum');
      const val=document.createElement('span');
      val.textContent=(errors[j]>0?'+':'')+fraction(errors[j],210);
      if(Math.abs(errors[j])===maximum)row.className='worst';
      row.append(label,bar,val);table.append(row);
    });
    return maximum;
  }
  function census(a,L,hits,maximum){
    const base=Array.from({length:L},(_,i)=>a+i).filter(n=>n%6===5);
    const adding=p=>base.filter(n=>n%p && (n+2)%p);
    const list=xs=>xs.length?xs.join(', '):'none';
    id('lab-overlap').textContent='The tests at 2 and 3 leave '+base.length+
      (base.length===1?' candidate. Adding 5 leaves ':' candidates. Adding 5 leaves ')+list(adding(5))+'. Adding 7 instead leaves '+
      list(adding(7))+'. The intersection contains '+hits+(hits===1?' start.':' starts.');
    // Measure both conditions on the same 210 placements, in units of 1/210.
    const same=[];
    for(let b=0;b<210;b++){
      if(count(b,L)===hits) same.push(Math.max(...faces.map(f=>Math.abs(f.delta(b,L)))));
    }
    const best=Math.min(...same), attaining=same.filter(x=>x===best).length;
    id('lab-trace').textContent='Of 210 placements, '+same.length+' give this hit count. '+
      'Among them, '+attaining+' minimize the largest error on a smaller test. '+
      'The minimum is '+fraction(best,210)+'. This window gives '+fraction(maximum,210)+'.';
  }
  function fraction(n,d){
    const gcd=(a,b)=>b?gcd(b,a%b):a;
    const g=gcd(Math.abs(n),d);
    return (n<0?'−':'')+Math.abs(n/g)+(g===d?'':'/'+(d/g));
  }
  function draw(){
    const a=+id('lab-start').value,L=+id('lab-length').value;
    const hits=count(a,L);
    const voids=Array.from({length:210},(_,j)=>count(j,L)).filter(x=>!x).length;
    const label=(k,str)=>{id('lab-'+k).textContent=str};
    label('n',a);label('h',L);label('mean',fraction(L,14));label('def',fraction(14*hits-L,14));
    label('count',hits);label('void',voids+' / 210');
    census(a,L,hits,projections(a,L));
    for(let i=0;i<2;i++){
      const lo=a+i*L, strip=id('lab-s'+(i+1)), positions=[];
      strip.replaceChildren();
      for(let x=lo;x<lo+L;x++){
        const mark=document.createElement('i');
        if(pass(x)){mark.className='ok';positions.push(x)}
        mark.title=x+(pass(x)?' passes':' excluded');
        strip.append(mark);
      }
      label(i?'right':'left',lo+' – '+(lo+L-1));
      label(i?'second':'first',positions.length?'Hits at '+positions.join(', '):'No hits');
    }
    const rows=id('lab-steps');rows.replaceChildren();
    let value=0;
    for(let j=0;j<6;j++){
      const h=L*2**j,x=count(a,h),y=count(a+h,h),c=x-y;
      value+=c*2**(5-j);
      const row=document.createElement('div');
      row.textContent='Length '+number(h)+'   ·   '+x+' − '+y+' = '+c+'   ·   weighted '+fraction(c,2**(j+1));
      rows.append(row);
    }
    label('note','Weighted sum '+fraction(value,64)+'. Remaining term '+fraction((14*hits-L)*64-14*value,14*64)+'. Together they give '+fraction(14*hits-L,14)+'.');
  }
  ['lab-start','lab-length'].forEach(k=>id(k).addEventListener('input',draw));
  document.querySelectorAll('#lab button').forEach(b=>b.addEventListener('click',()=>{
    id('lab-start').value=b.dataset.start;id('lab-length').value=b.dataset.h;draw()
  }));
  draw();id('lab-live').hidden=false;
  const normalize=s=>s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
  const records=Array.from(document.querySelectorAll('.ax-set tbody'),node=>[node,normalize(node.textContent+' '+node.id)]);
  function filter(){
    const words=normalize(id('ax-key').value).trim().split(/\s+/);
    let shown=0;
    for(const [node,key] of records){
      node.hidden=!words.every(w=>key.includes(w));
      if(!node.hidden) shown++;
    }
    document.querySelectorAll('.ax-set').forEach(group=>group.hidden=!group.querySelector('tbody:not([hidden])'));
    id('ax-total').textContent=shown+' of '+records.length;
  }
  const reset=()=>{id('ax-key').value='';filter()};
  id('ax-key').addEventListener('input',filter);
  id('ax-reset').addEventListener('click',reset);
  document.addEventListener('click',e=>{
    if(e.target.closest('a[href^="#chart-"],a[href^="#ax-"]'))reset()
  },true);
  window.addEventListener('hashchange',()=>{
    if(location.hash.startsWith('#chart-') || location.hash.startsWith('#ax-')) reset()
  },true);
  id('ax-filter').hidden=false;filter();
})();
