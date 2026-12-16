// Exercise the generated choices in a minimal DOM. Only run the project's template.
'use strict';
const fs = require('node:fs'), vm = require('node:vm'), path = require('node:path');
const assert = require('node:assert/strict');
const page = fs.readFileSync(process.argv[2],'utf8');
const template = fs.readFileSync(path.join(__dirname,'mirror_laps.html.in'),'utf8');
const js = template.split('<script>')[1].split('</script>')[0];
const rows = JSON.parse(/const data=(.*?);\n/.exec(page)[1]);
const script = js.replace('@@DATA@@', JSON.stringify(rows));
assert.ok(page.includes(script));
const elems = {};
class Select{
  constructor(){this.options=[]}
  get selectedIndex(){return this.options.findIndex(x=>String(x.value)===this.value)}
  add(x){this.options.push(x)}
  replaceChildren(){this.options=[]}
}
for(const id of ['live','mixed','cost','note','diagram','rays','mode','depth']) elems[id]=new Select();
class Option{constructor(text,value){Object.assign(this,{text,value})}}
const document={getElementById:id=>elems[id]};
vm.runInNewContext(script,{document,Option},{timeout:2000});
assert.equal(elems.live.hidden,false);
let count=0;
for(const [k,cases] of Object.entries(rows)){
  elems.depth.value=k;
  elems.depth.onchange();
  assert.equal(elems.mode.options.length,cases.length);
  for (const [j,c] of cases.entries()){
    elems.mode.value=String(j);
    elems.mode.onchange();
    const [a,b]=c.rays,q=3**Number(k);
    assert.equal(a.length+b.length,q);
    assert.equal((a.p+a.length)%q,b.p);
    assert.ok(Math.max(a.cost,b.cost)<=q);
    assert.equal((elems.rays.innerHTML.match(/class="hit"/g)||[]).length,2);
    assert.equal((elems.diagram.innerHTML.match(/ A 169 169 /g)||[]).length,2);
    assert.doesNotMatch(elems.diagram.innerHTML+elems.rays.innerHTML,/NaN|undefined|Infinity/);
    count++;
  }
}
elems.mixed.onclick();
assert.match(elems.rays.innerHTML,/548 positions/);
assert.match(elems.note.textContent,/from 66 to 309/);
console.log(count,'choices and the shortcut passed.');
