(() => {
  const panel = document.getElementById('robin-exchange-lab');
  if (!panel) return;
  const el = key => document.getElementById('rx-'+key);
  const put = (key, text) => { el(key).textContent = text; };
  const decimal = x => Math.abs(x).toFixed(6);
  const n3 = b => Math.max(0, (1-3*b)/2);
  const n4 = b => Math.max(n3(b), (1-2*b)/3);
  const gamma = 0.5772156649015329;
  function show() {
    const n = Number(el('n').value);
    let remaining = n, R = 1, u, p, next, w = 1, S = 1;
    const flag = el('s').value;
    for (const q of [2,3,5,7,11,13,17]) {
      if (remaining === 1 && q>5) { next = q; break; }
      p = q;
      let ar = 1, term = 1;
      while (remaining % q === 0) {
        remaining /= q;
        term /= q;
        ar += term;
      }
      R *= ar;
      if (q === 2) { u = ar / 2; continue; }
      w *= 1-1/q;
      if (flag === 'all' || Number(flag) === q) S *= ar;
    }
    const rate = el('h');
    rate.options[0].disabled = R<2;
    if (R<2 && rate.value === 'tie') rate.value = 'robin';
    const mode = rate.value;
    const h = mode === 'tie' ? 2/R : mode === 'raw' ? 1 :
      2*Math.exp(-gamma)/Math.log(Math.log(n));
    const r = mode === 'tie' ? 1 : h*R/2;
    const a = h*u, Z = 1+r-a, b = a/Z;
    const visible = (Math.abs(1-r/S)+r-r/S)/Z;
    const before = Math.abs(1-r)/Z;
    put('x',decimal((1-a)/Z)); put('y',decimal((r-a)/Z)); put('b',decimal(b));
    put('gate','Through prime '+p+', the report rate is '+decimal(h)+'. The retained fraction is '+
      decimal(w*Z)+'. Adding '+next+' lowers it to '+decimal(w*Z*(1-1/next))+
      ' and leaves the three shares below unchanged.');
    el('base').value = before; el('flag').value = visible;
    put('d',decimal(before)); put('f',decimal(visible));
    put('part',flag === 'new' ? 'The prime '+next+' divides none of the retained draws. It rules out both reports together.' :
      'The flag marks '+decimal((r-r/S)/Z)+' of all retained trials. Each marked trial has the second answer alone.');
    put('three',decimal(n3(b))); put('four',decimal(n4(b)));
    put('infinite',decimal(b<=1/3 ? 1-2*b : (1-b)**2/(4*b)));
    const ref = a/(2-a);
    put('price',mode === 'robin' ?
      'At four positions the observed price '+decimal(n4(b))+
      (n4(b)<n4(ref) ? ' is below ' : ' reaches or exceeds ')+
      'the benchmark '+decimal(n4(ref))+'. At three the benchmark is '+decimal(n3(ref))+'. '+
      (n4(b)<n4(ref) ? 'Robin’s strict inequality holds at '+n+'.' : 'The strict test fails at '+n+'.') :
      'Choose the Robin rate for the strict comparison with the benchmark.');
  }
  for (const key of ['n','h','s']) el(key).addEventListener('change',show);
  show();
  panel.hidden = false;
})();
