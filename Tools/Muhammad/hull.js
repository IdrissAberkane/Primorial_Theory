/* Integer hull of a displayed run section. Indices always refer to the
   original positions, even when a column has interior lattice sites. */
function siteHull(coords){
  const edges=[],faces=[],holes=[],result={edges,faces,holes};
  if(coords.length<2) return result;
  const sub=(u,v)=>[u[0]-v[0],u[1]-v[1],u[2]-v[2]];
  const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
  const cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
  const gcd=(a,b)=>{while(b){const r=a%b;a=b;b=r;}return Math.abs(a);};
  const key=p=>p.join(',');
  const taken=new Set(coords.map(key));
  const lo=coords[0].slice(),hi=lo.slice();
  // Only the two ends of each collinear vertical stack can be extreme.
  const columns=new Map();
  coords.forEach((p,i)=>{
    for(let d=0;d<3;d++){lo[d]=Math.min(lo[d],p[d]);hi[d]=Math.max(hi[d],p[d]);}
    const k=p[0]+','+p[1],c=columns.get(k);
    if(!c)columns.set(k,[i,i]);
    else if(p[2]<coords[c[0]][2])c[0]=i;
    else if(p[2]>coords[c[1]][2])c[1]=i;
  });
  const ids=[];
  for(const [a,b] of columns.values()){ids.push(a);if(a!==b)ids.push(b);}
  const base=coords[ids[0]],v=sub(coords[ids[1]],base);
  let normal=null;
  for(let i=2;i<ids.length;i++){
    const n=cross(v,sub(coords[ids[i]],base));
    if(n[0]||n[1]||n[2]){normal=n;break;}
  }
  if(!normal){
    // Rank one. The primitive direction advances exactly one lattice site.
    const d=v.findIndex(t=>t!==0);
    ids.sort((i,j)=>coords[i][d]-coords[j][d]);
    const i=ids[0],j=ids[ids.length-1],w=sub(coords[j],coords[i]);
    edges.push([i,j]);
    const m=gcd(w[0],gcd(w[1],w[2])),step=w.map(t=>t/m);
    for(let t=1;t<m;t++){
      const p=coords[i].map((x,u)=>x+t*step[u]);
      if(!taken.has(key(p)))holes.push(p);
    }
    return result;
  }
  const lines=new Set(),limits=[];
  function facet(on,n){
    // Project the whole face onto its largest coordinate minor and remove
    // collinear subdivisions by the monotone chain algorithm.
    const h=n.map(Math.abs),d=h.indexOf(Math.max(...h)),x=(d+1)%3,y=(d+2)%3;
    on.sort((i,j)=>coords[i][x]-coords[j][x]||coords[i][y]-coords[j][y]);
    function turn(i,j,k){
      const a=coords[i],b=coords[j],c=coords[k];
      return (b[x]-a[x])*(c[y]-a[y])-(b[y]-a[y])*(c[x]-a[x]);
    }
    function chain(list){
      const q=[];
      for(const i of list){
        while(q.length>1&&turn(q[q.length-2],q[q.length-1],i)<=0)q.pop();
        q.push(i);
      }
      q.pop();
      return q;
    }
    const ring=chain(on).concat(chain(on.slice().reverse()));
    if(n[d]<0)ring.reverse();
    for(let s=0;s<ring.length;s++){
      const i=ring[s],j=ring[(s+1)%ring.length],k=Math.min(i,j)+','+Math.max(i,j);
      if(!lines.has(k)){lines.add(k);edges.push([i,j]);}
    }
    // A fan gives outward triangles, with internal diagonals excluded from edges.
    for(let s=1;s+1<ring.length;s++)faces.push([ring[0],ring[s],ring[s+1]]);
    return ring;
  }
  const constrain=(n,p)=>limits.push([n,dot(n,p)]);
  if(ids.every(i=>dot(normal,sub(coords[i],base))===0)){
    // Rank two. Intersect the plane with its polygon's inward half-spaces.
    constrain(normal,base);
    constrain(normal.map(t=>-t),base);
    const ring=facet(ids.slice(),normal);
    ring.forEach((id,i)=>{
      const p=coords[id],q=coords[ring[(i+1)%ring.length]];
      constrain(cross(sub(q,p),normal),p);
    });
  }else{
    // Every supporting plane has a noncollinear triple of candidate sites.
    // In the supported V range all integer determinants are exact in Number.
    const seen=new Set(),m=ids.length;
    for(let i=0;i<m-2;i++){
      const a=coords[ids[i]];
      for(let j=i+1;j<m-1;j++){
        const ab=sub(coords[ids[j]],a);
        for(let l=j+1;l<m;l++){
          const n=cross(ab,sub(coords[ids[l]],a));
          if(!(n[0]||n[1]||n[2]))continue;
          const b=dot(n,a);
          let sign=0,both=false;
          for(let t=0;t<m;t++){
            const w=dot(n,coords[ids[t]])-b;
            if(w===0)continue;
            if(!sign)sign=w>0?1:-1;
            else if(sign*w<0){both=true;break;}
          }
          if(both)continue;
          const div=-sign*gcd(n[0],gcd(n[1],n[2]));
          const outward=n.map(t=>t/div),id=key(outward)+','+b/div;
          if(seen.has(id))continue;
          seen.add(id);
          constrain(outward,a);
          facet(ids.filter(p=>dot(n,coords[p])===b),outward);
        }
      }
    }
  }
  for(let a=lo[0];a<=hi[0];a++)
    for(let b=lo[1];b<=hi[1];b++)
      for(let c=lo[2];c<=hi[2];c++){
        const p=[a,b,c];
        if(!taken.has(key(p))&&limits.every(([n,d])=>dot(n,p)<=d))holes.push(p);
      }
  return result;
}
