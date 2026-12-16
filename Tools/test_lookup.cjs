// Usage: node Tools/test_lookup.cjs /path/to/Primorial_Theory_Navigation.html
// Test the local lookup with the built labels and a small event model.
// No network or browser. The HTML argument never supplies executable code.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

assert.equal(process.argv.length, 3, 'Give the navigation preview HTML filename');
const tools = fs.existsSync(path.join(__dirname, 'navigation.js')) ?
  __dirname : path.resolve('Tools');
const source = fs.readFileSync(path.join(tools, 'navigation.js'), 'utf8');
const page = fs.readFileSync(process.argv[2], 'utf8');
const blocks = [...page.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script\s*>/gi)];
if (page.includes('id="fw-grid"')) {
  assert.equal(blocks.length,2,'Expected tensor and lookup scripts');
  const first = blocks.shift();
  assert.equal(first[1],'');
  assert(first[2].trim() === fs.readFileSync(path.join(tools,'primorial_tensor.js'),'utf8').trim());
}
assert.equal(blocks.length, 1, 'Expected exactly one lookup script');
assert.equal(blocks[0][1].trim(), '', 'Unexpected script attributes');
assert(blocks[0][2].trim() === source.trim(), 'Script differs from Tools/navigation.js');

// The publisher emits quoted attributes escaped with Python html.escape.
function decode(text) {
  const names = {amp:'&',lt:'<',gt:'>',quot:'"',apos:"'",nbsp:'\u00a0'};
  return text.replace(/&(#x[\da-f]+|#\d+|[a-z]+);/gi, (_, value) => {
    if (value.startsWith('#')) {
      const hex = value[1].toLowerCase() === 'x';
      return String.fromCodePoint(parseInt(value.slice(hex ? 2 : 1), hex ? 16 : 10));
    }
    assert(Object.hasOwn(names, value), 'Unexpected named entity: '+value);
    return names[value];
  });
}
assert.equal(decode('A &amp; B &lt;&quot;&#x27;&#39;&gt; &amp;lt;'), 'A & B <"\'\'> &lt;');
const records = new Map();
for (const m of page.matchAll(/<([a-z][\w-]*)\b([^<>]*?)>/gi)) {
  if (!m[2].includes('data-find=')) continue;
  const attrs = Object.fromEntries([...m[2].matchAll(/\s+([\w:-]+)=(["'])(.*?)\2/gs)]
    .map(a => [a[1],decode(a[3])]));
  assert(attrs.id && attrs['data-find'], 'Search record without an ID or label');
  assert(!records.has(attrs.id), 'Repeated search entry '+attrs.id);
  records.set(attrs.id, {tag:m[1],label:attrs['data-find']});
}
const registry = fs.readFileSync(path.join(tools,'..','Ledger','navigation.tsv'),'utf8');
const types = new Set(['book','chapter','result','definition','symbol','equation','section','figure','check','unit']);
const expected = new Set();
for (const line of registry.trimEnd().split(/\r?\n/).slice(1)) {
  const [id,kind] = line.split('\t');
  if (types.has(kind)) expected.add(id);
}
assert.equal(records.size, expected.size, 'Search inventory');
for (const id of expected) assert(records.has(id), 'Missing searchable entry '+id);
assert([...records.values()].some(r => r.label.includes("Maxwell's demon")), 'Apostrophe decoding');
for (const id of ['lookup','query','matches','matches-count','search-results']) {
  assert(page.includes('id="'+id+'"'), 'Missing search control '+id);
}

const location = {hash:''}, elements = new Map();
let active, scrolled;
class Element {
  constructor(tag, id, hidden=false) {
    this.tagName = tag.toUpperCase();
    this.id = id;
    this.hidden = hidden;
    this.parentElement = null;
    this.open = false;
    this.children = [];
    this.handlers = {};
    this.attrs = {};
    this.value = this.textContent = '';
    this.dataset = {};
    if (id) elements.set(id,this);
  }
  append(node) { node.parentElement=this; this.children.push(node); }
  addEventListener(name,fn) { this.handlers[name]=fn; }
  setAttribute(k,v) { this.attrs[k]=v; }
  hasAttribute(k) { return Object.hasOwn(this.attrs,k); }
  replaceChildren(...kids) { this.children=[]; for (const c of kids) this.append(c); }
  emit(k,event={}) {
    let stopped=false;
    const preventDefault=()=>{stopped=true;};
    if (this.handlers[k]) this.handlers[k]({target:this,preventDefault,...event});
    return stopped;
  }
  querySelector(k) {
    if (k.toUpperCase()===this.tagName) return this;
    for (const n of this.children) {
      const child=n.querySelector(k);
      if (child) return child;
    }
  }
  closest(k) { return k.toUpperCase()===this.tagName ? this : this.parentElement?.closest(k); }
  focus() { active=this; this.emit('focus'); }
  scrollIntoView() { scrolled=this; }
  get hash() { return this.href; }
  click() {
    if (!document.emit('click',{target:this})) {
      location.hash=this.href;
      window.emit('hashchange');
    }
  }
  contains(n) { return n===this || this.children.some(c=>c.contains(n)); }
}

const window = new Element('window'), document = new Element('doc');
const input = new Element('input','query'), form = new Element('form','lookup',true);
const box = new Element('div','search-results',true), hits = new Element('ol','matches');
const status = new Element('p','matches-count');
form.append(input);
form.append(box);
box.append(hits);
box.append(status);
const nodes = Array.from(records, ([id,r]) => {
  const el=new Element(r.tag,id);
  el.dataset.find=r.label;
  return el;
});
document.querySelectorAll = k => { assert.equal(k,'[data-find]'); return nodes; };
document.createElement = k => new Element(k);
document.getElementById = k => elements.get(k);
vm.runInNewContext(source, {location,window,document}, {timeout:3000});
assert.equal(form.hidden,false);

const tests = [
  ['CH08.THM015','CH08.THM015'], ['ch09.thm011','CH09.THM011'],
  ['Chapter 11 eq 66a','CH11-eq-66a'], ['ch11 (67a)','CH11-eq-67a'],
  ['CH08-eq-25','CH08-eq-25'], ['25.4c','CH25-eq-4c'],
  ['fig 25.1a','fig-25.1a'], ['Figure 7.2b','fig-7.2b'], ['Fig 8.18','fig-8.18'],
  ['CH24.CONJ002','CH24.CONJ002'], ['CH27.CONJ001','CH27.CONJ001'],
  ['CH01','CH01'], ['Book IX','book-IX'], ['Arithmetic volume','def-arithmetic-volume'],
  ['Godel address','def-godel-address'], ["Maxwell's demon",'def-maxwells-demon'],
  ['μ arithmetic','def-mu-arithmetic'], ['lean-CH25.LEM001-3','lean-CH25.LEM001-3'],
  ['ThirtyPlaces markedVisits','lean-CH25.LEM001-3']
];
for (const [q,dest] of tests) {
  input.value=q;
  input.emit('input');
  assert.equal(box.hidden,false);
  assert.equal(input.attrs['aria-expanded'],'true');
  const first=hits.querySelector('a');
  assert.equal(first?.href,'#'+dest,q+' → '+first?.href);
  assert.equal(first.textContent, records.get(dest).label);
  assert(hits.children.length<=12);
  assert(input.emit('keydown',{key:'ArrowDown'}));
  assert.equal(active,first);
  const target=elements.get(dest);
  target.open=false;
  active=scrolled=null;
  assert(form.emit('submit'));
  assert.equal(location.hash,'#'+dest);
  assert.equal(active?.id,dest);
  assert.equal(scrolled?.id,dest);
  if (target.tagName==='DETAILS') assert(target.open, 'Closed target '+dest);
  assert.equal(box.hidden,true);
  input.focus();
  form.emit('keydown',{key:'Escape'});
  assert.equal(box.hidden,true);
}
input.value='chapter';
input.emit('input');
assert.equal(hits.children.length,12);
assert(status.textContent.startsWith('First 12 of '));
input.value='zzyzxz';
input.emit('input');
assert.equal(hits.children.length,0);
assert(status.textContent.startsWith('No matches'));
input.value='';
input.emit('input');
assert(box.hidden);
console.log('PASS | '+records.size+' searchable entries, '+tests.length+' lookup cases, limit, no results and empty input.');
console.log('Mock DOM covered ArrowDown, submit, fragment reveal, reopening details and Escape. No browser layout test.');
