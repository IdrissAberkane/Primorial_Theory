/* SEAT.THM001, n = 2, b = 4. Replay the horizontal actions modulo powers of 3. */
(() => {
  'use strict';
  if(typeof BigInt !== 'function')return;
  const by=k=>document.getElementById('seat-'+k);
  const sliders=[], digits=[], labels=[];
  for(let g=0;g<4;g++){
    const row=document.createElement('label');
    row.className='seat-row';
    const name=document.createElement('span');
    name.textContent=(4*g)+'–'+(4*g+3);
    const track=document.createElement('span');
    const slider=document.createElement('input');
    slider.type='range'; slider.min=g?'1':'0'; slider.max=g?'81':'80';
    slider.value=slider.min;
    slider.setAttribute('aria-label','Setting '+g+', places '+name.textContent);
    const label=document.createElement('b');
    const cell=document.createElement('span');cell.className='seat-cells';
    const slots=Array.from({length:4},()=>document.createElement('span'));
    cell.append(...slots);track.append(slider,label);row.append(name,track,cell);
    by('board').append(row);
    sliders.push(slider); labels.push(label); digits.push(slots);
    slider.addEventListener('input',()=>render('move'));
  }
  const pow2=(k,m)=>{
    let a=2n,v=1n;
    while(k>0n){
      if(k%2n)v=v*a%m;
      a=a*a%m; k/=2n;
    }
    return v;
  };
  const G=3n**60n;
  function phase(s){
    const c=by('letter').value==='C';
    const E=[2n*(c?5512n:1138n)+2n*6561n*BigInt(s[0])];
    for(let i=1n;i<=3n;i++){
      const delta=2n*3n**(8n+i)*BigInt(s[Number(i)]);
      E.push(3n*i*G-3n*delta,3n*i*G+3n**(i-1n)-delta);
    }
    E.push(12n*G,12n*G+(c?2n:1n));
    let m=3n**25n,z=4n*pow2(E[0],m)%m;
    for(let i=0;i<8;i++){
      const gap=E[i+1]-E[i], x=(z-1n)/3n;
      if(z%3n!==1n || gap<1n || x%3n!==(gap%2n ? 2n:1n))throw Error('Illegal schedule');
      m/=3n; z=x*pow2(gap,m)%m;
    }
    if(z%3n!==1n)throw Error('Incomplete phase');
    return Number((z-1n)/3n);
  }
  let previous=null;
  function render(mode){
    const s=sliders.map(sl=>sl.valueAsNumber), value=phase(s);
    const word=value.toString(3).padStart(16,'0');
    let first=16;
    for(let g=0;g<4;g++){
      labels[g].textContent=s[g];
      for(let j=0;j<4;j++){
        const i=4*g+j, node=digits[g][3-j];
        node.textContent=word[15-i];
        const changed=mode==='move' && previous!==null && previous[15-i]!==word[15-i];
        node.classList.toggle('seat-change',changed);
        if(changed)first=Math.min(first,i);
      }
    }
    by('phase').textContent=value.toLocaleString('en-US');
    by('pattern').textContent='AACACAC'+by('letter').value;
    by('note').textContent=first<16?'First change at place '+first+'. '+(first?'All lower places agree.':'The units changed.'):
      mode==='solve'?'Target reached. All sixteen trits agree.':'Start with the top row. Lower rows leave its trits fixed.';
    previous=word;
  }
  by('goal').onsubmit=e=>{
    e.preventDefault();
    const target=by('target').valueAsNumber;
    const s=[0,1,1,1];
    for(let g=0;g<4;g++){
      const q=81**(g+1);
      while(phase(s)%q!==target%q){
        if(++s[g]>(g?81:80))throw Error('Missing lift');
      }
      sliders[g].value=s[g];
    }
    render('solve');
  };
  by('reset').onclick=()=>{
    sliders.forEach(sl=>sl.value=sl.min);render('reset');
  };
  by('letter').onchange=()=>render('reset');
  render('reset');
  by('lab').hidden=false;
})();
