/* The static plate is complete before this optional inspector starts. */
(() => {
  'use strict';
  const by = id => document.getElementById('fw-' + id);
  const W = 210, H = 143, P = W * H;
  const bases = [2,3,5,7,11,13];
  const gcd = (a,b) => { while (b) [a,b] = [b,a%b]; return a; };
  const decimal = n => n.toLocaleString('en-US');
  const field = by('value'), removed = by('lose').getAttribute('fill');
  let selected = 15015, top = 13;
  function band(n,modulus) {
    const start = Math.min(P-10, Math.max(0,n-5));
    const label = by('band-labels');
    const slots = document.querySelectorAll('.pt-foreword .fw-band col');
    for (let k=1;k<=11;k++) {
      const m = start + k - 1;
      slots[k].className = m===n ? 'fw-picked' : '';
      label.cells[k].textContent = m;
      const passing = gcd(m,modulus) === 1;
      for (const q of bases) {
        const row = by('band-'+q);
        row.hidden = q>top;
        const residue = m % q;
        row.cells[k].textContent = residue.toString(q).toUpperCase();
        row.cells[k].className = residue===0 ? 'fw-multiple' : passing ? 'fw-coprime' : 'fw-other';
      }
    }
  }
  function show(n) {
    n = Math.min(P, Math.max(0, Math.round(n)));
    selected = n;
    field.value = n;
    const modulus = top === 13 ? P : 2310;
    const inBlock = n !== P;
    const row = Math.floor(n/W), col = n % W;
    const divisor = gcd(n,modulus);
    by('prev').disabled = n === 0;
    by('next').disabled = !inBlock;
    by('mark').setAttribute('visibility',inBlock ? 'visible':'hidden');
    by('mark').setAttribute('transform','translate('+(4*col+2)+' '+(4*row+2)+')');
    by('current').textContent = decimal(n);
    by('gcd').textContent = divisor === 1 ? 'Coprime to ' + decimal(modulus) :
      'Greatest common divisor · ' + decimal(divisor);
    for (const q of bases) {
      const line = by('row-'+q);
      line.hidden = q > top;
      const numeral = n.toString(q).toUpperCase();
      const last = document.createElement('b');
      last.className = n%q ? 'fw-unit':'fw-zero';
      last.textContent = numeral.slice(-1);
      line.cells[1].firstElementChild.replaceChildren(numeral.slice(0,-1),last);
      line.cells[2].className = last.className;
      line.cells[2].textContent = n%q;
    }
    band(n,modulus);
    let status;
    if (inBlock) {
      let horizontal = 0, vertical = 0;
      for (let a=0;a<W;a++) horizontal += gcd(W*row+a,modulus) === 1;
      for (let j=0;j<H;j++) vertical += gcd(W*j+col,modulus) === 1;
      status = decimal(n)+' = '+row+' × 210 + '+col+'. Row '+row+' has '+horizontal+
        ' survivors. Column '+col+' has '+(vertical || 'none')+'.';
    } else {
      status = '30,030 begins the next block. Its units repeat those of zero in every base shown.';
    }
    by('status').textContent = status;
  }
  function change(cut) {
    top = cut;
    const final = top === 13;
    for (const q of [11,13]) by(q).setAttribute('aria-pressed',String(q===cut));
    by('lose').setAttribute('fill',final ? removed : by('keep').getAttribute('fill'));
    by('loss').hidden = !final;
    by('total').textContent = final ? '5,760 coprime to 30,030' : '6,240 coprime to 2,310';
    by('period').textContent = final ? 'One period of 30,030 · Lines mark steps of 2,310.' :
      'Thirteen periods of 2,310 · Each band of eleven rows repeats.';
    show(selected);
  }
  by(11).onclick = () => change(11);
  by(13).onclick = () => change(13);
  by('prev').onclick = () => show(selected-1);
  by('next').onclick = () => show(selected+1);
  by('middle').onclick = () => show(15015);
  by('end').onclick = () => show(P);
  by('mirror').onclick = () => show(P-selected);
  field.onchange = () => show(Number.isFinite(field.valueAsNumber) ? field.valueAsNumber : selected);
  field.onkeydown = event => { if (event.key === 'Enter') field.onchange(); };
  by('grid').onclick = event => {
    const rect = by('grid').getBoundingClientRect();
    const a = Math.min(W-1,Math.max(0,Math.floor(W*(event.clientX-rect.left)/rect.width)));
    const j = Math.min(H-1,Math.max(0,Math.floor(H*(event.clientY-rect.top)/rect.height)));
    show(W*j+a);
  };
  change(13);
  document.querySelectorAll('.pt-foreword .fw-control').forEach(el => {el.hidden=false;});
  by('grid').classList.add('fw-active');
})();
