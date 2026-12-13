/* Orthographic scene. A single projection drives the picking layer, the
   accessible canvas fallback and the lit, instanced Three.js spheres. */
function makePoly(pick,tip,navigate){
 const el=id=>document.getElementById(id), back=el('back'), front=el('front'), gl=el('gl');
 const bg=back.getContext('2d'), fg=front.getContext('2d'), T=window.THREE;
 let renderer,scene,camera,mesh,mat,view, W=0,H=0,dpr=1, az,alt,mag,dx,dy,unit=1,base=1,focus=[0,0,0], pts=[],links=[],gaps=[],frame=0,last=0,over=null,pickables=[],active=true;
 let launchFrame=null,diagFrame=null,state={},model=null, selected=null,spin=false;
 const clamp=(n,l,h)=>Math.max(l,Math.min(h,n));
 function init(){
   if(!T) return;
   try{
    let context=gl.getContext('webgl2',{alpha:true,antialias:true})||gl.getContext('webgl',{alpha:true,antialias:true});
    if(!context)return;
    renderer=new T.WebGLRenderer({canvas:gl,context,alpha:true,antialias:true});
    renderer.setClearColor(0,0);
    scene=new T.Scene();camera=new T.OrthographicCamera(-1,1,1,-1,.1,50000);
    mat=new T.ShaderMaterial({
     vertexShader:'varying vec3 N; varying vec3 base; void main(){ N=normalize(normalMatrix*normal);base=instanceColor;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.); }',
     fragmentShader:'varying vec3 N; varying vec3 base; void main(){vec3 n=normalize(N); vec3 L=normalize(vec3(-.44,.68,.74));float lit=max(0.,dot(n,L));float rim=pow(1.-max(0.,n.z),1.75);float spec=pow(max(0.,dot(n,normalize(vec3(-.34,.53,.78)))),25.);vec3 c=base*(.47+.62*lit)+vec3(.11,.15,.19)*rim+vec3(.42,.43,.45)*spec;gl_FragColor=vec4(c,1.);}'
    });
    mesh=new T.InstancedMesh(new T.SphereGeometry(1,32,22),mat,240);
    mesh.frustumCulled=false;mesh.setColorAt(0,new T.Color());scene.add(mesh);
    gl.addEventListener('webglcontextlost',e=>{e.preventDefault();renderer=null;gl.hidden=true;request()});
    view=new T.Matrix4();
   }catch(e){gl.hidden=true;renderer=null;}
 }
 init();
 function layout(m){
   model=m;gaps=[];links=[];
   if(m.launch){pts=[];focus=[0,0,0];base=1;launchFrame=null;return}
   const index=new Map(m.nodes.map((n,i)=>[n,i]));
   if(m.cumulative){
     pts=m.points;
     m.nodes.forEach((n,i)=>{if(n.parent)links.push([index.get(n.parent),i,n.word.endsWith('V')?'V':'X'])});
   }else if(m.tree){
     const rails=new Map(), locations=new Map();
     for(const n of m.nodes) if(n.v){
       const p=n.stack[0]; // parent lookup follows the actual letter
       if(n.word.endsWith('V'))rails.set(n.parent,[n]);
       else{let a=n;while(!a.word.endsWith('V'))a=a.parent;rails.get(a.parent).push(n)}
     }
     let total=0;
     function arrange(n){
       const r=rails.get(n);
       let x;
       if(r){const xs=r.map(arrange);x=(xs[0]+xs[xs.length-1])/2;total+=.42;}
       else x=total++;
       locations.set(n,x);return x;
     }
     arrange(m.nodes[0]);
     const step=clamp(total/Math.max(1,m.v)*.39,1.5,6);
     pts=m.nodes.map((n,i)=>{
       if(n.parent)links.push([index.get(n.parent),i,n.word.endsWith('V')?'V':'X']);
       return [locations.get(n),-step*n.v,0];
     });
   }else{
     const ranges=[0,1,2].map(j=>Math.max(1,...m.coords.map(h=>h[j])));
     const stretch=clamp(Math.max(ranges[1],ranges[2])*.63/ranges[0],m.v>=4?1.38:1,3.8);
     const transform=h=>m.v===1?[h[0],0,0]:m.v===2?[h[1],-2*h[0],0]:[h[1],h[2],stretch*h[0]];
     pts=m.nodes.map((n,i)=>{
       if(index.has(n.treeParent))links.push([index.get(n.treeParent),i,'X']);
       return transform(m.coords[i]);
     });
     gaps=m.hull.holes.map(transform);
   }
   const lo=[Infinity,Infinity,Infinity], hi=[-Infinity,-Infinity,-Infinity];
   for(const p of pts) for(let j=0;j<3;j++){lo[j]=Math.min(lo[j],p[j]);hi[j]=Math.max(hi[j],p[j])}
   focus=lo.map((x,j)=>(x+hi[j])/2);
 }
 let sx,sy,sz;
 function basis(){
   const c=Math.cos(az),s=Math.sin(az),p=Math.sin(alt),q=Math.cos(alt);
   sx=[c,0,-s];sy=[-s*p,q,-c*p];sz=[s*q,p,c*q];
 }
 function coord(p){
   const a=p[0]-focus[0],b=p[1]-focus[1],c=p[2]-focus[2];
   return [a*sx[0]+c*sx[2],a*sy[0]+b*sy[1]+c*sy[2],a*sz[0]+b*sz[1]+c*sz[2]];
 }
 function fit(){
   if(model.launch)return;
   basis();
   if(model.diagonal){
     diagFrame=diagonalLayout.fit(model,W,H);
     pts=diagFrame.out;focus=[0,0,0];base=1;return;
   }
   if(model.cumulative){
     let x0=Infinity,x1=-Infinity,y0=Infinity,y1=-Infinity;
     for(const p of pts){
       const [x,y]=coord(p);x0=Math.min(x,x0);x1=Math.max(x,x1);y0=Math.min(y,y0);y1=Math.max(y,y1)
     }
     focus=focus.map((w,j)=>w+sx[j]*(x0+x1)/2+sy[j]*(y0+y1)/2);
     const margin=model.v<3?44:model.v<=4?36:24;
     base=Math.max(1,Math.min((W-2*margin-22)/Math.max(x1-x0,.5),(H-2*margin)/Math.max(y1-y0,.5)));
     return;
   }
   let xx=0,yy=0;
   for(const p of pts){let [x,y]=coord(p);xx=Math.max(xx,Math.abs(x));yy=Math.max(yy,Math.abs(y))}
   const border=clamp(Math.min(W,H)*.09,26,48);
   base=Math.min((W-2*border-40)/Math.max(2*xx,.6),(H-2*border)/Math.max(2*yy,.6),Math.max(105,Math.min(W,H)*.67));
   if(!isFinite(base)||base<=0)base=1;
 }
 function size(){
   const w=front.clientWidth,h=front.clientHeight;
   if(!w||!h)return false;
   let d=clamp(devicePixelRatio||1,1,2.4);
   if(w!==W||h!==H||d!==dpr){
     W=w;H=h;dpr=d;
     for(const c of [back,front]){c.width=Math.round(w*d);c.height=Math.round(h*d)}
     if(renderer){renderer.setPixelRatio(d);renderer.setSize(w,h,false)}
     fit();
   }
   return true;
 }
 // Select a readable starting orientation from fixed viewpoints. All coordinates
 // remain unchanged. The cost favours room between adjacent projected columns.
 function initialView(){
   if(model.v<4||model.tree||pts.length<4||!W||!H)return;
   let best=-Infinity,angle=az,elev=alt;
   const samples=pts.concat(gaps.length<90?gaps:[]),count=samples.length;
   for(const a of [-.38,-.50,-.605,-.70,-.82,-.93,-1.03,-1.15,-1.25])
    for(const e of [.19,.26,.33,.41,.485,.57,.65,.76]){
     az=a;alt=e;fit();
     const q=samples.map(coord);
     let least=1,cost=0;
     for(let i=0;i<pts.length;i++)for(let j=i+1;j<count;j++){
       const d=Math.hypot(q[i][0]-q[j][0],q[i][1]-q[j][1])/(j<pts.length?1:.73);
       if(d<least)least=d;
       if(d<.58)cost+=(.58-d)**2;
     }
     const score=base*(Math.min(.6,least)+.14)/(1+cost*.23);
     if(score>best){best=score;angle=a;elev=e}
   }
   az=angle;alt=elev;
 }
 function stopSpin(){
   if(!spin)return;
   spin=false;state.spin=false;last=0;el('spin').setAttribute('aria-pressed','false');
 }
 function restore(){
   stopSpin();clear();reset();
 }
 // Keep a long row visible on narrow screens as it tilts into the vertical.
 // This uniform fit leaves the user's pan and zoom independent of orientation.
 function orbitFit(){
   const f=diagFrame;
   const lo=[f.cols[0].left-W/2,H/2-f.y0,-f.depth/2];
   const hi=[f.cols[model.v].right-W/2,H/2-f.top,f.depth/2];
   function extent(axis){
     let a=0,b=0;
     for(let i=0;i<3;i++){
       const u=axis[i]*lo[i],v=axis[i]*hi[i];
       a+=Math.min(u,v);b+=Math.max(u,v);
     }
     return Math.max(1,-a,b);
   }
   return Math.min(1,Math.max(1,W/2-13)/extent(sx),Math.max(1,H/2-16)/extent(sy));
 }
 function cameraBasis(){
   basis();
   const t=model.diagonal&&model.v?Math.min(1,8*Math.hypot(Math.sin(az/2),Math.sin(alt/2))):0;
   if(model.diagonal)base=t?1-t*(1-orbitFit()):1;
   unit=base*mag;
   return t;
 }
 function reset(){
   const flat=model.diagonal||model.tree||model.v<3;
   az=flat?0:-.705;alt=flat?0:.445;mag=1;dx=0;dy=0;
   if(!model.diagonal&&model.cumulative){
     az=model.v===1?-Math.PI/2:model.v===2?0:nesting.yaw;
     alt=model.v===1?0:model.v===2?Math.PI/2:nesting.pitch;
   }
   if(model.launch){
     const d=model.panels[0].rows.length-1,space=d>=3&&(!model.grouped||d>3);
     az=space?-.78:0;alt=space?.39:0;
   }
   size();if(!model.cumulative)initialView();fit();request();
 }
 function request(){if(!frame&&active)frame=requestAnimationFrame(draw)}
 function ln(ctx,p,q,color,width=1,dash=[]){
   ctx.beginPath();ctx.setLineDash(dash);ctx.lineWidth=width;ctx.strokeStyle=color;ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();ctx.setLineDash([]);
 }
 function circ(ctx,p,r,fill,stroke,width=1){
    ctx.beginPath();ctx.arc(p.x,p.y,r,0,Math.PI*2);if(fill){ctx.fillStyle=fill;ctx.fill()}if(stroke){ctx.lineWidth=width;ctx.strokeStyle=stroke;ctx.stroke()}
 }
 const project=p=>{const [x,y,z]=coord(p);return {x:W/2+dx+x*unit,y:H/2+dy-y*unit,z}};
 function onscreen(o){return o.x>-40&&o.x<W+40&&o.y>-40&&o.y<H+40}
 function draw(now){
   frame=0;if(!active||!model||!size())return;
   if(spin&&last)az+=Math.min(50,now-last)*.00032;last=now;
   const tilt=cameraBasis();
   const tree=model.tree,hull=model.hull,labels=state.labels;
   const cum=!!model.cumulative,layer=cum?state.layer:null;
   const diag=!!model.diagonal;
   const launch=!!model.launch;
   if(launch)launchFrame=launchDraw.layout(model,W,H,az,alt,mag,dx,dy);
   const muted=n=>launch?launchDraw.muted(state,n):layer!=null&&(diag?n.v!==layer:n.v>layer);
   const priority=n=>cum&&(n.v<=1||n.v===layer)&&!muted(n);
   const emphasized=n=>n===selected||n===over?.node;
   const pts2=launch?launchFrame.screen:pts.map((p,i)=>({...project(p),node:model.nodes[i],i}));
   const visible=pts2.filter(onscreen);
   const useGL=renderer&&!tree&&visible.length<=240;
   gl.hidden=!useGL;
   for(const ctx of [bg,fg]){
    ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H);ctx.lineJoin='round';ctx.lineCap='round';
   }
   const r=model.nodes.length===1?Math.min(47,W/9):cum?
     clamp(unit*(model.v<=1?.16:model.v===2?.322:model.v===3?.337:model.v===4?.193:model.v===5?.133:.092),1.25,model.v<3?29:22):clamp(unit*(tree?.285:model.v>=4?.218:.286),tree?1.1:4.7,model.nodes.length<7?29:22);
   const firstSpacing=cum&&pts2.length>1&&model.v>0?Math.hypot(pts2[0].x-pts2[1].x,pts2[0].y-pts2[1].y):Infinity;
   const sel=selected, chain=new Set();
   let u=sel;while(u){chain.add(u);u=(tree||cum)?u.parent:u.treeParent}
   if(diag)diagonalLayout.diagram(bg,model,pts2,state,diagFrame,selected,W,H,unit,dx,dy,ln,project,tilt);
   if(launch)launchDraw.behind(bg,model,state,launchFrame,selected,over,ln,circ);
   if(!launch&&!diag&&cum&&state.hull)drawNestedShells(bg,pts2,model,layer,ln);
   if(!cum&&!tree&&state.hull){
    for(const face of hull.faces){
      const [a,b,c]=face.map(i=>pts2[i]);
      bg.beginPath();bg.moveTo(a.x,a.y);bg.lineTo(b.x,b.y);bg.lineTo(c.x,c.y);bg.closePath();
      bg.fillStyle='rgba(92,185,203,.050)';bg.fill();
    }
    for(const [a,b] of hull.edges)ln(bg,pts2[a],pts2[b],'rgba(147,204,218,.61)',1.3,[5,6]);
   }
   let deferred=[];
   if(!diag)for(const [a,b,op] of links){
    const p=pts2[a],q=pts2[b];
    if(Math.max(p.x,q.x)<-1||Math.min(p.x,q.x)>W+1||Math.max(p.y,q.y)<-1||Math.min(p.y,q.y)>H+1)continue;
    if(chain.has(q.node)||priority(q.node)){deferred.push([p,q,op]);continue}
    if(cum){
      const dim=muted(q.node),weight=q.node.v<=2||q.node.v===layer;
      const trans=dim?.085:weight?.98:q.node.v===3?.8:r<4?.19:r<7?.47:.76;
      bg.globalAlpha=trans;
      ln(bg,p,q,op==='V'?'#9cc7dd':'#b8d2dc',r<4?.72:op==='V'?1.65:2.1,op==='V'&&r>2.5?[4,4]:[]);
      bg.globalAlpha=1;
      continue;
    }
    const isV=op==='V';
    ln(bg,p,q,isV?'#829cb38f':'#a2b9cbce',r<4?.72:isV?1.25:2.05,isV&&r>3?[4,4]:[]);
   }
   for(const [p,q,op] of deferred){
     if(cum&&priority(q.node)){
       const gold=q.node.v<=1;
       ln(bg,p,q,gold?'#ffcd792e':'#ffce821e',gold?10:4);
       ln(bg,p,q,gold?'#f6c784':'#ebc48b',gold?2.7:1.75,op==='V'?[6,4]:[]);
       continue
     }
     ln(bg,p,q,'#7cddd128',r<5?2:6);
     ln(bg,p,q,'#a6efdf',r<5?1.3:2.45,op==='V'?[4,4]:[]);
   }
   const missing=state.gaps&&!tree?gaps.map((p,i)=>({...project(p),gap:hull.holes[i],i})).filter(onscreen):[];
   for(const o of missing){
     o.r=clamp(unit*(model.v>=4?.104:.14),2,11);
     const a=o.r/2;const hot=over?.gap&&over.i===o.i;
     circ(bg,o,o.r,hot?'#493529':'#111e29',hot?'#edc17c':'#899fb4',hot?2:1.2);
     if(o.r>=4)for(const d of [1,-1])ln(bg,{x:o.x-a,y:o.y-a*d},{x:o.x+a,y:o.y+a*d},hot?'#f8c491':'#99b1c2',1.25);
   }
   visible.sort((a,b)=>a.z-b.z);
   if(cum){
     for(const o of visible)o.order=emphasized(o.node)?4:tilt?(muted(o.node)?0:1):o.node.v<=1?3:muted(o.node)?0:o.node.v<=2?2:1;
     visible.sort((a,b)=>a.order-b.order);
   }
   pickables=(launch&&state.gaps?launchFrame.missing.filter(onscreen):missing).concat(visible);
   if(useGL){
     camera.left=-W/2;camera.right=W/2;camera.top=H/2;camera.bottom=-H/2;camera.position.z=20000;camera.updateProjectionMatrix();mesh.count=visible.length;
   }
   const fallback=(o,rad,color)=>{
     let fill=color;
     if(rad>3){
       const grad=fg.createRadialGradient(o.x-.33*rad,o.y-.49*rad,0,o.x,o.y,rad*1.08);
       grad.addColorStop(0,'#e1f3fc');grad.addColorStop(.24,color);grad.addColorStop(.7,shade(color,.81));grad.addColorStop(1,shade(color,.49));fill=grad;
     }
     circ(fg,o,rad,fill,rad>3?'#ffffff48':null,.65);
   };
   function shade(c,t){return 'rgb('+[1,3,5].map(i=>Math.round(parseInt(c.slice(i,i+2),16)*t)).join(',')+')'}
   let order=0;
   for(const o of visible){
     const n=o.node, activeNode=n===sel, hover=over?.node===n;
     o.r=activeNode?Math.max(5,r*1.09):r;
     if(launch){
       o.r=clamp(o.rad*Math.pow(mag,.63),1.04,model.nodes.length===1?38:27);
       if(muted(n))o.r*=.72;
       if(activeNode||hover)o.r=Math.max(4,o.r);
     }else if(diag){
       const g=diagFrame.cols[n.v],step=g.step*unit;
       const next=pts2[o.i+1],prev=pts2[o.i-1];
       let nearest=step;
       for(const q of [prev,next])if(q&&q.node.v===n.v)nearest=Math.min(nearest,Math.hypot(q.x-o.x,q.y-o.y));
       if(model.binary)nearest=Math.min(nearest,diagFrame.dy*unit);
       o.r=model.v===0?Math.min(39,W/10):clamp(nearest*(model.binary?.41:.359),1.15,n.v<=1?21:18);
       if(n.v<2&&model.v>0)o.r=Math.max(Math.min(8,step*.42),o.r);
       if(muted(n)&&!activeNode&&!hover)o.r=Math.max(1,o.r*.76);
       if(tilt&&visible.length<=240){
         // A node on another diagonal may pass through the same sight line.
         // Ease the radii down as the projected centres approach one another.
         let r=o.r;
         for(const v of visible)if(v!==o){
           const u=v.x-o.x,w=v.y-o.y;
           if(Math.abs(u)<r*2.7&&Math.abs(w)<r*2.7)r=Math.min(r,.405*Math.sqrt(u*u+w*w));
         }
         o.r+=tilt*(Math.max(1.7,r)-o.r);
       }
       if(activeNode||hover)o.r=Math.max(o.r,4);
       o.step=step;
     }else if(cum){
       if(layer!==null&&n.v<=layer&&layer<=3)o.r=Math.max(o.r,Math.min(22,unit*.319));
       if(n.v<=1&&model.v>0){
         const railRadius=clamp(unit*.445,9.5,model.v<2?27:16);
         o.r=Math.min(Math.max(5.4,firstSpacing*.39),Math.max(railRadius,o.r));
       }
       else if(n.v===2)o.r=Math.max(Math.min(11,unit*.34),o.r);
       if(muted(n)&&!activeNode&&!hover)o.r=Math.max(1,o.r*.67);
       if(n.v===layer&&n.v>1)o.r=Math.min(28,Math.max(o.r,Math.min(12,unit*(layer<=3?.32:.18))));
     }
     let color=ACV.color(n,state.mod);
     if(muted(n)&&!hover&&!activeNode)color='#'+[1,3,5].map((i,j)=>Math.round([17,26,34][j]+parseInt(color.slice(i,i+2),16)*.28).toString(16).padStart(2,'0')).join('');
     if(activeNode||hover||priority(n)&&n.v<=1||r>5&&visible.length<120){
       let glow=bg.createRadialGradient(o.x,o.y,0,o.x,o.y,o.r*(activeNode?2.45:1.8));
       glow.addColorStop(0,color+(activeNode?'a2':'5c'));glow.addColorStop(1,color+'00');
       circ(bg,o,o.r*(activeNode?2.45:1.8),glow);
     }
     if(useGL){
       // Keep very deep zooms inside the camera's near/far planes.
       const z=diag||launch?o.z*(2100/Math.max(W,H))+o.order*3000:o.z*unit+(cum?o.order*1200:0);
       view.makeScale(o.r,o.r,o.r);view.setPosition(o.x-W/2,H/2-o.y,z);mesh.setMatrixAt(order,view);
       mesh.setColorAt(order++,new T.Color().setRGB(...[1,3,5].map(i=>parseInt(color.slice(i,i+2),16)/255)));
     }else fallback(o,o.r,color);
   }
   if(useGL){
      mesh.instanceMatrix.needsUpdate=true;mesh.instanceColor.needsUpdate=true;
      try{renderer.render(scene,camera)}catch(e){renderer=null;gl.hidden=true;request();return}
   }
   if(launch){
     launchDraw.labels(fg,model,state,launchFrame,visible,sel,over,circ,ln);
     if(spin)request();return;
   }
   const stamps=[];
   if(labels&&diag)paintWordLabels(fg,visible,model,sel,over,muted,W,H);
   if(labels&&!diag){
     for(const o of [...visible].reverse()){
       const n=o.node, value=n.x.toString(), hot=n===sel||over?.node===n||cum&&n.v<=1;
       if(muted(n)&&!hot)continue;
       if(!hot&&(o.r<7.7||visible.length>240&&!(cum&&(n.v<=2||layer!==null&&n.v<=layer&&layer<=4))))continue;
       if(!hot&&stamps.some(p=>Math.hypot(o.x-p.x,o.y-p.y)<p.r+o.r-3))continue;
       const font=Math.min(18,o.r*.94,2*o.r/(.62*value.length+.34));
       if(font<(cum?8.3:9)&&!hot)continue;
       stamps.push(o);
       fg.textAlign='center';fg.textBaseline='middle';fg.font='600 '+Math.max(cum?9.5:11,font)+'px -apple-system, BlinkMacSystemFont, Arial, sans-serif';
       let yy=o.y+.7;
       if(font<(cum?8.3:9)&&!(cum&&n.v<=1)){yy=o.y-o.r-15;const ww=fg.measureText(value).width+12;fg.fillStyle='#0a1522ed';fg.fillRect(o.x-ww/2,yy-9,ww,18)}
       fg.lineWidth=2.2;fg.strokeStyle='rgba(12,21,32,.48)';fg.strokeText(value,o.x,yy);
       fg.fillStyle='#fff';fg.fillText(value,o.x,yy);
     }
   }
   for(const o of visible){
    if(diag&&o.r>=5&&(!muted(o.node)||o.node===sel)&&o.node.v===(layer??model.v))circ(fg,o,o.r+1.5,null,diagonalLayout.tint(o.node.v,model),1.2);
    if(!diag&&cum&&o.node.v<=1&&!muted(o.node))circ(fg,o,o.r+(o.r<8?.65:2),null,'#f3c883da',o.r<8?1:1.45);
    if(diag&&!model.binary&&o.node!==sel&&o.node.bits===sel.bits&&!muted(o.node)&&o.r>=5) circ(fg,o,o.r+3.1,null,"#81dfd2bd",1.3);
    if(o.node===sel){circ(fg,o,o.r+4.2,null,'#edfaf6',1.6);circ(fg,o,o.r+7.5,null,'#8fe9db55',1)}
    else if(over?.node===o.node)circ(fg,o,o.r+3.1,null,'#f3fcffdd',1.2);
   }
   if(spin)request();
 }
 function hit(x,y){
   let best=null,dd=Infinity;
   for(let j=pickables.length-1;j>=0;j--){
     const o=pickables[j],dist=Math.hypot(o.x-x,o.y-y);
     if(dist<=Math.max(7,o.r+3)&&dist<dd){best=o;dd=dist}
   }return best;
 }

 function zoom(q,x=W/2,y=H/2){
   const prev=mag;mag=clamp(mag*q,.22,model?.diagonal?Math.max(40,42/(base*Math.min(diagFrame.dy,diagFrame.cols[model.v].step))):model?.tree?Math.max(10,38/base):model.cumulative?Math.max(10,135/base):8);
   dx=(dx+W/2-x)*mag/prev+x-W/2;dy=(dy+H/2-y)*mag/prev+y-H/2;request();
 }
 function clear(){over=null;tip();request()}
 function pan(a,b){dx+=a;dy+=b;request()}
 function orbit(a,b){
   if(model.tree||!model.v)return pan(a,b);
   stopSpin();cameraBasis();
   // Rotate about the point underneath the centre when zoomed and panned.
   // Preserve the selected point as pivot if it was explicitly centred.
   const anchor=model.launch&&mag>1.01?launchFrame?.map.get(selected):null;
   const track=!model.launch&&(dx||dy)&&mag>1.01;
   let pivot;
   if(track){
     const selectedPoint=pts[model.nodes.indexOf(selected)];
     const z=selectedPoint?coord(selectedPoint)[2]:0;
     pivot=focus.map((w,j)=>w-sx[j]*dx/unit+sy[j]*dy/unit+sz[j]*z);
   }
   az-=a*.008;alt=clamp(alt+b*.007,-1.52,1.52);
   if(anchor&&Math.hypot(anchor.x-W/2,anchor.y-H/2)<25){
     const o=launchDraw.layout(model,W,H,az,alt,mag,dx,dy).map.get(selected);
     dx+=anchor.x-o.x;dy+=anchor.y-o.y;
   }
   if(pivot){
     cameraBasis();
     const [u,v]=coord(pivot);dx=-u*unit;dy=v*unit;
   }
   request();
 }
 const controls=orbitControls(front,{
   zoom,pan,orbit,clear,reset:restore,glide:()=>!model.tree&&model.v>0,
   click(x,y){const o=hit(x,y);if(o)pick(o)},
   hover(x,y){over=hit(x,y);front.style.cursor=over?'pointer':'grab';tip(over,x,y);request()}
 });
 front.onkeydown=e=>{
  if(['ArrowRight','ArrowLeft','ArrowUp','ArrowDown','+','=','-','0','Home'].includes(e.key))e.preventDefault();else return;
  if(e.key.startsWith('Arrow')&&e.shiftKey){
    orbit(e.key==='ArrowRight'?17:e.key==='ArrowLeft'?-17:0,e.key==='ArrowUp'?-15:e.key==='ArrowDown'?15:0);
  }else if(e.key.startsWith('Arrow'))navigate(['ArrowRight','ArrowDown'].includes(e.key)?1:-1);
  else if(e.key==='Home'||e.key==='0')restore();else zoom(e.key==='-'?.8:1.25);
 };
 return {show(m,s,sel,refit=false){
   active=true;selected=sel;state=s;spin=!!(s.spin&&!m.tree&&m.v>0);
   if(m!==model||refit){layout(m);over=null;reset()}request()
 },pause(){active=false;spin=false;over=null;controls.cancel();tip()},zoom,reset:restore,resize:request,
 focus(){
   if(model.launch){
     const o=launchFrame?.map.get(selected);if(!o)return;
     mag=Math.max(1.35,Math.min(22,21/o.rad));dx=-o.x0*mag;dy=-o.y0*mag;request();return;
   }
   const i=model.nodes.indexOf(selected);if(i<0)return;basis();mag=model.diagonal?Math.max(1.2,38/(base*Math.min(diagFrame.dy,diagFrame.cols[selected.v].step))):Math.max(1,Math.min((model.cumulative?94:38)/base,model.tree?50000:model.cumulative?16:7));const [x,y]=coord(pts[i]);dx=-x*base*mag;dy=y*base*mag;request()},
 frameLayer(t){
   // Switching diagonal restores the whole drawing at the current angle.
   if(model.diagonal){mag=1;dx=0;dy=0;clear();return}
   if(!model.cumulative||t===null)return;
   basis();
   let x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity;
   for(let i=0;i<model.layers[t];i++){
     const [x,y]=coord(pts[i]);x0=Math.min(x,x0);x1=Math.max(x,x1);
     y0=Math.min(y,y0);y1=Math.max(y,y1);
   }
   mag=Math.max(1,Math.min((W-114)/Math.max(x1-x0,2.4),(H-96)/Math.max(y1-y0,2.4),131)/base);
   dx=-(x0+x1)*base*mag/2;dy=(y0+y1)*base*mag/2;request();
 },
 getScreen:()=>pickables.map(o=>({x:o.x,y:o.y,r:o.r,index:o.i,value:o.node?.x.toString(),gap:o.gap})),
 getRenderer:()=>renderer&&!gl.hidden&&!model?.tree?'Three.js WebGL':'Canvas 2D'};
}
