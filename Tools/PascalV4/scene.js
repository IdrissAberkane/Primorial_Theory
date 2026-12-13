
// Orthographic projection with Three.js, drawn as opaque vector faces. Each
// child owns one mesh. Its descendants are materialised only when opened.
function makeScene(canvas,events){
 const T=THREE, ctx=canvas.getContext('2d'), stage=canvas.parentElement;
 const cam=new T.OrthographicCamera(-1,1,1,-1,.1,3000);
 const clamp=(a,b,c)=>Math.min(c,Math.max(a,b));
 const C={A:'#4a92e7',B:'#ed695b',C:'#39b982'};
 const blend=(col,end,f)=>'#'+[1,3,5].map(i=>Math.round(parseInt(col.slice(i,i+2),16)*(1-f)+parseInt(end.slice(i,i+2),16)*f).toString(16).padStart(2,'0')).join('');
 const tint=(c,f)=>blend(c,'#f3ffff',f), shade=(c,f)=>blend(c,'#071322',f);
 const vec=(x,y,z)=>new T.Vector3(x,y,z);
 let W=1,H=1,pr=1,model=[],data,settings,sel='',hover=null,areas=[],placed=[],dirty=false,scale=1;
 let yaw=0,tilt=0,zoom=1,dx=0,dy=0,center=vec(0,0,0);
 const tip=document.getElementById('tip');
 function color(o){
   if(settings.field==='abc')return C[o.type];
   let h=(3**settings.k-1)/2,r=o.r>h?o.r-3**settings.k:o.r;
   return blend('#b6c8d8',r<0?'#377ef9':'#2ec880',Math.abs(r)/h);
 }
 function build(){
   model=[];const {root,items}=data, N=root.N,n=root.n,L=N+1.12;
   const aspect=clamp(W/H,.55,2.4),spread=clamp(aspect*1.28,1.15,3.8);
   const childPitch=(n===2?1.22:n===3?1.46:1.50)*spread*Math.min(1,.50+N*.125);
   const depth=n===3?.79:.81;
   function add(o,vertices,faces,guide=null){
     model.push({o,vertices:vertices.map(a=>vec(...a)),faces,guide,anchor:vec(...vertices[0])});
   }
   if(n===0){add(root,[[0,0,0]],[]);return;}
   add(root,[[0,0,0],[0,L,0]],[]);
   for(const o of items){
     const x=(o.t+1.27)*childPitch,y=o.t,z=-depth*(L-y),g=vec(0,y,0);
     if(n===2)add(o,[[x,y,0],[x,L,0]],[],g);
     else if(n===3){
       const w=Math.min(childPitch*.076,(L-y)*.066);
       add(o,[[x,y,0],[x,L,0],[x,L,z],[x+w,y,0],[x+w,L,0],[x+w,L,z]],
         [[0,2,1],[3,4,5],[0,1,4,3],[1,2,5,4],[0,3,5,2]],g);
     }else{
       // Explode the fourth coordinate in order of the first launch.
       const w=Math.min(childPitch*.87,(L-y)*.94);
       add(o,[[x,y,0],[x,L,0],[x+w,L,0],[x+w*.48,L,z]],[[0,1,2],[0,2,3],[0,3,1],[1,3,2]],g);
     }
   }
 }
 function update(data_,settings_,selected,reset=true){
   data=data_;settings=settings_;sel=selected;hover=null;tip.hidden=true;
   build();if(reset)home();else request();
 }
 function home(front=false){
   const n=data.root.n;
   yaw=n<=2?0:n===3?.79:.72;
   tilt=n<=2?0:n===3?.225:.29;
   if(front){yaw=n<3?0:.18;tilt=.03;}
   zoom=1;dx=0;dy=0;request();
 }
 function resize(){
   const b=stage.getBoundingClientRect();
   W=Math.max(1,b.width);H=Math.max(1,b.height);pr=Math.min(devicePixelRatio||1,2.5);
   canvas.width=Math.round(W*pr);canvas.height=Math.round(H*pr);
   if(data){build();request();}
 }
 function request(){if(!dirty){dirty=true;requestAnimationFrame(()=>{dirty=false;draw();});}}
 const axis=vec(0,0,0);
 function fit(){
   const outward=vec(Math.sin(yaw)*Math.cos(tilt),Math.sin(tilt),Math.cos(yaw)*Math.cos(tilt));
   cam.position.copy(outward).multiplyScalar(750);cam.lookAt(axis);cam.updateMatrixWorld();
   const all=model.flatMap(m=>m.vertices.map(v=>v.clone().applyMatrix4(cam.matrixWorldInverse)));
   const box=new T.Box3().setFromPoints(all),s=box.getSize(vec(0,0,0));
   box.getCenter(center);
   const sm=W<550,top=sm?106:119,bottom=(sm?78:84)+(settings.labels&&settings.k>=6&&(sm||model.length>12)?32:0),side=sm?31:80;
   const marginRight=sm?53:86;
   let available=Math.max(110,H-top-bottom),width=Math.max(105,W-side-marginRight);
   const lineOnly=model.length===1;
   let extent=Math.max(1,data.root.N+1);
   const base=Math.min(width/Math.max(.15*extent,s.x),available/Math.max(.28*extent,s.y));
   scale=base*zoom;
   cam.left=-W/2/scale;cam.right=-cam.left;cam.top=H/2/scale;cam.bottom=-cam.top;cam.updateProjectionMatrix();
   const x0=lineOnly?W*.5:(side+width*.5),y0=top+available/2;
   return v=>{
     const p=v.clone().project(cam);
     return {x:x0+dx+p.x*W/2-center.x*scale,y:y0+dy-p.y*H/2+center.y*scale,z:p.z};
   };
 }
 function path(pts,close=true){
   const a=new Path2D();a.moveTo(pts[0].x,pts[0].y);
   for(const p of pts.slice(1))a.lineTo(p.x,p.y);
   if(close)a.closePath();return a;
 }
 function stroke(p,c,w,dash=[]){
   ctx.strokeStyle=c;ctx.lineWidth=w;ctx.setLineDash(dash);ctx.stroke(p);ctx.setLineDash([]);
 }
 function line(a,b,c,w,dash=[]){stroke(path([a,b],false),c,w,dash);}
 function ray(m){
   let [a,b]=m.pts,c=color(m.o),on=m.on;
   let hit=b?path([a,b],false):new Path2D();
   ctx.save();
   if(!data.root.n){
     hit=new Path2D();hit.arc(a.x,a.y,9*clamp(zoom,.65,2.8),0,2*Math.PI);
     ctx.fillStyle=c;ctx.shadowColor=c;ctx.shadowBlur=22;ctx.fill(hit);stroke(hit,tint(c,.6),1.3);
   }else{
     const w=clamp(scale*.11,2.7,5)*(on?1.26:1);
     ctx.shadowColor=c+'99';ctx.shadowBlur=on?17:8;
     stroke(hit,c,w);ctx.shadowBlur=0;stroke(hit,tint(c,on?.75:.45),w*.36);
   }
   ctx.restore();areas.push({hit,o:m.o,ray:!!data.root.n});
 }
 function solid(m){
   const c=color(m.o),n=m.o.n,on=m.on;
   const faceList=m.faces.map((ids,i)=>{
     const pts=ids.map(j=>m.pts[j]);
     let nz=0;for(let j=0;j<pts.length;j++){let v=pts[j],u=pts[(j+1)%pts.length];nz+=v.x*u.y-u.x*v.y;}
     // Orient the projected hull by its centroid. This also handles a rotated slice.
     const a=m.vertices[ids[0]],b=m.vertices[ids[1]],d=m.vertices[ids[2]];
     const normal=b.clone().sub(a).cross(d.clone().sub(a)).normalize();
     const center3=m.vertices.reduce((s,v)=>s.add(v),vec(0,0,0)).divideScalar(m.vertices.length);
     if(normal.dot(a.clone().sub(center3))<0)normal.negate();
     const facing=normal.dot(cam.position)>0;
     const light=normal.dot(vec(.44,.80,.41).normalize());
     return {i,pts,path:path(pts),facing,light,nz};
   }).filter(f=>f.facing&&Math.abs(f.nz)>.001);
   const hull=m.pts.slice().sort((a,b)=>a.x-b.x||a.y-b.y);
   function half(pts){
     const out=[];for(const c of pts){while(out.length>1){
       const a=out[out.length-2],b=out[out.length-1];
       if((b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x)>0)break;
       out.pop();}out.push(c);}return out.slice(0,-1);
   }
   const shape=path(half(hull).concat(half(hull.reverse())));
   ctx.save();ctx.shadowBlur=on?21:10;ctx.shadowColor=on?c+'6a':'#0008';
   ctx.fillStyle=shade(c,.2);ctx.fill(shape);ctx.restore();
   for(const f of faceList){
     const strength=clamp(.65+.38*f.light+(on?.13:0),.33,1.04);
     const core=shade(c,1-Math.min(1,strength));
     const p=m.pts[0],q=m.pts[2];
     const grad=ctx.createLinearGradient(p.x,p.y,q.x,q.y);
     grad.addColorStop(0,shade(core,.37));grad.addColorStop(.58,core);
     grad.addColorStop(1,tint(core,on?.24:.12));
     ctx.fillStyle=grad;ctx.fill(f.path);
     stroke(f.path,tint(c,.42)+'b0',.95);
   }
   stroke(shape,on?tint(c,.82):tint(c,.35),on?2:1.15);
   areas.push({o:m.o,hit:shape,ray:false});
 }
 function label(m){
   const c=color(m.o),p=m.pts[0],on=m.on,root=m.o===data.root,small=W<560,dense=model.length>12;
   const txt=''+m.o.phase;
   const font=clamp(15+Math.log2(zoom)*1.6-(small?2:0)-(dense?2:0),11,21);
   ctx.font='600 '+font+'px ui-monospace,Menlo,monospace';ctx.textAlign='center';ctx.textBaseline='middle';
   const w=Math.ceil(ctx.measureText(txt).width)+(small||dense?11:17),h=font+(dense?7:11);
   const y=p.y+(data.root.n===0?37:small||dense?21:24);
   const gap=(a,b)=>Math.abs(a.x-b.x)>(a.w+b.w)/2+2||Math.abs(a.y-b.y)>(a.h+b.h)/2+2;
   let box;
   const opts=[[0,0],[-4,0],[4,0],[-8,2],[8,2],[0,h+3],[0,h+11],[0,(h+3)*2]];
   for(const [u,v] of opts){
     const a={x:p.x+u,y:y+v,w,h,o:m.o};
     if(a.x<w/2+2||a.x>W-w/2-2||a.y<h/2||a.y>H-h/2-(small?28:37)||placed.some(b=>!gap(a,b)))continue;
     if(v>5&&placed.some(b=>b.y<a.y&&b.y>p.y&&Math.abs(b.x-p.x)<b.w/2))continue;
     box=a;break;
   }
   if(!box)return;
   placed.push(box);let {x,y:cy}=box;
   if(Math.abs(x-p.x)>5||cy-y>5)line(p,{x,y:cy},c+'d0',1.0);
   const badge=new Path2D();badge.roundRect(x-w/2,cy-h/2,w,h,6);
   ctx.fillStyle=on?tint(c,.25):shade(c,.81);ctx.fill(badge);
   stroke(badge,on?tint(c,.65):c+'cb',1.15);
   ctx.fillStyle=on?'#06131e':tint(c,.54);ctx.fillText(txt,x,cy+.6);
   if(root&&model.length>1&&x>46&&W>470){
     ctx.font='italic 13px Georgia,serif';ctx.fillStyle='#b8cbd8';ctx.textAlign='right';ctx.fillText('V',x-w/2-8,cy+.5);
   }
 }
 function tightLabels(shapes){
   const ordered=shapes.slice().sort((a,b)=>a.pts[0].x-b.pts[0].x);
   const length=ordered.length;
   if(length<3)return false;
   const span=ordered[length-1].pts[0].x-ordered[0].pts[0].x,step=span/(length-1);
   const digits=Math.max(...ordered.map(m=>String(m.o.phase).length));
   if(step>(digits*9+29)||Math.abs(Math.cos(yaw))<.32||Math.abs(tilt)>.64)return false;
   const vertical=digits>1;
   const unit=clamp(step,15,24),font=clamp(unit-6,11,13),w=unit-2;
   let h=vertical?Math.ceil(font*.64*digits+9):w;
   const firstX=ordered[0].pts[0].x;
   const boxes=ordered.map((m,i)=>{
     const p=m.pts[0];
     const offset=firstX+i*step;
     let x=step>=15?offset:p.x;
     let y=p.y+h/2+8;
     return {m,x,y,w,h,o:m.o,p};
   });
   const priority=a=>(a.m.on?20:0)+(a.o===data.root?10:0);
   boxes.sort((a,b)=>priority(b)-priority(a));
   for(const a of boxes){
     if(a.x<w/2+2||a.x>W-w/2-2||a.y<h/2||a.y>H-h/2-(W<550?29:36))continue;
     if(placed.some(b=>Math.abs(a.x-b.x)<w+1.25&&Math.abs(a.y-b.y)<h+2))continue;
     placed.push(a);
   }
   for(const a of placed)line(a.p,{x:a.x,y:a.y-h/2},color(a.o)+'bb',1);
   for(const a of placed){
     const {x,y,o,m}=a,c=color(o);
     ctx.save();ctx.translate(x,y);
     if(vertical)ctx.rotate(Math.PI/2);
     let ww=vertical?h:w,hh=vertical?w:h;
     const rect=new Path2D();rect.roundRect(-ww/2,-hh/2,ww,hh,Math.min(4,hh/3));
     ctx.fillStyle=m.on?tint(c,.32):shade(c,.82);ctx.fill(rect);
     if(w>16||m.on)stroke(rect,m.on?tint(c,.65):c+'bb',1);
     ctx.font='600 '+font+'px ui-monospace,Menlo,monospace';ctx.textAlign='center';ctx.textBaseline='middle';
     ctx.fillStyle=m.on?'#071221':tint(c,.6);ctx.fillText(String(o.phase),0,.3);ctx.restore();
   }
   return true;
 }
 function draw(){
   if(!data||W<20||H<20)return;
   ctx.setTransform(pr,0,0,pr,0,0);ctx.clearRect(0,0,W,H);ctx.lineJoin='round';ctx.lineCap='round';
   const project=fit();
   const shapes=model.map(m=>({...m,pts:m.vertices.map(project),on:m.o.word===sel||hover===m.o.word}));
   areas=[];placed=[];
   if(settings.guides){
     for(const m of shapes.slice(1)){
       const a=project(m.guide),b=m.pts[0],active=m.on;
       line(a,b,active?'#bacedd9e':'#8ba4c451',active?1.35:1,[4,5]);
     }
   }
   // The solids lie in disjoint parallel x-slabs. Draw far slabs first.
   const ordered=Math.sin(yaw)>=0?shapes:shapes.slice().reverse();
   for(const m of ordered){m.faces.length?solid(m):ray(m);}
   if(settings.labels&&!tightLabels(shapes)){
     const priority=m=>(m.on?20:0)+(m.o===data.root?10:0);
     const order=shapes.slice().sort((a,b)=>priority(b)-priority(a));
     for(const m of order)label(m);
   }
 }
 function pick(x,y){
   const box=placed.find(a=>Math.abs(a.x-x)<a.w/2+2&&Math.abs(a.y-y)<a.h/2+2);
   if(box)return box.o;
   ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.lineWidth=16;
   const hit=areas.slice().reverse().find(a=>a.ray?ctx.isPointInStroke(a.hit,x,y):ctx.isPointInPath(a.hit,x,y));
   ctx.restore();return hit?.o;
 }
 function at(e){const b=canvas.getBoundingClientRect();return [e.clientX-b.left,e.clientY-b.top];}
 let drag=null,pinch=null,points=new Map();
 function leave(){if(hover!==null){hover=null;request();}tip.hidden=true;canvas.style.cursor=drag?'grabbing':'grab';}
 function magnify(x){zoom=clamp(x,.30,14);request();}
 canvas.addEventListener('pointerdown',e=>{
   if(e.pointerType==='mouse')canvas.focus({preventScroll:true});
   const p=at(e);points.set(e.pointerId,p);canvas.setPointerCapture(e.pointerId);
   drag={start:p,last:p,pan:e.shiftKey||e.button!==0,moved:false};leave();
   if(points.size===2){let [a,b]=points.values();pinch={d:Math.max(1,Math.hypot(a[0]-b[0],a[1]-b[1])),zoom};drag=null;}
 });
 canvas.addEventListener('pointermove',e=>{
   const p=at(e);
   if(!points.has(e.pointerId)){
     if(e.pointerType==='touch')return;
     const obj=pick(...p);if(!obj){leave();return;}
     if(hover!==obj.word){hover=obj.word;request();}
     canvas.style.cursor='pointer';
     tip.hidden=false;tip.textContent=events.describe(obj);
     tip.style.left=clamp(p[0]+15,6,W-tip.offsetWidth-6)+'px';
     tip.style.top=clamp(p[1]-tip.offsetHeight-12,5,H-tip.offsetHeight-6)+'px';return;
   }
   points.set(e.pointerId,p);
   if(pinch&&points.size===2){let [a,b]=points.values();magnify(pinch.zoom*Math.hypot(a[0]-b[0],a[1]-b[1])/pinch.d);return;}
   if(!drag)return;
   if(Math.hypot(p[0]-drag.start[0],p[1]-drag.start[1])>4)drag.moved=true;
   if(!drag.moved)return;
   let u=p[0]-drag.last[0],v=p[1]-drag.last[1];
   if(drag.pan){dx+=u;dy+=v;}else{yaw-=u*.0075;tilt=clamp(tilt+v*.0075,-1.38,1.38);}
   drag.last=p;request();
 });
 function end(e){
   const click=drag&&!drag.moved&&e.type==='pointerup';
   points.delete(e.pointerId);pinch=null;drag=null;leave();
   if(click){const o=pick(...at(e));if(o)events.select(o);}
 }
 canvas.addEventListener('pointerup',end);canvas.addEventListener('pointercancel',end);canvas.addEventListener('pointerleave',leave);
 canvas.addEventListener('contextmenu',e=>e.preventDefault());
 canvas.addEventListener('dblclick',e=>{const o=pick(...at(e));if(o)events.open(o);});
 canvas.addEventListener('wheel',e=>{e.preventDefault();magnify(zoom*Math.exp(-e.deltaY*.0015));},{passive:false});
 canvas.addEventListener('keydown',e=>{
   switch(e.key){
     case 'ArrowRight':yaw+=.12;break;case 'ArrowLeft':yaw-=.12;break;
     case 'ArrowDown':tilt=clamp(tilt-.12,-1.38,1.38);break;case 'ArrowUp':tilt=clamp(tilt+.12,-1.38,1.38);break;
     case '+':case '=':magnify(zoom*1.16);break;case '-':magnify(zoom/1.16);break;
     case 'r':case 'R':home();break;case 'Enter':events.open();break;case 'Backspace':events.back();break;
     case '[':events.move(-1);break;case ']':events.move(1);break;
     default:return;
   }e.preventDefault();request();
 });
 new ResizeObserver(resize).observe(stage);resize();
 return {update,home,zoom:f=>magnify(zoom*f),select:word=>{sel=word;request();},refresh:request,labels:()=>placed.map(({x,y,w,h,o})=>({x,y,w,h,o})),resize};
}
