// Optional lookup. Every original entry and route is part of the static document.
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const input = byId('query'), form = byId('lookup'), hits = byId('matches');
  const status = byId('matches-count'), box = byId('search-results');
  const normalize = s => s.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
    .replace(/[’']/g, '').replace(/[^a-z0-9μ]+/g,' ').trim();
  const records = Array.from(document.querySelectorAll('[data-find]'), node => ({
    id:node.id, label:node.dataset.find,
    key:normalize(node.dataset.find), number:normalize(node.id)
  }));
  function candidates(query) {
    const q = normalize(query);
    if (!q) return [];
    const chapter = q.match(/^(?:ch(?:apter)?\s*)?0*(\d{1,2})\s+(?:(?:eq(?:uation)?)\s*)?(\d+[a-z]?)$/);
    const fig = q.match(/^fig(?:ure)?\s*0*(\d{1,2})\s+(\d+[a-z]?)$/);
    const target = fig ? 'fig-'+Number(fig[1])+'.'+fig[2] :
      chapter ? 'CH'+chapter[1].padStart(2,'0')+'-eq-'+chapter[2] : '';
    const words = q.split(' '), best = [], first = [], rest = [];
    for (const r of records) {
      if (target === r.id || q === r.number || q === r.key) best.push(r);
      else if (r.key.startsWith(q+' ') || r.number.startsWith(q+' ')) first.push(r);
      else if (words.every(w => r.key.includes(w) || r.number.includes(w))) rest.push(r);
    }
    return best.concat(first, rest);
  }
  function dismiss() {
    box.hidden = true;
    input.setAttribute('aria-expanded','false');
  }
  function update() {
    hits.replaceChildren();
    if (!normalize(input.value)) { dismiss(); return; }
    const items = candidates(input.value);
    status.textContent = items.length>12 ? 'First 12 of '+items.length+' matches' :
      items.length ? items.length+' match'+(items.length===1?'':'es') :
        'No matches. Try a shorter name or a chapter number.';
    for (const item of items.slice(0,12)) {
      const row=document.createElement('li'), a=document.createElement('a');
      a.href='#'+item.id;
      a.textContent=item.label;
      row.append(a);
      hits.append(row);
    }
    box.hidden=false;
    input.setAttribute('aria-expanded','true');
  }
  function reveal() {
    dismiss();
    const node=byId(location.hash.slice(1));
    if (!node) return;
    let host=node.parentElement;
    while (host) {
      if (host.tagName==='DETAILS') host.open=true;
      host=host.parentElement;
    }
    if (node.tagName==='DETAILS') node.open=true;
    if (!node.hasAttribute('tabindex')) node.setAttribute('tabindex','-1');
    node.focus({preventScroll:true});
    node.scrollIntoView({block:'start'});
  }
  input.addEventListener('input',update);
  input.addEventListener('focus',update);
  input.addEventListener('keydown',e=>{
    if (e.key==='ArrowDown' && !box.hidden) {
      const first=hits.querySelector('a');
      if (first) {e.preventDefault(); first.focus();}
    }
  });
  form.addEventListener('submit',e=>{
    e.preventDefault();
    update();
    const a=hits.querySelector('a');
    if (a) a.click();
  });
  form.addEventListener('keydown',e=>{
    if(e.key==='Escape'){input.focus();dismiss();}
  });
  document.addEventListener('click',e=>{
    if (!form.contains(e.target)) dismiss();
    const a=e.target.closest('a');
    if(a && a.hash && a.hash===location.hash) {e.preventDefault();reveal();}
  });
  document.addEventListener('focusin',e=>{if(!form.contains(e.target))dismiss();});
  window.addEventListener('hashchange',reveal);
  form.hidden=false;
  if (location.hash) reveal();
})();
