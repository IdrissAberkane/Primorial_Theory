/* A rooted three-V section at a larger ceiling. The prefix is one path.
   The next three rows include every legal X continuation of every launch.
   A guard aborts the whole request rather than returning an incomplete row. */
const powerSection=(()=>{
  'use strict';
  const phases=['B','C','A'], maxRun=4096, maxNodes=16384;
  function build(B,h=[]){
    if(!Number.isInteger(B)||B<3||B>243)throw new RangeError('Choose a V ceiling from 3 to 243.');
    const limit=B-3;
    if(!Array.isArray(h)||h.length>limit)throw new RangeError('The prefix must leave three V actions available.');
    const choices=[],runs=[],rows=[],byWord=new Map();
    let remaining=maxNodes;
    function point(x,parent,op,address,idx,treeParent){
      if(--remaining<0)throw new RangeError('Section too large to draw in full. Choose a different prefix.');
      const word=parent?parent.word+op:'',v=address.length;
      const a=(parent?.a??0)+(op==='A'?1:0), c=(parent?.c??0)+(op==='C'?1:0);
      const n={x,word,h:address,v,k:a+c,a,c,idx,parent,treeParent,
        axis:op==='V'?parent.axis:v-1,phase:phases[Number(x%3n)],
        bits:x.toString(2).length,weight:Math.pow(Number(3n*x+1n),-9/8)};
      n.stack=op==='V'?[...parent.stack,n]:[n];
      byWord.set(word,n);
      return n;
    }
    // Index j is the number of X letters taken since this V.
    function column(p){
      let x=4n*p.x+1n;
      const values=[x];
      while(x%3n!==0n){
        if(values.length>maxRun)throw new RangeError('An X run exceeds the safety limit. No partial section is shown.');
        x=((x%3n===1n?4n:2n)*x-1n)/3n;
        values.push(x);
      }
      return values;
    }
    let root=point(1n,null,'',[],0,null);
    for(let i=0;i<limit;i++){
      const run=i<h.length?h[i]:0,values=column(root),max=values.length-1;
      if(!Number.isInteger(run)||run<0||run>max)
        throw new RangeError('At V '+(i+1)+' the allowed X counts are 0 through '+max+'.');
      const launch=point(values[0],root,'V',[...runs,0],0,null);
      root=launch;
      for(let j=1;j<=run;j++)root=point(values[j],root,root.phase,[...runs,j],j,root);
      runs.push(run);
      choices.push({v:i+1,run,max,values,launch,node:root});
    }
    // Only the parent chain extends outside the displayed section.
    root.idx=0;root.treeParent=null;rows.push([root]);
    for(let depth=1;depth<=3;depth++){
      const row=[],base=new Map();
      for(const parent of rows[depth-1]){
        const values=column(parent);
        let n=point(values[0],parent,'V',[...parent.h,0],row.length,base.get(parent.treeParent)??null);
        row.push(n);base.set(parent,n);
        for(let j=1;j<values.length;j++){
          n=point(values[j],n,n.phase,[...parent.h,j],row.length,n);
          row.push(n);
        }
      }
      rows.push(row);
    }
    return {B,limit,h:runs,root,rows,nodes:rows.flat(),choices,complete:true,get:word=>byWord.get(word)};
  }
  // Later runs are phase-dependent, so restart them at zero after an edit.
  function setRun(section,i,run){
    if(!Number.isInteger(i)||i<0||i>=section.limit)throw new RangeError('Invalid prefix position.');
    return build(section.B,[...section.h.slice(0,i),run]);
  }
  return {build,setRun};
})();
