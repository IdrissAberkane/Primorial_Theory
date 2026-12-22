(()=>{
  const get=id=>document.getElementById('bg-'+id);
  if(!get('lab'))return;
  const qs=[5,7,11],m=385,weights=qs.map(q=>m/q);
  const inverse=qs.map((q,i)=>Array.from({length:q},(_,j)=>j).find(j=>j*weights[i]%q===1));
  for (const q of qs) {
    for(let i=1;i<=q;i++)get(q).add(new Option(i,i));
    get(q).addEventListener('change',show);
  }
  function show(){
    const u=qs.map(q=>+get(q).value);
    const total=u.reduce((p,n)=>p*n,1);
    const cost=qs.reduce((s,q,i)=>s+q-u[i],0);
    const mass=u.reduce((s,n,i)=>s+n*weights[i],0);
    const max=Math.min(m,Math.max(0,m-mass)+weights.reduce((a,b)=>a+b))-1;
    get('paid').textContent=cost;
    get('share').textContent=total+' / '+m;
    get('limit').textContent=max+' sites';
    const panel=get('strips');
    panel.replaceChildren();
    for(const mode of [1,0]){
      const points=[];
      for(let n=0;n<m;n++)
        if(qs.every((q,i)=>n*(mode?inverse[i]:1)%q<u[i]))points.push(n);
      let gap=0,start=0;
      points.forEach((v,i)=>{
        const missing=(points[i+1]??m)-v-1;
        if(missing>gap){gap=missing;start=v+1}
      });
      const row=document.createElement('div'), label=document.createElement('strong');
      label.textContent=mode?'Additive coordinates':'Physical residues';
      const text=document.createElement('span');
      text.textContent=gap+' empty';
      row.append(label,text);panel.append(row);
      const chart=document.createElementNS('http://www.w3.org/2000/svg','svg');
      chart.setAttribute('viewBox','0 0 770 35');
      chart.setAttribute('preserveAspectRatio','none');
      chart.setAttribute('aria-hidden','true');
      function bar(x,width,colour){
        const r=document.createElementNS(chart.namespaceURI,'rect');
        for(const [k,v] of Object.entries({x,width,height:35,fill:colour}))r.setAttribute(k,v);
        chart.append(r);
      }
      bar(2*start,2*gap,'#efc477');
      const path=document.createElementNS(chart.namespaceURI,'path');
      path.setAttribute('d',points.map(n=>'M'+(2*n+1)+' 0v35').join(''));
      path.setAttribute('stroke','#00685e');path.setAttribute('stroke-width',2);
      chart.append(path);panel.append(chart);
      const note=document.createElement('p');
      note.textContent=gap?'Sites '+start+' through '+(start+gap-1)+'  ·  Loss '+(gap*total/m).toFixed(3):'Every site passes. Loss 0.';
      panel.append(note);
    }
    get('detail').textContent=mass<=m
      ? 'The local fractions sum to '+mass+'/385. The upper strip attains the largest possible gap.'
      : 'The local fractions sum to '+mass+'/385, above one. The bound still holds. Equality is no longer guaranteed.';
  }
  function reset(){qs.forEach(q=>get(q).value=2);show()}
  get('reset').addEventListener('click',reset);
  reset();get('lab').hidden=false;
})();
