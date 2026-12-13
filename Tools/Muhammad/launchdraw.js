/* Map a horizontal pair and the X axis to a shared orthographic camera.
   The 4- and 5-topes are arranged by translation after projection, so
   neighbouring sections retain parallel axes under every orbit. */
const launchDraw=(()=>{
 const blue='#b09af8',green='#74dfd0',gold='#ffd08a',cold='#7f9cb6';
 const clamp=(n,l,h)=>Math.max(l,Math.min(h,n));
 const short=(x,len=7)=>{const s=String(x);return s.length<=len?s:s.slice(0,3)+'…'+s.slice(-3)};

 function txt(c,x,y,t,color,size=12,weight=600,anchor='center'){
   c.font=weight+' '+size+'px -apple-system, BlinkMacSystemFont, Arial, sans-serif';c.textAlign=anchor;c.textBaseline='middle';c.fillStyle=color;c.fillText(t,x,y)
 }
 function box(c,x,y,w,h,r,fill){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=fill;c.fill()}
 function head(c,p,q,fill,t=.56,s=4.4){
   const u=q.x-p.x,v=q.y-p.y,d=Math.hypot(u,v);if(d<s*5)return;
   const a=s*u/d,b=s*v/d,x=p.x+t*u,y=p.y+t*v;
   c.beginPath();c.moveTo(x+a,y+b);c.lineTo(x-a+.81*b,y-b-.81*a);c.lineTo(x-a-.81*b,y-b+.81*a);c.closePath();c.fillStyle=fill;c.fill();
 }
 function muted(s,n){
   return s.layer!==null?n.v!==s.layer:s.range?!(n.v>=s.range[0]&&n.v<=s.range[1]):false;
 }
 function layout(m,W,H,az,alt,mag,dx,dy){
   const c=Math.cos(az),sn=Math.sin(az),q=Math.cos(alt),sp=Math.sin(alt);
   const count=m.panels.length,small=W<540,many=count>1,six=count>=5;
   const cols=six?(W<510?2:3):many&&W<440?1:count;
   const rowCount=Math.ceil(count/cols),top=m.old.length?32:0;
   const cellW=W/cols,cellH=(H-top)/rowCount;
   const left=0,labels=many?24:0;
   const project=([x,y,z])=>[x*c-z*sn,-x*sn*sp+y*q-z*c*sp,x*sn*q+y*sp+z*c*q];
   const place=(x,y,z=0)=>({x:W/2+(x-W/2)*mag+dx,y:H/2+(y-H/2)*mag+dy,z,x0:x-W/2,y0:y-H/2});
   const map=new Map(),parts=[],missing=[];
   if(m.old.length){
     const x0=W/2-(m.old.length-1)*23+20;
     m.old.forEach((n,j)=>map.set(n,{...place(x0+46*j,16),node:n,rad:10,old:true}));
   }
   for(let j=0;j<count;j++){
     const p=m.panels[j],span=p.rows.length-1;
     const lastRow=Math.floor(j/cols)===rowCount-1;
     const x0=left+(j%cols+(lastRow?(cols*rowCount-count)/2:0))*cellW,y0=top+Math.floor(j/cols)*cellH;
     const allowance=Math.min(36,cellH*.108,cellW*.115),pad=Math.max(9,allowance);
     const width=cellW-2*pad,height=cellH-2*pad-labels;
     const proportion=clamp(width/Math.max(1,height),.6,2.4);
     const tall=Math.max(1,p.cols[1]);
     const xLen=span===1?1.9:span===2?2.45:clamp(tall*.44,2.1,7.3);
     const zLen=clamp(tall*.25,1.5,4.4);
     const squeeze=span===3&&!m.grouped?(many?.90:m.v===3?.68:.88):1;
     const xs=squeeze*xLen*(span>1?clamp(proportion*.78,.7,1.68):1);
     const zs=squeeze*zLen*clamp(proportion*.77,.74,1.64);
     const transform=([x,y,z])=>project([x*xs,y,z*zs]);
     let xl=Infinity,xh=-Infinity,yl=Infinity,yh=-Infinity;
     const positions=[];
     for(const n of p.nodes){
       const pt=transform(p.xyz.get(n)),[x,y]=pt;
       xl=Math.min(xl,x);xh=Math.max(xh,x);yl=Math.min(yl,y);yh=Math.max(yh,y);positions.push(pt);
     }
     const scale=Math.max(.08,Math.min(width/Math.max(.7,xh-xl),height/Math.max(.7,yh-yl),Math.min(width,height)*.92));
     const centerX=x0+cellW/2,centerY=y0+labels+(cellH-labels)/2;
     const draw=([x,y,z])=>place(centerX+(x-(xh+xl)/2)*scale,centerY-(y-(yh+yl)/2)*scale,z*scale);
     const points=positions.map(draw);
     const minD=(span>=3||m.grouped)?.30:.34;
     for(let k=0;k<p.nodes.length;k++){
       const n=p.nodes[k],o=points[k];
       let nearest=Infinity;
       if(points.length<=280){
         for(let a=0;a<points.length;a++)if(k!==a){
           const u=o.x0-points[a].x0,v=o.y0-points[a].y0;
           nearest=Math.min(nearest,u*u+v*v);
         }
         nearest=Math.sqrt(nearest);
       }
       const maxR=span<=1?30:span===2?22:many?six?7.2:11:17.5;
       const rad=m.grouped&&span>=9?(n.v<2?6:n.v<4?3.9:n.v<6?2.2:1.04):
        Math.max(1.7,Math.min(maxR,scale*minD,nearest*.395,pad*.89));
       Object.assign(o,{node:n,rad,panel:j});map.set(n,o);
     }
     for(const g of p.holes)missing.push({...draw(transform(g.xyz)),gap:g,r:clamp(scale*mag*.155,1.4,many?5:10)});
     parts.push({p,scale,origin:place(x0,y0),end:place(x0+cellW,y0+cellH),panel:j});
   }
   const screen=m.nodes.map((n,i)=>Object.assign(map.get(n),{i}));
   return {screen,map,parts,missing,project,mag,place,count,small,many,six,top,W,H};
 }
 function behind(ctx,m,s,f,selected,over,line,circ){
   const {map,parts,missing,small,many,six,place,mag,W,H}=f;
   const path=new Set();for(let n=selected;n;n=n.parent)path.add(n);
   const start=m.deep?m.v-3:m.start;
   const visible=(a,b)=>a&&b&&Math.max(a.x,b.x)>=0&&Math.min(a.x,b.x)<=W&&Math.max(a.y,b.y)>=0&&Math.min(a.y,b.y)<=H;
   ctx.save();
   if(m.old.length){
     const p=map.get(m.old[0]);
     txt(ctx,p.x-22,p.y,'Earlier',cold,11,500,'right');
     for(const n of m.old.slice(1))line(ctx,map.get(n.parent),map.get(n),cold,1.3);
   }
   for(const {p,origin,end,panel} of parts){
     const root=p.root;
     if(many){
       const w=end.x-origin.x,h=end.y-origin.y,hot=map.get(selected)?.panel===panel;
       if(w>12&&h>12){
         box(ctx,origin.x+3,origin.y+2,w-6,h-5,10,hot?'#80dac609':'#8cb7df04');
         ctx.lineWidth=1;ctx.strokeStyle=hot?'#84ddcd52':'#779bb327';ctx.stroke();
       }
       const x=(origin.x+end.x)/2;
       const title=m.v===5?(root.h[0]?'3':'5')+' → '+root.x:String(root.x);
       txt(ctx,x,origin.y+14,title+'  ·  '+p.top.length+' on D'+m.v,hot?green:'#bdcedb',small?10:12,600);
     }
     if(s.hull)for(const h of p.hulls){
       const active=h.v===(s.layer??m.v),t=h.v-root.v;
       const col=t===1?green:t===2?blue:gold;
       ctx.globalAlpha=s.layer!==null&&!active?.19:1;
       ctx.fillStyle=col+(active?'12':'0a');
       for(const face of h.faces){
         const [a,b,c]=face.map(n=>map.get(n));
         ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.lineTo(c.x,c.y);ctx.closePath();ctx.fill();
       }
       for(const edge of h.edges){
         const a=map.get(edge[0]),b=map.get(edge[1]);
         if(visible(a,b))line(ctx,a,b,col+(active?'b3':'86'),many?1:1.52);
       }
     }
     ctx.globalAlpha=1;
     if(s.bridges)for(const [a,b] of p.guides){
       const pa=map.get(a),pb=map.get(b);
       if(!visible(pa,pb))continue;
       const t=a.v-root.v,hot=a.v===(s.layer??m.v);
       let ink=hot?gold:t===2?blue:green;
       ctx.globalAlpha=muted(s,a)?.05:m.grouped&&a.v>5?.16:hot?.89:.53;
       line(ctx,pa,pb,ink,many||m.grouped&&a.v>5?1:1.8,[4,4]);
     }
     ctx.globalAlpha=1;
     const strong=[];
     for(const n of p.nodes){
       if(n===root)continue;
       const q=map.get(n),a=map.get(n.parent);if(!visible(a,q))continue;
       const vStep=n.word.endsWith('V'),launch=n.v-root.v;
       const col=!vStep?'#e1eff9':launch===1?'#98acbf':(m.grouped?n.v<=3:launch===2)?blue:green;
       const hot=path.has(n);
       if(hot){strong.push([a,q,col,vStep]);continue}
       const dense=m.grouped&&n.v>4;
       ctx.globalAlpha=muted(s,n)?.095:dense?n.v<7?.38:.095:vStep?.78:.93;
       line(ctx,a,q,col,dense?.85:many?1.1:vStep?1.65:2.1);
       if(vStep&&!dense&&!six)head(ctx,a,q,col,.56,many?3.2:4.7);
     }
     ctx.globalAlpha=1;
     for(const [a,q,col,vStep] of strong){
       line(ctx,a,q,col+'24',many?4.5:7);line(ctx,a,q,col,many?1.75:2.65);
       if(vStep)head(ctx,a,q,col,.56,many?3.5:5);
     }
   }
   if(s.gaps)for(const o of missing){
     if(o.x<0||o.y<0||o.x>W||o.y>H)continue;
     const hot=over?.gap===o.gap,same=s.gap===o.gap;
     ctx.globalAlpha=muted(s,o.gap)?.15:.94;
     const r=o.r,c=hot||same?'#ffcd85':'#8ea5b8';
     circ(ctx,o,r,hot||same?'#533f25':'#13202d',c,1.2);
     if(r>=3)for(const k of [-1,1])line(ctx,{x:o.x-r*.43,y:o.y-k*r*.43},{x:o.x+r*.43,y:o.y+k*r*.43},c,1.2);
   }
   ctx.restore();
 }
 function labels(ctx,m,s,f,visible,selected,over,circ,line){
   const {many,small,mag,W,H,project}=f;
   const t=m.panels[0].root.v;
   ctx.save();
   if(!many&&m.v>t+1&&W>=405&&H>=240){
     const corner={x:48,y:58};
     const axes=[[[0,1,0],'X','#d5e5f6'],[[1,0,0],m.grouped?'V2–3':'V'+(t+2),blue]];
     if(m.v>t+2&&(!m.grouped||m.v>3))axes.push([[0,0,1],m.grouped?'V4–9':'V'+(t+3),green]);
     if(!visible.some(o=>o.x<110&&o.y<112)){
       for(const [v,label,col] of axes){
         const [x,y]=project(v),end={x:corner.x+31*x,y:corner.y-31*y};
         line(ctx,corner,end,col,1.8);head(ctx,corner,end,col,.86,3);
         txt(ctx,corner.x+43*x,corner.y-43*y,label,col,11);
       }
       circ(ctx,corner,2.6,'#a9c1d6');
     }
   }
   const placed=[];
   for(let i=visible.length-1;i>=0;i--){
     const o=visible[i],n=o.node,r=o.r,hot=n===selected||n===over?.node;
     if(!hot&&muted(s,n))continue;
     if(hot){
       circ(ctx,o,r+4.4,null,n===selected?'#fff':'#cfe6f3',1.6);
       if(n===selected)circ(ctx,o,r+7.5,null,'#7bdfc969',1.2);
     }else if(n.v===(s.layer??m.v)&&r>=5) circ(ctx,o,r+1.6,null,gold,1);
     if(!s.labels||(!hot&&r<4.2))continue;
     const v=short(n.x,8);
     const font=Math.min(17,r*1.03,1.82*r/(.595*v.length+.17));
     ctx.textAlign='center';ctx.textBaseline='middle';
     const inside=font>=9.3;
     if(!inside&&!hot&&many&&r<6.2)continue;
     const fs=inside?font:Math.max(10,Math.min(12,r+3)),width=fs*.665*v.length+8;
     let x=o.x,y=o.y;
     if(!inside){
       const d=hot?r+7:r+3;
       const spots=[[x+d+width/2,y],[x-d-width/2,y],[x,y-d-8],[x,y+d+8]];
       const free=([a,b])=>a>=width/2&&a<W-width/2&&b>8&&b<H-8&&
         !placed.some(p=>Math.abs(p.y-b)<14&&Math.abs(a-p.x)<(width+p.w)/2)&&
         !visible.some(z=>z!==o&&Math.abs(a-z.x)<z.r+width/2&&Math.abs(b-z.y)<z.r+8);
       const pos=spots.find(free);
       if(!pos&&!hot)continue;
       [x,y]=pos||[clamp(x,width/2,W-width/2),clamp(y-d-8,8,H-8)];
       placed.push({x,y,w:width});box(ctx,x-width/2,y-7.5,width,15,4,'#0b1826ef');
     }
     ctx.font='600 '+fs+'px -apple-system, BlinkMacSystemFont, Arial, sans-serif';
     ctx.strokeStyle='#07152599';ctx.lineWidth=2;ctx.strokeText(v,x,y+.55);ctx.fillStyle='#f9fcff';ctx.fillText(v,x,y+.55);
   }
   ctx.restore();
 }
 return {layout,behind,labels,muted,short};
})();
