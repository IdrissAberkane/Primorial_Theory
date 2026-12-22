(() => {
  'use strict';
  const lab=document.getElementById('scans-lab');
  if(!lab) return;
  const get=id=>document.getElementById('sc-'+id);
  const P=210;
  const pass=t=>[2,3,5,7].every(p=>(t*t-1)%p!==0);
  const empty=Array.from({length:P},(_,u)=>{
    for(let i=73;i<=90;i++) if(pass(i+u)) return 0;
    return 1;
  });
  const m=empty.reduce((v,w)=>v+w,0);
  const overlap=h=>empty.reduce((s,v,u)=>s+v*empty[(u+h)%P],0);
  function possible(j){
    if(j*P>=m*m) return 'Infinite';
    for(let n=3;;n++){
      const a=Math.floor(n*m/P);
      if(n*(n-1)*j<a*(2*n*m-P*(a+1))) return String(n-1);
    }
  }
  function show(){
    const h=Number(get('step').value), j=overlap(h), k=overlap(2*h);
    get('h').value=String(h);
    get('possible').textContent=possible(j);
    let r=1;
    while(!overlap(r*h)) r++;
    get('actual').textContent=h?String(Math.max(2,r)):'Infinite';
    const defect=2*Math.abs(j-k);
    let a=defect,b=P;
    while(b) [a,b]=[b,a%b];
    get('tv').textContent=defect?(defect/a)+'/'+(P/a):'0';
    get('why').textContent='The first two windows are both empty at '+j+
      ' addresses. The first and third are both empty at '+k+'. '+
      (!h?'All three probes coincide.':j?'Exchanging the first two changes the triple law.':
      'The first overlap returns on scan '+(r+1)+'.');
    const counts=Array(8).fill(0);
    for(let u=0;u<P;u++) counts[4*empty[u]+2*empty[(u+h)%P]+empty[(u+2*h)%P]]++;
    get('counts').replaceChildren();
    counts.forEach((v,i)=>{
      const w=counts[((i&4)>>1)|((i&2)<<1)|(i&1)];
      const cell=document.createElement('span'), row=document.createElement('b');
      cell.className=w===v?'pv-tie':w>v?'pv-rise':'pv-drop';
      row.textContent=w===v?String(v):v+' → '+w;
      cell.append(i.toString(2).padStart(3,'0'),row);
      get('counts').append(cell);
    });
  }
  get('step').addEventListener('input',show);
  lab.querySelectorAll('[data-sc]').forEach(button=>button.addEventListener('click',()=>{
    get('step').value=button.dataset.sc;
    show();
  }));
  show();
  lab.hidden=false;
})();
