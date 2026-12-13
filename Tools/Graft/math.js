// Chronological words in the odd coordinate, with the extra entrance 0.
const Graft = (() => {
  'use strict';
  const limit=2046, phase=x=>'BCA'[x%3], colors={B:'#ff786f',C:'#54dca4',A:'#67aeff'};
  function step(x,op) {
    if(op==='V') return 4*x+1;
    if(op==='A' && x%3===2) return (2*x-1)/3;
    if(op==='C' && x%3===1) return (4*x-1)/3;
    return null;
  }
  const ops=['V','A','C'];
  const order=(a,b)=>a.length-b.length || (a<b?-1:a>b?1:0);
  // A tree is identified by its nonempty, prefix-closed set of edge addresses.
  function make(words,root) {
    const list=[...new Set(words)].sort(order);
    const idx=new Map([['',0]]), nodes=[{word:'',op:'',p:-1,x:root,k:0,children:[]}];
    let k=0;
    for(const word of list){
      const p=idx.get(word.slice(0,-1)),op=word.at(-1),a=nodes[p];
      if(!a)throw Error('Missing prefix');
      const x=step(a.x,op);
      if(x===null)throw Error('Uncertified source');
      const t={word,op,p,x,k:a.k+(op!=='V'),children:[]};
      a.children.push(nodes.length);idx.set(word,nodes.length);nodes.push(t);k=Math.max(k,t.k);
    }
    const leaves=nodes.filter(n=>!n.children.length).map(n=>n.word);
    // moduli deeper than the board still have exact equality as a test here.
    const mod=3**k;
    return {key:list.join('.'),words:list,root,nodes,leaves,k,mod,r:root%mod,n:list.length};
  }
  function evaluate(t,x,board,max=limit,short=false) {
    if(x%t.mod!==t.r) return {why:'residue'};
    const values=[x], added=[];
    for(let i=1;i<t.nodes.length;i++){
      const n=t.nodes[i],p=values[n.p],y=step(p,n.op);
      if(y===null) return {why:'residue'};
      if(y===p)return {why:'loop'};
      if(y>max)return {why:'range',y};
      values.push(y);
      if(!board.has(y)) added.push(y);
    }
    if(!added.length)return {why:'duplicate',values};
    return short?added.length:{values,added};
  }
  const single=op=>make([op],{V:0,A:5,C:1}[op]);
  function create() {
    const board=new Map([[0,{x:0,word:'',parent:null,op:''}]]);
    const trees=new Map(ops.map(o=>[o,single(o)]));
    return {board,trees,moves:[],targets:new Map(),count:0};
  }
  function update(s) {
    const roots=[...s.board.keys()].sort((a,b)=>a-b);
    s.count=0;s.targets.clear();
    for(const t of s.trees.values()) {
      const starts=[];
      for(const x of roots){
        if(x%t.mod!==t.r) continue;
        const n=evaluate(t,x,s.board,limit,true);
        if(typeof n==='number')starts.push({x,n});
      }
      starts.sort((a,b)=>b.n-a.n||a.x-b.x);
      s.count+=starts.length;
      s.targets.set(t.key,starts);
    }
    return s;
  }
  // Save snapshots at every affected vertex, including all ancestors.
  // Added paths are also reusable by themselves, independent of sister branches.
  function commit(s,key,x,refresh=true) {
    const t=s.trees.get(key);
    if(!t||!s.board.has(x))return false;
    const plan=evaluate(t,x,s.board);
    if(plan.why)return false;
    const delta={key,x,added:plan.added,unlocks:[],before:s.count,changes:new Map()};
    const oldCounts=new Map();
    if(refresh)for(const [id,arr] of s.targets)oldCounts.set(id,arr.length);
    const roots=new Set();
    for(let i=1;i<t.nodes.length;i++){
      const n=t.nodes[i],y=plan.values[i],parent=plan.values[n.p];
      if(s.board.has(y))continue;
      s.board.set(y,{x:y,parent,word:s.board.get(x).word+n.word,op:n.op});
      let u=parent;
      while(u!==null&&!roots.has(u)){roots.add(u);u=s.board.get(u).parent}
    }
    function collect(words,root) {
      if(words.length<2)return;
      const key=words.slice().sort(order).join('.');
      if(!s.trees.has(key)){
        s.trees.set(key,make(words,root));delta.unlocks.push(key);
      }
    }
    for(const root of roots){
      const a=s.board.get(root).word,words=[];
      for(const {word} of s.board.values())if(word.length>a.length&&word.startsWith(a))words.push(word.slice(a.length));
      collect(words,root);
    }
    // A changed leaf also completes each of the suffix words on its path.
    for(const end of plan.added){
      let v=s.board.get(end),suffix='';
      while(v.parent!==null){
        suffix=v.op+suffix;
        if(suffix.length>1)collect([...suffix].map((_,i)=>suffix.slice(0,i+1)),v.parent);
        v=s.board.get(v.parent);
      }
    }
    s.moves.push(delta);
    if(refresh){
      update(s);
      for(const [id,arr] of s.targets)if(oldCounts.has(id)&&arr.length!==oldCounts.get(id))
        delta.changes.set(id,arr.length-oldCounts.get(id));
    }
    return delta;
  }
  function undo(s){
    const d=s.moves.pop();if(!d)return;
    d.added.forEach(x=>s.board.delete(x));d.unlocks.forEach(k=>s.trees.delete(k));
    update(s);return d;
  }
  function at(s,x) {
    const a=s.board.get(x).word,w=[];
    for(const {word} of s.board.values())if(word.length>a.length&&word.startsWith(a))w.push(word.slice(a.length));
    return w.length?s.trees.get(w.sort(order).join('.')):null;
  }
  // Best productive copy first, with a bias towards new branches over repeated Vs.
  function best(s) {
    let pick=null,score=-Infinity;
    for(const t of s.trees.values()){
      const targets=s.targets.get(t.key);
      if(!targets?.length)continue;
      const {x,n}=targets[0],value=8*n+Math.min(3,t.leaves.length)+(t.k?1:0)-t.n/1000-x/5000;
      if(value>score){pick={key:t.key,x};score=value}
    }
    return pick;
  }
  return {limit,phase,colors,step,make,evaluate,create,commit,update,undo,at,best,ops};
})();
if(typeof module!=='undefined'&&module.exports)module.exports=Graft;
