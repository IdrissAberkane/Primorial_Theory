(() => {
  const box = document.getElementById('mom-lab');
  if (!box || typeof BigInt === 'undefined') return;
  const item = id => document.getElementById('mom-' + id);
  const L = item('l'), R = item('r');
  const fmt = n => n.toLocaleString('en-US');
  function render() {
    if (![L,R].every(el => /^\d+$/.test(el.value) && el.validity.valid)) {
      item('first').textContent = item('safe').textContent = '—';
      item('detail').textContent = 'Use whole numbers from 1 to a trillion sites and 0 to 10,000 classes.';
      return;
    }
    const l = BigInt(L.value), r = BigInt(R.value);
    const cost = 64n*r**3n + 448n*r**2n + 804n*r;
    const gain = 15n*l - cost;
    item('first').textContent = fmt(cost/15n + 1n);
    item('safe').textContent = fmt(gain > 0n ? (gain + 95n)/96n : 0n);
    item('detail').textContent = gain > 0n
      ? 'The signed bound is ' + fmt(gain) + ' divided by 96. A survivor count rounds up to an integer.'
      : 'The estimate allows zero survivors. It gives no construction of an empty window.';
  }
  for (const el of [L,R]) el.addEventListener('input', render);
  item('reset').addEventListener('click', () => {
    L.value = L.defaultValue;
    R.value = R.defaultValue;
    render();
  });
  render();
  box.hidden = false;
})();
