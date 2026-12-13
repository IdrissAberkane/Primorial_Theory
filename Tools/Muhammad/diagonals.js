/* V launches a vertical run. The rank of the terminal V extension tells
   us which horizontal line an endpoint occupies. No rank is an extra step. */
const diagonalLayout=(()=>{
 const cache=new Map();
 const tones=['#a4b9ce','#7de0ce','#a99aed','#68bbe9','#e094ae','#65c9ad','#97a9e3','#e39680','#79cbe4','#87cba1'];
 const name=j=>'D'+'₀₁₂₃₄₅₆₇₈₉'[j];
 const tint=(j,m)=>j===m.v?'#f6c477':tones[j];
 function model(v,binary=false){
   const key=v+'|'+binary;
   if(cache.has(key))return cache.get(key);
   const basic=nesting.model(v), groups=[],points=[];
   const ranks=new Map();
   for(const a of ACV.rows[v]){
    let p=a;
    for(;;){
     ranks.set(p,a.idx);
     if(!p.parent||!p.word.endsWith('V'))break;
     p=p.parent;
    }
   }
   let maxBits=1;
   for(let j=0;j<=v;j++){
     let column=-1,used=new Set();
     const row=ACV.rows[j],start=points.length;
     for(const n of row){
       const newRun=n===row[0]||n.word.endsWith('V');
       if(binary?column<0||used.has(n.bits)||Math.abs(n.bits-row[n.idx-1].bits)>1:newRun){column++;used.clear()}
       if(binary)used.add(n.bits);
       maxBits=Math.max(n.bits,maxBits);
       // The complementary ordinate supplies genuine depth while preserving
       // the original x and y coordinates of both front projections.
       const rank=ranks.get(n);
       points.push([column,binary?n.bits-1:rank,binary?rank:n.bits-1]);
     }
     groups.push({j,start,count:row.length,columns:column+1});
   }
   const data={...basic,diagonal:true,binary,points,groups,maxBits,height:binary?maxBits:ACV.rows[v].length};
   cache.set(key,data);return data;
 }
 // Expand adjacent exact-V rows independently along x. All equal y values
 // remain equal. Shrinking dense rows still leaves earlier diagonals visible.
 function fit(m,W,H){
   const narrow=W<560, space=m.binary?(narrow?37:55):0;
   const top=m.v===0?0:(H>320?48:32),bottom=H>320?32:22;
   const width=Math.max(50,W-space-(narrow?22:38)),height=Math.max(40,H-top-bottom);
   const x0=space+(narrow?0:4)+(W-space-width)/2;
   const y0=m.v===0?H/2:H-bottom;
   const weights=m.groups.map(g=>m.binary?g.columns:.46+Math.pow(g.columns,.82));
   const sum=weights.reduce((a,b)=>a+b,0);
   const minWidth=Math.min(narrow?32:53,width*(m.binary?.49:.74)/weights.length);
   const dy=height/Math.max(1,m.height-1);
   const depthSteps=Math.max(1,(m.binary?ACV.rows[m.v].length:m.maxBits)-1);
   const depth=.78*Math.min(height,width),dz=depth/depthSteps;
   const out=[],cols=[];let left=x0;
   for(const g of m.groups){
     const w=minWidth+(width-minWidth*weights.length)*weights[g.j]/sum;
     const step=w/g.columns;
     const mid=left+w/2;
     cols.push({left,mid,right:left+w,step});
     for(let i=g.start;i<g.start+g.count;i++){
       const [x,y,z]=m.points[i];
       out.push([m.v===0?0:left+step*(x+.5)-W/2,H/2-y0+dy*y,m.v===0?0:dz*z-depth/2]);
     }
     left+=w;
   }
   return {out,cols,dy,x0,y0,top,depth,dz};
 }
 // In orbit the equal-length sheet is anchored in world coordinates.
 // A fixed screen grid would give incorrect bit readings after a drag.
 function bitPlane(ctx,m,frame,selected,W,H,project,ln,text){
   const x0=frame.cols[0].left-W/2,x1=frame.cols[m.v].right-W/2;
   const y0=H/2-frame.y0,y1=y0+(m.height-1)*frame.dy;
   const z0=-frame.depth/2,z1=-z0;
   const corner=(x,b,t)=>project(m.binary?[x,y0+frame.dy*b,t]:[x,t,z0+frame.dz*b]);
   const low=m.binary?z0:y0,high=m.binary?z1:y1;
   const band=b=>[corner(x0,b,low),corner(x1,b,low),corner(x1,b,high),corner(x0,b,high)];
   const a=band(0),b=band(m.maxBits-1),sheet=band(selected.bits-1);
   const gray='#94b6d02e';
   for(let j=0;j<4;j++){
     ln(ctx,a[j],b[j],gray,1);
     ln(ctx,a[j],a[(j+1)%4],gray,1);
     ln(ctx,b[j],b[(j+1)%4],gray,1);
   }
   for(let j=1;j<m.maxBits-1;j++){
     if(j===selected.bits-1)continue;
     const c=band(j);
     ln(ctx,c[0],c[1],'#95aec825',1,[3,5]);
   }
   for(const g of m.groups.slice(1)){
     const x=frame.cols[g.j].left-W/2;
     ln(ctx,project([x,y0,z0]),project([x,y0,z1]),'#95aec82a',1,[3,5]);
   }
   ctx.beginPath();sheet.forEach((v,i)=>i?ctx.lineTo(v.x,v.y):ctx.moveTo(v.x,v.y));ctx.closePath();
   ctx.fillStyle='#73deca10';ctx.fill();
   for(let j=0;j<4;j++)ln(ctx,sheet[j],sheet[(j+1)%4],'#77d6c78c',1.25);
   const label=selected.bits+(selected.bits===1?' bit':' bits');
   const start=sheet.reduce((p,q)=>p.x+.12*p.y<q.x+.12*q.y?p:q);
   const x=Math.max(29,Math.min(W-29,start.x)),y=Math.max(12,Math.min(H-12,start.y-10));
   if(start.x>=-26&&start.x<=W+26&&start.y>-10&&start.y<H+10){
     ctx.fillStyle='#112a31';ctx.beginPath();ctx.roundRect(x-25,y-9,50,18,6);ctx.fill();
     text(x,y+.4,label,'#8de6da',11,600);
   }
 }
 function diagram(ctx,m,screen,s,frame,selected,W,H,mag,dx,dy,ln,project,tilt){
   const X=a=>W/2+dx+(a-W/2)*mag;
   const Y=a=>H/2+dy+(a-H/2)*mag;
   const dim=n=>s.layer!==null&&s.layer!==n.v;
   const hot=s.layer===null?m.v:s.layer;
   const small=W<560;
   const text=(x,y,t,c,s=11,weight=600,anchor='center')=>{
     ctx.textAlign=anchor;ctx.textBaseline='middle';ctx.fillStyle=c;
     ctx.font=weight+' '+s+'px -apple-system, BlinkMacSystemFont, Arial, sans-serif';ctx.fillText(t,x,y)
   };
   ctx.save();ctx.globalAlpha=1;
   if(tilt&&m.v>0){
     ctx.globalAlpha=tilt;
     bitPlane(ctx,m,frame,selected,W,H,project,ln,text);
   }
   ctx.globalAlpha=1-tilt;
   if(tilt<1&&m.binary&&m.v>0){
     const h=frame.dy*mag;
     for(let b=1;b<=m.maxBits;b++){
       const y=Y(frame.y0-(b-1)*frame.dy);
       if(y<8||y>H-5)continue;
       const picked=selected.bits===b;
       if(picked){ctx.fillStyle='#73deca10';ctx.fillRect(0,y-h*.45,W,h*.9)}
       ln(ctx,{x:small?30:47,y},{x:W-8,y},picked?'#74dacc8c':'#94aec445',1,[3,5]);
       if(picked||h>=12||b%2===1)text(small?26:42,y,b+(small?'b':b===1?' bit':' bits'),picked?'#8aead9':'#99b1c6',small?10:11,picked?700:500,'right');
     }
   }
   if(tilt<1&&m.v>0)for(const g of m.groups){
     const j=g.j,{left,mid,right}=frame.cols[j],a=X(left),b=X(right);
     if(b<0||a>W)continue;
     const active=j===hot, tone=tint(j,m),wide=b-a;
     if(j>0)ln(ctx,{x:a,y:25},{x:a,y:H-10},'#94bada1d',1,[3,5]);
     if(active){ctx.fillStyle=tone+'09';ctx.fillRect(a,27,wide,H-32)}
     const x=(Math.max(a,0)+Math.min(b,W))/2;
     if(Math.min(b,W)-Math.max(a,0)>22){
       const y=H>300?14:11;
       ctx.fillStyle=active?tone+'20':'#172534';
       const count=wide>=100?g.count.toLocaleString('en-US'):'';
       const ww=Math.min(wide-5,count?91:36);
       ctx.beginPath();ctx.roundRect(x-ww/2,y-9,ww,18,6);ctx.fill();
       const ink=s.layer!==null&&!active?'#7d92a6':tone,fs=small?11:12;
       const start=x-(count?28+count.length*7:14)/2;
       text(start,y+.2,'D',ink,fs,600,'left');
       text(start+fs*.75,y+2.6,String(j),ink,fs-3,600,'left');
       if(count)text(start+19,y+.2,'·  '+count,ink,fs-1,600,'left');
     }
   }
   const path=new Set();
   for(let n=selected;n;n=n.parent)path.add(n);
   const near=(p,q)=>!(Math.max(p.x,q.x)<-5||Math.min(p.x,q.x)>W+5||Math.max(p.y,q.y)<-5||Math.min(p.y,q.y)>H+5);
   // All V edges go from a label into the next exact-V diagonal.
   for(const g of m.groups){
     if(!g.j)continue;
     for(let i=g.start;i<g.start+g.count;i++){
       const q=screen[i],n=q.node;
       if(!n.word.endsWith('V'))continue;
       const p=screen[m.groups[g.j-1].start+n.parent.idx];if(!near(p,q))continue;
       const active=path.has(n),fade=dim(n)&&!active;
       const span=Math.hypot(p.x-q.x,p.y-q.y);
       ctx.globalAlpha=active?.94:fade?.13:g.count>300?Math.min(.18,(m.binary?.5:1.55)*frame.dy*mag/(m.binary?g.count/6:1)):m.binary?.34:.63;
       const color=active?'#ddf5ff':'#8ca8c6';
       ln(ctx,p,q,color,active?2.1:span>40?1.3:1);
       if(span>52&&(active||g.count<=80)&&!m.binary){
         const ux=(q.x-p.x)/span,uy=(q.y-p.y)/span,t=Math.min(33,span*.36);
         const x=q.x-t*ux,y=q.y-t*uy;
         ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(x,y);
         ctx.lineTo(x-6*ux+3.4*uy,y-6*uy-3.4*ux);ctx.lineTo(x-6*ux-3.4*uy,y-6*uy+3.4*ux);ctx.fill()
       }
     }
   }
   // Adjacent labels within each exact row form one continuous trace.
   // Dashed bridges have no direct arithmetic parent-child meaning.
   for(const g of m.groups){
     const active=g.j===hot,tone=tint(g.j,m),focused=s.layer===null||active;
     const dense=Math.min(frame.dy,frame.cols[g.j].step)*mag<4;
     for(let i=g.start+1;i<g.start+g.count;i++){
       const q=screen[i],p=screen[i-1];if(!near(p,q))continue;
       const real=q.node.parent===p.node;
       if(!real&&!s.bridges)continue;
       ctx.globalAlpha=focused?(active?.98:.78):.14;
       if(m.binary&&dense)ctx.globalAlpha*=Math.min(.47,.1+frame.cols[g.j].step*mag*.24);
       if(!m.binary&&dense&&focused)ln(ctx,p,q,tone,active?5.5:3.4);
       if(!dense&&active&&s.bridges){ctx.globalAlpha*=.16;ln(ctx,p,q,tone,7);ctx.globalAlpha=1}
       let stroke=real?(s.bridges?tone:'#b4cfdf'):tone;
       ln(ctx,p,q,stroke,dense?1.2:active?real?2.8:2.1:real?2:1.55,real||dense?[]:[4,4]);
     }
   }
   ctx.restore();
 }
 return {model,fit,diagram,name,tint};
})();

function paintWordLabels(ctx,visible,m,selected,over,muted,W,H){
 ctx.save();
 ctx.textAlign='center';ctx.textBaseline='middle';
 const stamps=[];
 const label=(x,y,t,c,fs,weight=600)=>{
   ctx.font=weight+' '+fs+'px -apple-system, BlinkMacSystemFont, Arial, sans-serif';
   ctx.lineWidth=2;ctx.strokeStyle='#07152599';ctx.strokeText(t,x,y);
   ctx.fillStyle=c;ctx.fillText(t,x,y);
 };
 for(let i=visible.length-1;i>=0;i--){
   const o=visible[i],n=o.node,v=n.x.toString(),b=n.bits+'b',r=o.r;
   const hot=n===selected||n===over?.node,first=n.v<=1;
   if(!hot&&!first&&(muted(n)||r<4.2))continue;
   const fs=Math.min(16,r*1.04,2*r/(v.length*.60+.23));
   const inside=fs>=9.05||first&&r>=6;
   const showBits=!m.binary&&((inside&&o.step>2*r+46)||(!inside&&o.step>v.length*7+47))&&r>=6.3;
   const text=inside?'':v;
   const digits=inside?0:Math.ceil(v.length*6.45+6);
   let w=digits+(showBits?22:0);
   if(inside)label(o.x,o.y+.5,v,'#fff',Math.max(9,fs));
   if(!w)continue;
   if(!inside&&!hot&&!first&&(o.step<digits+2*r+6||r<5.4)&&m.v>3)continue;
   const h=14;
   const free=([x,y])=>x>=1&&x+w<W-1&&y>=8&&y<=H-8&&
     !stamps.some(a=>Math.abs(a.y-y)<h-1&&x<a.x+a.w&&x+w>a.x)&&
     !visible.some(p=>p!==o&&p.x+p.r+1>x&&p.x-p.r-1<x+w&&Math.abs(p.y-y)<p.r+7);
   const clear=r+(hot?6:3);
   const places=()=>[[o.x+clear,o.y],[o.x-clear-w,o.y],[o.x-w/2,o.y-clear-8],[o.x-w/2,o.y+clear+8]];
   let pos=places().find(free);
   if(!pos&&showBits&&digits){w=digits;pos=places().find(free)}
   if(!pos&&(!hot&&!first||inside))continue;
   const [x,y]=pos||[Math.max(0,Math.min(W-w,o.x-w/2)),o.y>36?o.y-clear-8:o.y+clear+8];
   stamps.push({x,y,w});
   ctx.fillStyle=hot?'#081421f7':'#101d2beb';
   ctx.beginPath();ctx.roundRect(x,y-h/2,w,h,4);ctx.fill();
   if(text)label(x+digits/2,y+.5,text,'#eef5fc',11);
   if(w>digits)label(x+digits+11,y+.5,b,hot?'#ffcd82':'#a3bbce',10,500);
 }
 ctx.restore();
}
