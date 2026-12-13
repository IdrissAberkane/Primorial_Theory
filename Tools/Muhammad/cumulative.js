/* Coordinates include the V at the beginning of each used block.
   Extending the ceiling appends zero axes and preserves every earlier edge. */
function blockAddress(n,budget){
 return Array.from({length:budget},(_,j)=>j<n.v?n.h[j]+1:0);
}
const nesting=(()=>{
 const yaw=-.56135,pitch=.43324;
 const cs=Math.cos(yaw),ss=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
 const axis=(x,y,z)=>[x*cs-y*ss*sp+z*ss*cp,y*cp+z*sp,-x*ss-y*cs*sp+z*cs*cp];
 const axes=[[0,0,2.77],[1,0,0],[0,1,0],
   axis(.63612,-.30153,.79),axis(.876,.592,-.83),axis(.782,-.652,-.55),
   axis(.417,.951,.49),axis(.995,-.22,.13),axis(.706,.39,-.64)];
 const cache=new Map();
 function model(v){
   if(cache.has(v))return cache.get(v);
   const nodes=ACV.capped(v),coords=nodes.map(n=>blockAddress(n,v)),points=coords.map(h=>{
    const p=[0,0,0];
    h.forEach((value,i)=>{for(let j=0;j<3;j++)p[j]+=value*axes[i][j]});
    return p;
   });
   const layers=Array.from({length:v+1},(_,i)=>ACV.capped(i).length);
   const hulls=[];
   for(let j=2;j<=Math.min(v,3);j++){
     const c=coords.slice(0,layers[j]).map(h=>[h[0],h[1],j===2?0:h[2]]);
     hulls[j]=siteHull(c);
   }
   const data={tree:false,cumulative:true,v,nodes,points,coords,layers,hulls,hull:{edges:[],faces:[],holes:[]}};
   cache.set(v,data);return data
 }
 return {model,yaw,pitch};
})();

/* The first 3 axes have literal 3D hulls. For later budgets the visible
   silhouette is the planar hull of the projected cumulative positions. */
function drawNestedShells(ctx,points,m,layer,line){
 const path=ps=>{
   ctx.beginPath();ctx.moveTo(ps[0].x,ps[0].y);
   for(let i=1;i<ps.length;i++)ctx.lineTo(ps[i].x,ps[i].y);
   ctx.closePath();
 };
 const turn=(p,q,r)=>(q.x-p.x)*(r.y-p.y)-(q.y-p.y)*(r.x-p.x);
 function contour(count){
   const sorted=points.slice(0,count).sort((a,b)=>a.x-b.x||a.y-b.y);
   const half=arr=>{
    let h=[];for(const p of arr){
     while(h.length>1&&turn(h[h.length-2],h[h.length-1],p)<=0)h.pop();
     h.push(p);
    }
    h.pop();return h;
   };
   return half(sorted).concat(half(sorted.reverse()))
 }
 ctx.save();
 for(let j=m.v;j>=2;j--){
   const hot=layer===j,cold=layer!==null&&j>layer;
   ctx.globalAlpha=cold?.14:1;
   if(j>3){
     const boundary=contour(m.layers[j]);
     path(boundary);ctx.fillStyle=hot?'#ffcd7912':'#82cbd004';ctx.fill();
     ctx.strokeStyle=hot?'#ffd18a':j===m.v?'#95cada95':'#95cada60';ctx.lineWidth=hot?2.3:1.15;
     ctx.setLineDash(hot?[]:[4,6]);ctx.stroke();ctx.setLineDash([]);
   }else{
     const hull=m.hulls[j];
     ctx.fillStyle=hot?'#fdc8771a':j===2?'#63e4d622':'#7fc5e20c';
     for(const face of hull.faces){path(face.map(idx=>points[idx]));ctx.fill()}
     for(const [a,b] of hull.edges)line(ctx,points[a],points[b],hot?'#f4cb92':j===2?'#7cdcccbb':'#97c6d583',hot?2.1:1.3,[5,6]);
   }
 }
 ctx.restore();
}
