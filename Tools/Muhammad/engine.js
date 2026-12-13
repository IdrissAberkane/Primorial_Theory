/* Positive odd coordinates. The root loop C(1) = 1 is deleted. */
const ACV=(()=>{
  'use strict';
  const s=9/8, maxV=9;
  const rows=Array.from({length:maxV+1},()=>[]);
  const cells=rows.map(()=>[]), byWord=new Map(), caps=[];
  const phases=['B','C','A'];
  const palette={A:'#4a92e7',B:'#ed695b',C:'#39b982'};
  function emit(x,parent,op,v,h,treeParent){
    const word=parent ? parent.word+op : '';
    const a=(parent?.a??0)+(op==='A'?1:0);
    const c=(parent?.c??0)+(op==='C'?1:0);
    const k=a+c, idx=rows[v].length;
    const axis=op==='V'?parent.axis:v-1;
    const node={x,word,h,v,k,a,c,bits:x.toString(2).length,phase:phases[Number(x%3n)],
      weight:Math.pow(Number(3n*x+1n),-s),idx,stack:null,parent,treeParent,axis};
    node.stack=op==='V'?[...parent.stack,node]:[node];
    rows[v].push(node);
    (cells[v][k]??=[]).push(node);
    byWord.set(word,node);
    return node;
  }
  emit(1n,null,'',0,[],null);
  caps[0]=rows[0].slice();
  for(let v=1;v<=maxV;v++){
    // The full-budget V extensions of earlier sites form the coordinate-zero face.
    const base=[];
    for(const p of rows[v-1]){
      const oldEdge=p.treeParent ? base[p.treeParent.idx] : null;
      let y=emit(4n*p.x+1n,p,'V',v,[...p.h,0],oldEdge);
      base.push(y);
      // The mixed A/C run ends at the first B. There is no horizontal cutoff.
      while(y.phase!=='B'){
        const x=((y.phase==='A'?2n:4n)*y.x-1n)/3n;
        y=emit(x,y,y.phase,v,[...p.h,y.h[v-1]+1],y);
      }
    }
    caps[v]=caps[v-1].concat(rows[v]);
  }
  function stats(nodes){
    const mass={A:0,B:0,C:0},comp={A:0,B:0,C:0},counts={A:0,B:0,C:0};
    for(const node of nodes){
      const p=node.phase, x=node.weight-comp[p], next=mass[p]+x;
      comp[p]=(next-mass[p])-x;
      mass[p]=next;
      counts[p]++;
    }
    const total=mass.A+mass.B+mass.C;
    const shares={A:0,B:0,C:0};
    if(total) for(const p of phases) shares[p]=mass[p]/total;
    const sigma=total?Math.sqrt(phases.reduce((sq,p)=>sq+(shares[p]-1/3)**2,0)/3):null;
    return {n:counts.A+counts.B+counts.C,total,mass,shares,sigma,counts};
  }
  // Sum (18j+b)^(-s) for j>=0. Euler–Maclaurin at N=128 through B8.
  // The analytic remainder is bounded by the magnitude of the B8 term
  // (periodic Bernoulli bound), below 3e-21 before floating-point roundoff.
  function ambientSum(b){
    const N=128, z=N+b/18, r=1/(z*z);
    const t=s/(12*z), u=-t*(s+1)*(s+2)*r/60;
    const f=u*(-(s+3)*(s+4)*r/42), g=-f*(s+5)*(s+6)*r/40;
    let sum=Math.pow(18*z,-s)*(z/(s-1)+0.5+t+u+f+g);
    let error=0;
    for(let i=N-1;i>=0;i--){
      const term=Math.pow(18*i+b,-s)-error, next=sum+term;
      error=(next-sum)-term;
      sum=next;
    }
    return sum;
  }
  // Odd residues 5, 3, 1 modulo six have phases A, B, C respectively.
  const ambient={A:ambientSum(16),B:ambientSum(10),C:ambientSum(4)};
  const gradients=new Map();
  function color(node,mod=3){
    mod=Number(mod);
    if(mod===3) return palette[node.phase];
    if(!gradients.has(mod)){
      const mid=(mod-1)/2;
      gradients.set(mod,Array.from({length:mod},(_,r)=>{
        const b=r>mid?r-mod:r;
        const to=b<0?[56,127,219]:[40,182,125];
        return '#'+[177,189,200].map((n,i)=>
          Math.round(n+(to[i]-n)*(Math.abs(b)/mid)).toString(16).padStart(2,'0')).join('');
      }));
    }
    return gradients.get(mod)[Number(node.x%BigInt(mod))];
  }
  return {s,maxV,rows,ambient,stats,color,get:word=>byWord.get(word),
    capped:v=>caps[v]??[],cell:(k,v)=>cells[v]?.[k]??[]};
})();
