// node Tools/test_foreword.cjs /path/to/Primorial_Theory_Foreword.html
// Only the checked-in source runs. The preview supplies the controls and SVG colours.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const page = fs.readFileSync(process.argv[2], 'utf8');
const source = fs.readFileSync(path.join(__dirname,'primorial_tensor.js'), 'utf8');
const scripts = [...page.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)];
const edition = page.includes('id="lookup"');
assert.equal(scripts.length, edition ? 2 : 1);
for (const block of scripts) assert.equal(block[1], '');
assert(scripts[0][2].trim() === source.trim(), 'Different tensor script');
if (edition) assert(scripts[1][2].trim() === fs.readFileSync(path.join(__dirname,'navigation.js'),'utf8').trim());

assert.ok(page.includes('The primorial matrix</div>'));
assert.ok(page.includes('<title>The primorial matrix</title>'));
assert.ok(page.includes('Selected primorial tensor column with primorial matrix residues'));
const nodes = new Map(), primes = [2,3,5,7,11,13];
for (const [,id,attrs] of page.matchAll(/\bid="fw-([^"]+)"([^>]*)>/g)) {
  assert(!nodes.has(id), 'Duplicate '+id);
  nodes.set(id, {fill: attrs.match(/ fill="([^"]+)"/)?.[1],
    getAttribute(k){ return this[k]; }, setAttribute(k,v){ this[k]=v; }});
}
const by = id => { assert(nodes.has(String(id)), 'Missing '+id); return nodes.get(String(id)); };
for (const q of primes) by('row-'+q).cells = [{},{firstElementChild:{
  replaceChildren(head,last){ this.text = head + last.textContent; }
}},{}];
const slots=Array.from({length:12},()=>({}));
for (const q of [...primes,'labels']) by('band-'+q).cells=slots.map(()=>({}));
by('grid').classList = {add(){}};
by('grid').getBoundingClientRect = () => ({left:10,top:20,width:420,height:286});
vm.runInNewContext(source, {document:{
  getElementById: id => by(id.slice(3)), createElement: () => ({}), querySelectorAll: x => x.endsWith(' col') ? slots : []
}});

function check(n,cut=13) {
  assert.equal(+by('value').value,n);
  assert.equal(by('mark').visibility,n===30030?'hidden':'visible');
  for (const q of primes) {
    const row = by('row-'+q);
    assert.equal(row.hidden,q>cut);
    const digits = row.cells[1].firstElementChild.text;
    assert.equal([...digits].reduce((v,d)=>v*q+'0123456789ABC'.indexOf(d),0),n);
    assert.equal(digits.slice(-1),'0123456789ABC'[n%q]);
    assert.equal(+row.cells[2].textContent,n%q);
  }
  const start = Math.max(0,Math.min(n-5,30020));
  for (let i=1;i<=11;i++){
    const m=start+i-1;
    assert.equal(+by('band-labels').cells[i].textContent,m);
    assert.equal(slots[i].className==='fw-picked',m===n);
    for(const q of primes){
      const cell=by('band-'+q).cells[i];
      assert.equal(by('band-'+q).hidden,q>cut);
      assert.equal(cell.textContent,'0123456789ABC'[m%q]);
      assert.equal(cell.className,! (m%q) ? 'fw-multiple' :
        primes.some(p=>p<=cut && m%p===0) ? 'fw-other' : 'fw-coprime');
    }
  }
  if (n===30030) return assert.match(by('status').textContent,/next block/);
  const j = Math.floor(n/210), a = n%210;
  const good = x => primes.every(q => q>cut || x%q);
  const count = (k,start,step) => Array.from({length:k},(_,i)=>start+i*step).filter(good).length;
  const expected = 'Row '+j+' has '+count(210,j*210,1)+' survivors. Column '+a+' has '+(count(143,a,210)||'none')+'.';
  assert(by('status').textContent.includes(expected),expected);
}
check(15015);
by('mirror').onclick(); check(15015);
by('value').valueAsNumber=13;
by('value').onkeydown({key:'Enter'}); check(13);
by(11).onclick(); check(13,11);
assert.match(by('total').textContent,/6,240/);
assert.match(by('gcd').textContent,/Coprime/);
assert.equal(by('keep').fill,by('lose').fill);
by(13).onclick(); check(13);
assert.match(by('total').textContent,/5,760/);
assert.notEqual(by('keep').fill,by('lose').fill);
by('mirror').onclick(); check(30017);
by('mirror').onclick(); check(13);
by('prev').onclick(); check(12);
by('grid').onclick({clientX:429,clientY:305}); check(30029);
by('next').onclick(); check(30030); assert(by('next').disabled);
by('mirror').onclick(); check(0); assert(by('prev').disabled);
by('middle').onclick(); check(15015);
by('end').onclick(); check(30030);
console.log('PASS | Tensor inspector event model, both cutoffs, digits, residues, row and column counts, mirrors and boundary.');
