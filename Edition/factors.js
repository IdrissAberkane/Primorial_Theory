(()=>{
  const panel=document.getElementById('factor-lab');
  if(!panel)return;
  const get=k=>document.getElementById('fa-'+k);
  const write=(k,v)=>{get(k).textContent=v};
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  function frac(a,b){
    const d=gcd(a,b);
    return b===d?String(a/d):(a/d)+'/'+(b/d);
  }
  function factors(n){
    const out=[];
    for(let i=2;i*i<=n;i++)while(n%i===0){out.push(i);n/=i}
    if(n>1)out.push(n);
    return out;
  }
  function filter(p){
    const rows=[];
    for(let y=p+2;y<p*p;y++){
      if(factors(y-1).length!==1)continue;
      const row=factors(y+1);
      if(new Set(row).size!==row.length||row[0]<=(p===23?3:8))continue;
      if(p===97&&row.filter(q=>q<=12).length>=2)continue;
      if(row.length===2&&row[1]<=p)continue;
      rows.push({y,labels:row.filter(q=>q<=p)});
    }
    return rows;
  }
  const small=filter(23), large=filter(97);
  let rows=[], names=[], largeCutoff=false;
  const strikes=new Set();
  function show(){
    const n=Number(get('length').value);
    const kept=rows.filter(r=>!r.labels.some(q=>strikes.has(q)));
    const N=kept.length, t=kept.filter(r=>r.labels.length===3).length;
    const A=kept.reduce((s,r)=>s+r.labels.length,0);
    get('length').setAttribute('aria-valuetext',n===61?'Infinity':String(n));
    write('n',n===61?'∞':n);
    for(const btn of get('primes').children){
      btn.setAttribute('aria-pressed',String(strikes.has(Number(btn.dataset.prime))));
    }
    const a=Math.floor(n/3), b=Math.floor((n+1)/3), c=n-a-b;
    // r / (g theta), or its limit. Every product here is an exact safe integer.
    const u=n===61?4:n*(n-1)*[a,b,c].reduce((s,j)=>s+j*(j-1)/2*(n-j),0);
    const v=n===61?1:3*a*b*c*Math.floor(n*n/4);
    const first=3*(N-A), correction=6*t;
    const total=first+correction;
    write('sites',largeCutoff?
      (N-t-(A-3*t))+' twins · '+(A-3*t)+' singleton rows · '+t+' triple rows':
      N?'Remaining centres · '+kept.map(r=>r.y+' ('+(r.labels.join(', ')||'twin')+')').join(' · '):'No centres remain.');
    write('size',N);
    write('A',A);
    write('cost',A?frac(3*t*u,A*v):'—');
    write('sum',total);
    write('math','3 × ('+N+' − '+A+') + 6 × '+t+' = '+total+
      (N?' · Variance excess '+frac(total,N):' · Variance undefined'));
    write('detail',A?(3*t)+' of '+A+' incidences come from triples. Multiply that fraction by '+frac(u,v)+
      ' per triple to get the marked negative mass. '+
      (largeCutoff?'The five selected triples share a mark. Each remaining exceptional triple has its own. Pooling marks can lower this cost.':'There is only one mark. At a twin no label is drawn.'):
      'No incidence can be drawn. The total signed cost is zero and every remaining centre is a twin.');
  }
  function choose(){
    const end=Number(get('window').value);
    if((end===97)!==largeCutoff)strikes.clear();
    largeCutoff=end===97;
    rows=largeCutoff?large:small.filter(r=>r.y>=349&&r.y<=end);
    names=[...new Set(rows.flatMap(r=>r.labels))].sort((a,b)=>a-b);
    get('primes').replaceChildren(...names.map(q=>{
      const button=document.createElement('button');
      button.type='button';
      button.dataset.prime=q;
      button.textContent=q;
      button.setAttribute('aria-label','Strike '+q);
      button.addEventListener('click',()=>{
        if(strikes.has(q))strikes.delete(q);else strikes.add(q);
        show();
      });
      return button;
    }));
    show();
  }
  get('clear').addEventListener('click',()=>{strikes.clear();show()});
  get('all').addEventListener('click',()=>{names.forEach(q=>strikes.add(q));show()});
  get('length').addEventListener('input',show);
  get('window').addEventListener('change',choose);
  choose();
  panel.hidden=false;
})();
