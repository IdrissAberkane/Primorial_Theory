/* Perpendicular horizontal launch coordinates, CH09.THM014.
   A blank horizontal slot is zero. Closing a run writes 1 + its length.
   In each 3D section the first launch is a marked entrance. */
function launchAddress(n,v=n.v){
 return [...Array.from({length:v},(_,i)=>i<n.v?1+(i?n.h[i-1]:0):0),n.k];
}
const launches=(()=>{
 const cache=new Map(), rankCache=new Map();
 const sums=[0,0,0,ACV.rows[1].length];
 for(let i=4;i<=9;i++)sums[i]=i===4?0:sums[i-1]+ACV.rows[i-2].length;
 function ranks(n){
   if(rankCache.has(n))return rankCache.get(n);
   const p=n.parent?ranks(n.parent).slice():[0,0];
   if(n.v>1&&n.word.endsWith('V'))p[n.v<=3?0:1]=1+sums[n.v]+n.parent.idx;
   rankCache.set(n,p);return p;
 }
 function roots(v){
   return ACV.rows[Math.max(0,v-3)];
 }
 function anchor(n,r){
   let a=n;
   while(a&&a.v>r.v)a=a.parent;
   return a===r;
 }
 function partFor(n,v){
   if(v<=3||n.v<v-3)return -1;
   let a=n;
   while(a.v>v-3)a=a.parent;
   return a.idx;
 }
 const world=(a,b,y)=>[a,y,b];
 function local(h){
   return world(h.length>=2?1+h[0]:h.length?0:-.74,h.length>=3?1+h[1]:0,h.reduce((a,b)=>a+b,0));
 }
 function pack(p,grouped){
   // The section root sits to the left of the first column. It is not a
   // member of that column. Vertical distances are exact X counts.
   p.xyz=new Map();p.hulls=[];p.holes=[];p.guides=[];
   const s=p.root.v;
   const cols=p.cols=[0,0,0];
   const coords=n=>{
     if(!grouped)return local(n.h.slice(s));
     const [a,b]=ranks(n);
     // Piecewise linear spacing by V number. Order within a slot is preserved.
     const spread=(q,first,last)=>{
       if(q===0)return 0;
       for(let v=first;v<=last;v++)if(q<=sums[v]+ACV.rows[v-1].length){
         return 1+(v-first)+(q-sums[v]-1)/ACV.rows[v-1].length;
       }
       return q;
     };
     return world(n.v?spread(a,2,3):-.55,spread(b,4,9),n.k);
   };
   for(const n of p.nodes){
     const q=coords(n);p.xyz.set(n,q);
     for(let i=0;i<3;i++)cols[i]=Math.max(cols[i],q[i]);
   }
   for(let j=1;j<p.rows.length;j++){
     const row=p.rows[j];
     for(let i=1;i<row.length;i++)if(row[i].parent!==row[i-1])p.guides.push([row[i-1],row[i]]);
     if(grouped&&j>1)continue;
     // Hull computation takes place in the integer run lattice, before
     // applying the affine change of basis or the display's axis scales.
     const raw=row.map(n=>n.h.slice(s));
     const list=raw.map(h=>j===1?[0,0,h[0]]:j===2?[h[0],0,h[1]]:h);
     const volume=[0,1,2].reduce((z,i)=>z*(1+Math.max(...list.map(t=>t[i]))),1);
     if(volume>140000||list.length>480){p.skipped=true;continue}
     const hull=siteHull(list);
     p.hulls.push({v:s+j,faces:hull.faces.map(f=>f.map(i=>row[i])),edges:hull.edges.map(e=>e.map(i=>row[i]))});
     for(const pt of hull.holes){
       const h=j===1?[pt[2]]:j===2?[pt[0],pt[2]]:pt;
       let prev=p.root,step=0,stopped=null;
       for(const run of h){
         let x=4n*prev.x+1n;step++;
         for(let t=0;t<run;t++){
           if(x%3n===0n){stopped={x,step:s+step,asked:run,done:t};break}
           x=((x%3n===2n?2n:4n)*x-1n)/3n;
         }
         if(stopped)break;
         prev={x};
       }
       p.holes.push({xyz:local(h),h:[...p.root.h,...h],v:s+j,stopped,root:p.root});
     }
   }
   return p;
 }
 function model(L){
   const {v,part,power}=L,deep=v>9,grouped=power&&!deep&&part<0&&v>=3;
   const family=v===5&&part<0?L.family??-1:-1;
   const source=family>=0?ACV.rows[1][family]:null;
   const key=[v,part,power,family].join('/');
   if(!deep&&cache.has(key))return cache.get(key);
   if(deep&&L.deepModel?.section===L.section)return L.deepModel;
   const panels=[],groupRoots=deep?[L.section.root]:grouped?[ACV.get('')]:roots(v);
   const all=deep?L.section.nodes:source?ACV.capped(v).filter(n=>anchor(n,source)):ACV.capped(v);
   const skip=groupRoots[0].v;
   const subsets=groupRoots.map(root=>({root,rows:Array.from({length:v-skip+1},()=>[]),nodes:[]}));
   const old=[];
   for(const n of all){
     if(n.v<skip){old.push(n);continue}
     let idx=0;
     if(groupRoots.length>1)idx=partFor(n,v);
     const p=subsets[idx];
     p.rows[n.v-skip].push(n);p.nodes.push(n);
   }
   const choices=subsets.map((p,i)=>({i,root:p.root,count:p.rows.at(-1).length,size:p.nodes.length}));
   for(let j=0;j<subsets.length;j++){
     if(part!==-1&&j!==part||!subsets[j].nodes.length)continue;
     const p=subsets[j];p.idx=j;p.top=p.rows.at(-1);panels.push(pack(p,grouped));
   }
   const nodes=part<0?all:panels[0].nodes;
   const holes=panels.flatMap(p=>p.holes);
   const m={launch:true,cumulative:true,tree:false,nodes,v,grouped,deep,choices,part,family,source,panels,holes,
     section:deep?L.section:null,old:part<0?old:[],hull:{holes,faces:[],edges:[]},
     start:source?1:part<0&&!deep?0:skip,loc:new Map(nodes.map((n,i)=>[n,i])),
     top:panels.flatMap(p=>p.top),skipped:panels.some(p=>p.skipped)};
   if(deep)L.deepModel=m;else cache.set(key,m);
   return m;
 }
 return {model,ranks,roots,partFor,anchor};
})();
