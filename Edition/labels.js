(() => {
  'use strict';
  const lab=document.getElementById('labels-lab');
  if(!lab) return;
  const get=id=>document.getElementById('lb-'+id);
  const order=get('order'), presets=lab.querySelectorAll('[data-lb]');
  const sites=[9,25,7,23], special=[25,7];
  const sets=Array.from({length:16},(_,m)=>sites.filter((_,i)=>m&(1<<i)))
                  .sort((a,b)=>a.length-b.length);
  const pairs=sets.filter(s=>s.length===2);
  const name=s=>s.length?'{'+s.join(', ')+'}':'∅';
  const fraction=n=>n?n+'/15':'0';

  function choices(prefix,rest){
    if(!rest.length){
      const option=document.createElement('option');
      option.value=prefix.join(',');
      option.textContent=prefix.join(', ');
      order.append(option);
    }
    for(const v of rest) choices([...prefix,v],rest.filter(w=>w!==v));
  }
  choices([],sites);

  // Test the original sites first. A permutation renames the survivors
  // of each common even shift, without changing who passed the tests.
  const shifts=Array.from({length:15},(_,j)=>sites.map(site=>{
    const value=site+2*j;
    return value%3!==0 && value%5!==0;
  }));
  function counts(images){
    const rows=shifts.map(pass=>images.filter((_,i)=>pass[i]));
    const includes=(row,set)=>set.every(v=>row.includes(v));
    return {
      pair:pairs.map(p=>rows.filter(r=>includes(r,p)).length),
      exact:sets.map(s=>rows.filter(r=>r.length===s.length && includes(r,s)).length)
    };
  }
  const original=counts(sites);

  function compare(id,subsets,before,after){
    const grid=get(id);
    grid.replaceChildren();
    let distance=0;
    subsets.forEach((s,i)=>{
      const a=before[i], b=after[i];
      distance+=Math.abs(a-b);
      const cell=document.createElement('span'), row=document.createElement('b');
      cell.className=b===a?'pv-tie':b>a?'pv-rise':'pv-drop';
      cell.setAttribute('role','listitem');
      cell.setAttribute('aria-label',(s.length?s.join(', '):'Empty set')+
                        ', '+a+' before and '+b+' after');
      row.textContent=a+' → '+b;
      cell.append(name(s),row);
      grid.append(cell);
    });
    return fraction(distance/2);
  }

  function show(){
    const images=order.value.split(',').map(Number);
    const newPair=special.map(v=>images[sites.indexOf(v)]);
    const image=sites.filter(v=>newPair.includes(v));
    const shared=image.filter(v=>special.includes(v)).length;
    presets.forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.lb===order.value)));
    get('image').textContent=name(special)+' → '+name(image);
    get('overlap').textContent=['No labels in common.','One label in common.','The pair stays intact.'][shared];
    get('moved').textContent=String(sites.filter((v,i)=>images[i]!==v).length);
    const current=counts(images);
    get('change').textContent=compare('pairs',pairs,original.pair,current.pair);
    get('tv').textContent=compare('sets',sets,original.exact,current.exact);
  }
  presets.forEach(button=>button.addEventListener('click',()=>{
    order.value=button.dataset.lb;
    show();
  }));
  order.addEventListener('change',show);
  order.value=presets[2].dataset.lb;
  show();
  lab.hidden=false;
})();
