(() => {
  'use strict';
  const id = name => document.getElementById('sv-'+name);
  const number = n => n.toLocaleString('en-US');
  const choices = [...id('lab').querySelectorAll('[data-sv]')];
  let step, groups, mode, primes;
  const numberAt = (n,u) => mode===0 ? n+u : mode===1 ? n+u*u : (n+u)*(n+u)+1;
  function show(u) {
    id('phase').value = u;
    id('shift').textContent = number(u);
    const grid=id('grid');
    grid.replaceChildren();
    const head=grid.createTHead().insertRow();
    for(const text of ['n',...primes,'Pass']) {
      const t=document.createElement('th');
      t.textContent=text; t.scope='col';
      head.append(t);
    }
    const body=grid.createTBody();
    let count=0;
    for(let n=10;n<20;n++){
      const row=body.insertRow();
      const label=document.createElement('th');
      label.textContent=n; label.scope='row';
      row.append(label);
      const x=numberAt(n,u);
      let struck=false;
      for(const q of primes){
        const r=x%q;
        const cell=row.insertCell();
        cell.textContent=r;
        cell.title=number(x)+' = '+number(Math.floor(x/q))+' × '+q+' + '+r;
        if(!r){
          cell.className=struck?'sv-extra':'sv-first';
          struck=true;
        }
      }
      const result=row.insertCell();
      result.textContent=struck?'–':'✓';
      result.setAttribute('aria-label',struck?'Struck':'Survives');
      if(!struck){
        row.className='sv-pass';
        count++;
      }
    }
    id('count').textContent=count+' / 10';
    const group=groups[count];
    if(!group || !group.includes(u)) throw Error('Mismatch in ten-site sieve');
    [...id('rows').children].forEach((b,j)=>b.setAttribute('aria-pressed',String(j===count)));
    const empty=groups[0];
    id('caption').textContent=!empty.length?'No permitted shift empties the window.':
      empty.length<=4?'Empty at u = '+empty.join(', ')+'.':
      'First empty window at u = '+empty[0]+'.';
  }
  function change(m) {
    mode=m;
    choices.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===mode)));
    primes=mode===2?[2,5,13,17]:[2,3,5,7,11,13];
    const M=primes.reduce((a,b)=>a*b);
    step=id('lock').checked?10:1;
    const total=M/step;
    id('phase').step=step; id('phase').max=M-step;
    // Make one passing table, then slide a ten-site window in the output or input.
    const sites=new Uint8Array(M+20);
    for(let j=0;j<sites.length;j++){
      const a=mode===2?j*j+1:j;
      sites[j]=primes.every(q=>a%q!==0);
    }
    const sums=new Uint8Array(M);
    let num=0;
    for(let j=10;j<20;j++)num+=sites[j];
    for(let j=0;j<M;j++){
      sums[j]=num;
      num+=sites[j+20]-sites[j+10];
    }
    let mass=0;
    groups=Array.from({length:5},()=>[]);
    for(let u=0;u<M;u+=step){
      const size=sums[mode===1?u*u%M:u];
      groups[size].push(u);
      mass+=size;
    }
    id('mean').textContent=(mass/total).toFixed(3);
    const voids=groups[0].length;
    id('void').textContent=number(voids)+' / '+number(total);
    id('cost').textContent=voids?Math.log2(total/voids).toFixed(2)+' bits':'∞';
    id('rows').replaceChildren();
    groups.forEach((arr,j)=>{
      const b=document.createElement('button');
      b.type='button';
      b.disabled=!arr.length;
      const line=document.createElement('span'), fill=document.createElement('i');
      line.append(fill);
      fill.style.width=(100*arr.length/total)+'%';
      b.append(String(j),line,number(arr.length));
      b.setAttribute('aria-label',number(arr.length)+' shifts with '+j+(j===1?' survivor':' survivors'));
      b.addEventListener('click',()=>show(arr[0]));
      id('rows').append(b);
    });
    show(0);
  }
  choices.forEach((b,j)=>b.addEventListener('click',()=>change(j)));
  id('lock').addEventListener('change',()=>change(mode));
  id('phase').addEventListener('input',e=>show(Number(e.target.value)));
  change(2);
  id('lab').hidden=false;
})();
