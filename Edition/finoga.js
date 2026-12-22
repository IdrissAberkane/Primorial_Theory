(() => {
  'use strict';
  const get = name => document.getElementById('fg-'+name);
  const lab = document.getElementById('finoga-lab');
  if (!lab) return;
  const gcd = (a,b) => b ? gcd(b,a%b) : Math.abs(a);
  function fraction(n,d) {
    if (!d) return '—';
    const g = gcd(n,d);
    return String(n/g).replace('-','−') + (d === g ? '' : '/'+(d/g));
  }
  function stage(centres,q) {
    const bins = Array(q).fill(0);
    for(const x of centres) bins[x%q]++;
    const survivors = centres.filter(x => x%q !== 1 && x%q !== q-1);
    const n = centres.length;
    const spread = bins.reduce((s,v,i) => s+bins.slice(i+1).reduce((a,b) => a+Math.abs(v-b),0),0);
    return {q, n, bins, survivors, spread, charge:q*(n-survivors.length)-2*n};
  }
  function render() {
    const a=+get('start').value, h=+get('length').value;
    get('a-out').textContent=a;
    get('h-out').textContent=h;
    const rows = Array.from({length:h},(_,i)=>a+i+1).filter(x=>x%6===0);
    const first = stage(rows,+get('order').value);
    const last = stage(first.survivors,12-first.q);
    const s = +get('stage').value ? last : first, q=s.q;
    get('pivot').max=q-1;
    const t=+get('pivot').value;
    get('t-out').textContent=t;
    get('path').textContent='Starts '+a+' to '+(a+h-1)+'  ·  '+rows.length+' after 2 and 3  →  '+last.n+' after '+first.q+'  →  '+last.survivors.length+' after '+last.q+'.';
    get('q').textContent='Centres modulo '+q;
    const cols=get('cols');
    cols.style.gridTemplateColumns='repeat('+q+',minmax(0,1fr))';
    cols.replaceChildren();
    const tallest=Math.max(1,...s.bins);
    let loss=0;
    for(let i=0;i<q;i++){
      const reflected=s.bins[(2*t+q-i)%q],v=s.bins[i];
      loss+=Math.abs(v-reflected);
      const cell=document.createElement('div');
      if(i===1||i===q-1) cell.className='fg-strike';
      const bars=document.createElement('div');
      bars.className='fg-bars';
      for(const value of [v,reflected]){
        const bar=document.createElement('div');
        bar.style.height=(76*value/tallest)+'%';
        bar.dataset.value=value;
        bars.appendChild(bar);
      }
      const label=document.createElement('span');
      label.textContent=i;
      cell.setAttribute('aria-label','Residue '+i+', actual '+v+', reflected '+reflected+((i===1||i===q-1)?', forbidden':''));
      cell.append(bars,label);
      cols.appendChild(cell);
    }
    get('eta').textContent=fraction(loss,2*s.n);
    get('avg').textContent=fraction(s.spread,q*s.n);
    get('hits').textContent=last.survivors.length;
    const killed=s.n-s.survivors.length;
    get('message').textContent=s.n ? ('The shaded residues 1 and '+(q-1)+' lose '+killed+' of '+s.n+' centres. '+
      (loss ? 'Reversing the pair changes its probabilities.' : 'The two orders have the same probabilities.')+
      (s.spread&&!loss ? ' Try another pivot.' : '')) : 'No centres remain at this stage. The exchange defect is undefined.';
    const f1=first.charge*(last.q-2),f2=last.charge*first.q;
    const b1=first.spread*(last.q-2),b2=last.spread*first.q;
    get('sum').textContent='The initial '+rows.length+' centres give a conditional Haar prediction of '+fraction(rows.length*15,35)+'. The signed charges are '+fraction(f1,35)+' and '+fraction(f2,35)+'. Their sum is '+fraction(f1+f2,35)+' (prediction minus actual).';
    get('cost').textContent='The two mirror bounds give '+fraction(b1,35)+' + '+fraction(b2,35)+' = '+fraction(b1+b2,35)+'. Reverse the order to compare.';
  }
  lab.querySelectorAll('input,select').forEach(el => el.addEventListener('input',render));
  lab.querySelectorAll('[data-fg]').forEach(button=>button.addEventListener('click',()=>{
    const [a,h]=button.dataset.fg.split(',');
    get('start').value=a; get('length').value=h; get('pivot').value=0;
    get('order').value='5'; get('stage').value='1'; render();
  }));
  render();
  lab.hidden=false;
})();

(() => {
  'use strict';
  const get = name => document.getElementById('wf-'+name);
  if (!get('lab')) return;
  const bySize = [1,2,4,8,3,5,9,6,10,12,7,11,13,14,15];
  const primes = [2,3,5,7];
  const flags = Array.from({length:210}, (_,n) => primes.reduce((m,p,i) =>
    n%p && (n+2)%p ? m | (1<<i) : m,0));
  const scans = new Map();
  function profiles(length) {
    if (!scans.has(length)) {
      const rows = flags.map((_,a) => bySize.map(s => {
        let n=0;
        for (let j=0;j<length;j++) if ((flags[(a+j)%210]&s)===s) n++;
        return n;
      }));
      scans.set(length,rows);
    }
    return scans.get(length);
  }
  const dots = flags.map(() => {
    const cell = document.createElement('span');
    get('grid').appendChild(cell);
    return cell;
  });
  function render() {
    const [a,length] = get('target').value.split(',').map(Number);
    const depth = +get('depth').value, cells=[0,4,10,14,15][depth];
    const rows=profiles(length), want=rows[a].slice(0,cells);
    const groups = new Map();
    let size=0;
    rows.forEach((row,i)=>{
      const match = want.every((v,j)=>row[j]===v);
      dots[i].className = i===a?'wf-mark':match?'wf-hit':'';
      dots[i].title = 'Start '+i+(match?' · '+row[14]+' surviving':' · ruled out');
      if(!match) return;
      size++;
      if(!groups.has(row[14])) groups.set(row[14],[]);
      groups.get(row[14]).push(i);
    });
    const keys = [...groups.keys()].sort((x,y)=>x-y);
    get('size').textContent=size;
    get('min').textContent=keys[0];
    get('max').textContent=keys[keys.length-1];
    get('counts').replaceChildren(...keys.map(k=>{
      const li=document.createElement('li');
      li.textContent=k+(k===1?' survivor at ':' survivors at ')+groups.get(k).join(', ');
      return li;
    }));
    get('finding').textContent = (size<=12 ?
      'Matching starts are '+keys.flatMap(k=>groups.get(k)).sort((x,y)=>x-y).join(', ')+'. ' : '')+
      (keys.length===1 ? 'The count is determined even though the start is hidden.' :
       keys[0]===0 ? 'Both empty and occupied windows still fit.' :
       'Every matching window contains a pair. The exact count is still hidden.');
  }
  get('target').addEventListener('change',render);
  get('depth').addEventListener('change',render);
  render();
  get('lab').hidden=false;
})();
