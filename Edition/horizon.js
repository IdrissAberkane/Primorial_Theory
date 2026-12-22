(() => {
  'use strict';
  const id = s => document.getElementById('hz-'+s);
  const primes = [2,3,5,7,11,13], period = 30030;
  // Tabulate the first strike on a whole period, then slide every constant list.
  const strike = new Uint8Array(period+170);
  for(const q of primes) for(let j=0;j<strike.length;j+=q) if(!strike[j]) strike[j]=q;
  function counts(runs){
    const vector = new Uint16Array(period);
    for(const [lo,hi,q] of runs){
      const pass = x => !strike[x] || strike[x]>q;
      let v = 0;
      for(let j=lo;j<hi;j++) v+=pass(j);
      for(let t=0;t<period;t++){
        vector[t]+=v;
        v+=pass(hi+t)-pass(lo+t);
      }
    }
    return vector;
  }
  const fixed=counts([[14,170,13]]);
  const moving=counts([[14,25,3],[25,49,5],[49,121,7],[121,169,11],[169,170,13]]);
  const buckets=Array.from({length:12},()=>[]);
  for(let i=0;i<period;i++) buckets[moving[i]-fixed[i]].push(i);
  const bars=buckets.map((list,d)=>{
    const button=document.createElement('button');
    button.type='button';
    button.title=list.length+' shifts with '+d+' changed '+(d===1?'row':'rows');
    button.setAttribute('aria-label',button.title);
    const rect=document.createElement('span');
    rect.style.height=(8+69*Math.log(list.length)/Math.log(9834))+'%';
    button.append(rect,String(d));
    id('bars').append(button);
    button.addEventListener('click',()=>show(list[0]));
    return button;
  });
  function show(t){
    const f=fixed[t],r=moving[t],d=r-f;
    id('phase').value=t;
    id('shift').textContent=t;
    id('fixed').textContent=f;
    id('moving').textContent=r;
    id('d').textContent=d;
    const cases=[];
    let both='',only='',pass=0;
    for(let n=14;n<=169;n++){
      const q=strike[n+t],x=(n-14)*5;
      if(!q){
        both+='M'+x+' 0h4v90h-4Z';
        pass++;
      } else if(q*q>n){
        only+='M'+x+' 48h4v42h-4Z';
        cases.push([n,q]);
      }
    }
    if(pass!==f || cases.length!==d) throw Error('Shift census mismatch at '+t);
    id('both').setAttribute('d',both);
    id('only').setAttribute('d',only);
    id('legend').textContent=f+' rows pass both tests, '+d+' pass the moving test only.';
    let message='All decisions agree. Both lists leave exactly the primes on these rows.';
    if(d){
      const [n,q]=cases[0];
      message='First difference at row '+n+'. The least prime factor of '+(n+t)+' is '+q+
        '. Its square is '+(q*q)+', beyond this row. The moving list misses it.';
      if(d>1)message+=' Further changes occur at '+cases.slice(1).map(pair=>pair[0]).join(', ')+'.';
    }
    id('reason').textContent=message;
    bars.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===d)));
    const times=buckets[d].length;
    id('frequency').textContent=times===1?'Only one of 30,030 shifts gives agreement.':
      times.toLocaleString('en-US')+' of 30,030 shifts give '+d+(d===1?' change.':' changes.');
  }
  id('phase').addEventListener('input',e=>show(+e.target.value));
  for (const b of id('lab').querySelectorAll('[data-hz]')) b.addEventListener('click',()=>show(+b.dataset.hz));
  show(0);
  id('lab').hidden=false;
})();
