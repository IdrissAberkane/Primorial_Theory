(() => {
  const box = document.getElementById('digits-lab');
  if (!box) return;
  const item = id => document.getElementById('dig-' + id);
  const bases = [2,3,5];
  const picks = bases.map(item);
  const presets = [...box.querySelectorAll('[data-divisions]')];
  let selected = 1, hits;
  const cells = [];
  const word = i => [Math.floor(i/15), Math.floor(i/5)%3, i%5];
  function trace(i) {
    cells[selected].setAttribute('aria-pressed','false');
    selected = i;
    cells[i].setAttribute('aria-pressed','true');
    item('trace').textContent = 'Address (' + word(i).join(', ') + ')  ·  ' +
      (hits[i].length ? (hits[i].length === 1 ? 'Input ' : 'Inputs ') + hits[i].join(', ') :
        'No input reaches this cell.');
  }
  for (let a=0;a<2;a++) {
    const pane = document.createElement('div');
    const title = document.createElement('strong');
    title.textContent = 'First digit  ' + a;
    pane.appendChild(title);
    for (let b=-1;b<3;b++) for (let c=-1;c<5;c++) {
      if (b<0 || c<0) {
        const label = document.createElement('span');
        label.textContent = b+c === -2 ? '' : Math.max(b,c);
        label.setAttribute('aria-hidden','true');
        pane.appendChild(label);
      } else {
        const index = a*15 + b*5 + c;
        const el = document.createElement('button');
        el.type = 'button';
        el.addEventListener('click',() => trace(index));
        cells.push(el);
        pane.appendChild(el);
      }
    }
    item('grid').appendChild(pane);
  }
  function render() {
    const A = picks.map(el => Number(el.value));
    for (const el of presets)
      el.setAttribute('aria-pressed',String(el.dataset.divisions === A.join(',')));
    hits = cells.map(() => []);
    const pairs = bases.map(p => Array(30/p).fill(0));
    for (let n=0;n<30;n++) {
      const [x,y,z] = A.map((d,i)=>Math.floor(n/d)%bases[i]);
      hits[15*x+5*y+z].push(n);
      pairs[0][5*y+z]++;
      pairs[1][5*x+z]++;
      pairs[2][3*x+y]++;
    }
    const counts = hits.map(v => v.length);
    cells.forEach((el,i) => {
      const count = counts[i];
      el.textContent = count;
      el.dataset.hits = count===0 ? 'empty' : count===1 ? 'one' : 'extra';
      el.setAttribute('aria-label', 'Address ' + word(i).join(', ') + ' · ' + count +
                     (count === 1 ? ' visit' : ' visits'));
      el.setAttribute('aria-pressed','false');
    });
    item('loss').textContent = counts.filter(c => !c).length + ' of 30';
    item('peak').textContent = Math.max(...counts);
    item('pairs').textContent = pairs.filter((pair,i) =>
      pair.every(count => count === bases[i])).length + ' of 3';
    const edges = [];
    // Each divisor divides 30/p, so the tested prime occurs exactly once.
    bases.forEach((p,i) => A.forEach((d,j) => {
      if (i!==j && d%p===0) edges.push(p+' → '+bases[j]);
    }));
    item('edges').textContent = (edges.length ?
      'Arrows between bases  ·  ' + edges.join('    ') + '. ' : 'No arrows. ') +
      (counts.includes(0) ? 'A cycle prevents independent readings here.' :
                           'Every address occurs exactly once.');
    trace(selected);
  }
  function set(values) {
    picks.forEach((el,i) => { el.value = values[i]; });
    render();
  }
  picks.forEach((el,i) => {
    for (let a=1;a<=30/bases[i];a++) {
      if (30%(bases[i]*a)===0) el.add(new Option(a,a));
    }
    el.addEventListener('change',render);
  });
  presets.forEach(el => el.addEventListener('click',() => set(el.dataset.divisions.split(','))));
  set([5,2,3]);
  box.hidden = false;
})();

(() => {
  const panel = document.getElementById('dig-windows');
  if (!panel) return;
  const item = id => document.getElementById('win-'+id);
  const a = item('a'), l = item('l'), mode = item('mode');
  const sites = Array.from({length:30},(_,i)=>i);
  const cycle = sites.map(n=>15*(Math.floor(n/5)%2)+5*(Math.floor(n/2)%3)+Math.floor(n/3)%5);
  const doubles = cycle.filter(n=>cycle.indexOf(n)!==cycle.lastIndexOf(n));
  const paired = [...doubles.sort((a,b)=>a-b), ...cycle.filter(n=>!doubles.includes(n))];
  const reverse = sites.map(n=>15*(Math.floor(n/3)%2)+5*(Math.floor(n/5)%3)+Math.floor(n/2)%5);
  const lists = {cycle,reverse,paired,matrix:sites};
  const x = t => 37 + t*480/90;
  const y = k => 198 - 5*k;
  const format = k => Number(k.toFixed(3)).toString();
  function plot(id,data) {
    item(id).setAttribute('d',data.map((v,i)=>(i?'L':'M')+x(i).toFixed(2)+' '+y(v).toFixed(2)).join(''));
  }
  // Compute every observed ordinate from integer counts, independently of the bound.
  const all = {};
  const upper = [0];
  for(let t=1;t<=90;t++){
    const s = t%30;
    upper.push(t<30 ? s*(30-s+Math.min(10,Math.floor(s/2)))/30 :
      (10*t+s*Math.min(10,30-s))/30);
  }
  plot('envelope',upper);
  for(const [name,words] of Object.entries(lists)){
    const curves = sites.map(start=>{
      const c=Array(30).fill(0), k=[0];
      for(let t=1;t<=90;t++) {
        c[words[(start+t-1)%30]]++;
        k.push(c.reduce((sum,m)=>sum+Math.max(0,t-30*m),0)/30);
      }
      return k;
    });
    const mean = upper.map((_,t)=>curves.reduce((sum,row)=>sum+row[t],0)/30);
    all[name] = {curves,mean};
  }
  function draw(){
    const t=Number(l.value), start=Number(a.value);
    const {curves,mean}=all[mode.value];
    const actual=curves[start];
    const count=actual[t];
    item('a-val').textContent=start;
    item('l-val').textContent=t;
    item('now').textContent=format(count);
    item('mean').textContent=format(mean[t]);
    item('bound').textContent=format(upper[t]);
    plot('actual',actual);
    plot('average',mean);
    item('cursor').setAttribute('d','M'+x(t)+' 18V198');
    item('point').setAttribute('cx',x(t));
    item('point').setAttribute('cy',y(count));
    item('plot-desc').textContent='At start '+start+' and length '+t+' the deficit is '+
      format(count)+' visits. Its mean is '+format(mean[t])+' and its sharp upper bound is '+format(upper[t])+'.';
    const row=Array.from({length:t},(_,i)=>lists[mode.value][(start+i)%30]);
    const absent=30-new Set(row).size;
    item('detail').textContent=absent+' of 30 words absent. '+
      (mode.value==='matrix' ? 'Every complete turn cancels. Only the unfinished turn contributes.' :
       t>=30 ? 'After a full turn, the three lists with ten missing words have the same mean. The cost at this start can still depend on the order.' :
       'Before one complete turn, each repeated pair adds one missing word. Move the start to change which pairs fit.');
  }
  for(const el of [l,a,mode]) el.addEventListener('input',draw);
  item('reset').addEventListener('click',()=>{l.value=8;a.value=0;mode.value='cycle';draw()});
  draw();
  panel.hidden=false;
})();
