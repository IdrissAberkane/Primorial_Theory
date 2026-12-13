// A cycle position starts at one. V3's signed ABC value is kept separately.
const Clock=(()=>{
 const E=PascalEngine, wheels=new Map();
 function wheel(k){
   if(!Number.isInteger(k)||k<1||k>12)throw new RangeError('Choose an integer k from 1 to 12');
   if(wheels.has(k))return wheels.get(k);
   const q=3**k, m=BigInt(q), index=new Uint32Array(q), residue=new Uint32Array(q+1);
   let x=1;
   for(let j=1;j<=q;j++){
     if(index[x])throw Error('Short V-cycle');
     index[x]=j; residue[j]=x; x=(4*x+1)%q;
   }
   if(x!==1)throw Error('Incomplete V-cycle');
   const c={q,m,k,label:y=>index[Number(E.mod(BigInt(y),m))],residue:j=>residue[j],shift:(j,t)=>1+Number(E.mod(BigInt(j)-1n+BigInt(t),m))};
   wheels.set(k,c);return c;
 }
 const abc=y=>['B','C','A'][Number(E.mod(y,3n))];
 const annotate=(addr,n,N,clock,t=0,op='',pre=null)=>{
   const y=E.lift(addr),phase=clock.label(y);
   return {addr,n,N,y,phase,t,op,pre,word:addr.word,h:E.height(addr),type:abc(y),r:Number(y%clock.m)};
 };
 function section(addr,n,N,clock){
   const root=annotate(addr,n,N,clock),items=[],rows=[];
   let a=addr;
   if(n>0)for(let t=0;t<=N;t++){
     const x=E.lift(a),op=E.legalX(a);
     let child=null;
     if(n>1&&op){
       child=annotate(E.step(a,op),n-1,N-t,clock,t,op,x);
       items.push(child);
     }
     rows.push({addr:a,x,t,op,child,phase:clock.label(x),r:Number(x%clock.m),type:abc(x)});
     if(t<N)a=E.step(a,'V');
   }
   return {root,items,rows};
 }
 // A count uses the remaining trits, never a one-based label as an X input.
 const countCache=new Map();
 function count(x,n,N){
   if(n===0)return 1;
   if(n===1)return N+1;
   const q=3n**BigInt(n-1);
   let z=x%q,total=N+1;const key=[z,n,N].join('/');
   if(countCache.has(key))return countCache.get(key);
   for(let t=0;t<=N;t++){
     const c=z%3n;
     if(c!==0n)total+=count(((c===1n?4n:2n)*z-1n)/3n,n-1,N-t);
     z=(4n*z+1n)%q;
   }
   countCache.set(key,total);return total;
 }
 function fromWord(word){
   let a=E.root();for(const op of word){if(!'ACV'.includes(op))throw Error('Unknown step');a=E.step(a,op);}return a;
 }
 return {wheel,abc,section,count,fromWord};
})();
