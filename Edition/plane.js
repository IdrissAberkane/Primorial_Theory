(()=>{
  const el=k=>document.getElementById('fp-'+k);
  if(!el('lab'))return;
  const primes=[2,3,5,7,11,13,17];
  const points=[1,2,4,8,16,32,64];
  const sites=[0,...points,7,25,97,42,82,76,52,127];
  const cases=[[8,-2,1,-1,15],[21,-7,5,-7,56],[-35,14,-12,21,119],[-2,1,-1,2,9]];
  const xy=[[150,24],[32,228],[91,126],[268,228],[209,126],[150,228],[150,160]];
  let mask=120;
  function fraction(n,d){
    if(!n)return '0';
    if(n===d)return '1';
    let a=n,b=d;
    while(b)[a,b]=[b,a%b];
    return n/a+'/'+d/a;
  }
  const buttons=points.map((bit,i)=>{
    const b=document.createElement('button');
    b.type='button';
    b.textContent=i+1;
    b.setAttribute('aria-label','Point '+(i+1)+', prime '+primes[i]);
    b.style.left=xy[i][0]/3+'%';
    b.style.top=100*xy[i][1]/256+'%';
    b.addEventListener('click',()=>{mask^=bit;display()});
    el('points').append(b);
    return b;
  });
  function display(){
    const [a,p,h,z,mass]=cases[+el('law').value], cell=new Map();
    const weights=[a,...Array(7).fill(p),...Array(7).fill(h),z];
    buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(!!(mask&points[i]))));
    const selected=points.filter(v=>v&mask);
    el('chosen').textContent=primes.filter((v,i)=>points[i]&mask).join(', ')||'None';
    sites.forEach((w,i)=>{
      const key=selected.map(bit=>Number(!!(bit&w))).join('')||'All';
      cell.set(key,(cell.get(key)||0)+weights[i]);
    });
    const data=[...cell].sort(([x],[y])=>x.localeCompare(y));
    let peak=0,l1=0;
    for(const [,v] of data){peak=Math.max(peak,Math.abs(v));l1+=Math.abs(v)}
    el('peak').textContent=fraction(peak,mass);
    el('total').textContent=fraction(l1/2,mass);
    el('cells').replaceChildren();
    for(const [key,v] of data){
      const row=document.createElement('div');
      row.className='fp-row';
      const k=document.createElement('span');
      k.textContent=key;
      row.append(k);
      for(const sign of [-1,1]){
        const col=document.createElement('span'), fill=document.createElement('i');
        fill.style.width=(v*sign>0 ? 100*Math.abs(v)/peak : 0)+'%';
        col.append(fill);row.append(col);
      }
      const net=document.createElement('b');
      net.textContent=(v>0?'+':v<0?'−':'')+Math.abs(v);
      if(v<0)net.className='fp-neg';
      row.append(net);el('cells').append(row);
    }
    const empty=2**selected.length-data.length;
    el('info').textContent=selected.length?
      'Each bit reads one chosen prime in increasing order. A one means the residue is one.':
      'With no prime selected, both populations have total mass one.';
    el('note').textContent='Divide the net counts by '+mass+'. '+
      (peak?'The longest bar shows '+peak+' units. ':'All these cells agree. ')+
      (empty?empty+' empty binary patterns omitted.':'');
  }
  el('law').addEventListener('change',display);
  el('lab').querySelectorAll('[data-fp]').forEach(b=>b.addEventListener('click',()=>{
    if(b.dataset.law!==undefined)el('law').value=b.dataset.law;
    mask=+b.dataset.fp;display();
  }));
  display();el('lab').hidden=false;
})();
