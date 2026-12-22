(() => {
  const get = id => document.getElementById('term-' + id);
  const lab = get('lab');
  if (!lab) return;
  // Each pair gives two rows, their respective demands, private sites and shared sites.
  // Distinct pairs in the same cut have disjoint unions.
  const cases = {
    1000: [[[983,678,27,26],[997,140,28,27],1]],
    5000: [[[4679,522,66,34],[4679,524,66,34],44],
           [[4987,2380,77,76],[4999,856,77,76],1]],
    8192: [[[8161,3120,104,103],[8179,6447,109,108],1]],
    131040: [[[130639,76859,793,360],[130639,76861,793,360],442]]
  };
  const phases = {983:[678,452],997:[140,135],4679:[522,524,590,1503],
                  8161:[3120,4742],130639:[76859,76861]};
  function populate() {
    const choices = get('choices');
    choices.replaceChildren();
    for (const [a,b] of cases[get('z').value]) for (const [q] of [a,b]) {
      if (!phases[q] || get(q)) continue;
      const label = document.createElement('label');
      const menu = document.createElement('select');
      menu.id = 'term-' + q;
      for (const a of phases[q]) menu.add(new Option(String(a),String(a)));
      label.append('Phase at ' + q + ' ', menu);
      choices.append(label);
    }
  }
  function calculate() {
    const all = get('all').checked, k = Number(get('k').value);
    for (const menu of get('choices').querySelectorAll('select')) menu.disabled = all;
    let requested = 0, unpaid = 0;
    const notes = [];
    for (const [a,b,shared] of cases[get('z').value]) {
      const rows = [a,b].filter(([q,t]) => all || !get(q) || Number(get(q).value) === t);
      if (!rows.length) continue;
      const total = rows.reduce((v,r) => v+r[2],0);
      const space = rows.reduce((v,r) => v+r[3],0) + shared*Math.min(k,rows.length);
      const debt = Math.max(0,total-space,...rows.map(r => r[2]-r[3]-shared));
      requested += total;
      unpaid += debt;
      notes.push(rows.map(r => r[0]+' at '+r[1]).join(' and ') + ' need ' +
                 total+' units with '+space+' usable places.');
    }
    get('need').textContent = requested;
    get('paid').textContent = requested-unpaid;
    get('loss').textContent = unpaid;
    get('detail').textContent = notes.join(' ') + (all
      ? ' Clear “Require all ties” to choose one phase per prime.'
      : ' All selected rows outside the cut remain fully paid.');
  }
  lab.addEventListener('change', event => {
    if (event.target === get('z')) populate();
    calculate();
  });
  populate();
  calculate();
  lab.hidden = false;
})();
