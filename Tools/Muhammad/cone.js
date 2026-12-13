/* Orthographic view of T² = D² + Y². A world point is [D,Y,T] / cap. */
function makeCone(canvas) {
  const ctx=canvas.getContext('2d'), three=window.THREE;
  const matrix=three ? new three.Matrix4() : null, vector=three ? new three.Vector3() : null;
  const tau=Math.PI*2, clamp=(x,a,b)=>Math.max(a,Math.min(x,b));
  const white='#e6f4ff', frame='#8aa8c3', blue='#64a9ff', green='#64dec0', gold='#edc17c';
  const pointers=new Map(), listeners=[];
  let yaw=.75, pitch=.30, mag=1, config=null, dirty=0, dead=false;
  const originalTouch=canvas.style.touchAction, originalCursor=canvas.style.cursor;
  canvas.style.touchAction='none'; canvas.style.cursor='grab';

  function paint(){
    if(!config || dead)return;
    const W=canvas.clientWidth,H=canvas.clientHeight;
    if(!W||!H)return;
    const dpr=clamp(window.devicePixelRatio || 1,1,2.5);
    if(canvas.width!==Math.round(W*dpr))canvas.width=Math.round(W*dpr);
    if(canvas.height!==Math.round(H*dpr))canvas.height=Math.round(H*dpr);
    ctx.setTransform(dpr,0,0,dpr,0,0);
    ctx.clearRect(0,0,W,H);
    ctx.save();ctx.lineJoin='round';ctx.lineCap='round';
    const {k,v,eps,B,mode}=config, grid=mode==='grid', t0=k+v;
    // Keep the intercept visibly movable. Widen the view to include the far
    // vertex of bounded cuts until the ellipse exceeds the available window.
    const extent=config.limit||8, tilt=Math.abs(eps);
    const cap=grid ? Math.max(2,t0*1.52) : 1.14*B+1.05*Math.min(extent,12);
    const compact=W<490||H<370, az=Math.cos(yaw), bz=Math.sin(yaw);
    const cp=Math.cos(pitch), sp=Math.sin(pitch);
    const S=mag*Math.min((W-(compact?34:88))/2.16,(H-(compact?34:70))/(cp+1.48*Math.abs(sp)));
    const ox=W/2, oy=H/2+S*(cp+.54*Math.abs(sp))/2;
    if(matrix) matrix.set(az,-bz,0,0, -bz*sp,-az*sp,cp,0, bz*cp,az*cp,sp,0, 0,0,0,1);
    function project([x,y,z]){
      if(matrix){
        vector.set(x,y,z).applyMatrix4(matrix);
        return [ox+S*vector.x,oy-S*vector.y,vector.z];
      }
      return [ox+S*(az*x-bz*y),oy-S*(cp*z-sp*(bz*x+az*y)),cp*(bz*x+az*y)+sp*z];
    }
    function line(pts,color,alpha,width=1,dash=[],fill=false){
      if(pts.length<2)return;
      ctx.globalAlpha=alpha;ctx.beginPath();
      for(let j=0;j<pts.length;j++)(j?ctx.lineTo(pts[j][0],pts[j][1]):ctx.moveTo(pts[j][0],pts[j][1]));
      if(fill){ctx.closePath();ctx.fillStyle=color;ctx.fill();}
      else{ctx.strokeStyle=color;ctx.setLineDash(dash);ctx.lineWidth=width;ctx.stroke();}
    }
    function dot([x,y],r,c,alpha=1,ring=0){
      ctx.globalAlpha=alpha;ctx.beginPath();ctx.arc(x,y,r,0,tau);
      if(ring){ctx.setLineDash([]);ctx.lineWidth=ring;ctx.strokeStyle=c;ctx.stroke();}
      else {ctx.fillStyle=c;ctx.fill();}
    }
    const used=[];
    function label(p,txt,c,dx=0,dy=0,large=false) {
      const px=compact?11:12;
      ctx.font=(large?'600 ':'500 ')+px+'px ui-monospace, Menlo, Consolas, monospace';
      const textW=ctx.measureText(txt).width, w=textW/2+4,h=px/2+4;
      for(const [a,b] of [[dx,dy],[dx,-dy],[-dx,dy],[-dx,-dy],[0,19],[0,-19]]){
        let X=p[0]+a,Y=p[1]+b;
        if(X<w+3||Y<h+3||X>W-w-3||Y>H-h-3||used.some(([u,s,g,f])=>Math.abs(X-u)<g+w+2&&Math.abs(Y-s)<h+f+2))continue;
        used.push([X,Y,w,h]);
        ctx.textAlign='center';ctx.textBaseline='middle';
        ctx.globalAlpha=.92;ctx.strokeStyle='#0c141e';ctx.lineWidth=4;ctx.setLineDash([]);
        ctx.strokeText(txt,X,Y);ctx.globalAlpha=1;ctx.fillStyle=c;ctx.fillText(txt,X,Y);return;
      }
    }
    const O=project([0,0,0]), rim=(r,a)=>project([r*Math.sin(a),r*Math.cos(a),r]);
    const axis=[[.5,0,0],[0,.5,0],[0,0,1.14]].map(project);
    const glow=ctx.createRadialGradient(ox,H*.48,0,ox,H*.48,Math.max(1,S*1.22));
    glow.addColorStop(0,'rgba(61,131,175,.115)');glow.addColorStop(1,'rgba(61,131,175,0)');
    ctx.globalAlpha=1;ctx.fillStyle=glow;ctx.fillRect(0,0,W,H);
    for(let i=-5;i<=5;i++){
      const n=i*.08;
      line([[n,-.4,0],[n,.4,0]].map(project),frame,.105);
      line([[-.4,n,0],[.4,n,0]].map(project),frame,.105);
    }
    for(const a of axis){
      line([O,a],frame,.64,1.1,a===axis[2]?[4,4]:[]);
      let angle=Math.atan2(a[1]-O[1],a[0]-O[0]);
      const tail=d=>[a[0]-7*Math.cos(angle+d),a[1]-7*Math.sin(angle+d)];
      line([tail(-.43),a,tail(.43)],frame,.9,1.2);
    }
    // A convex cone has two transparent skins. The signed normal separates them.
    const frontier=Math.acos(clamp(sp/cp,-1,1));
    function mesh(front){
      const start=yaw+(front?-frontier:frontier), span=front?2*frontier:tau-2*frontier;
      if(span<1e-5)return;
      const arc=(r,N)=>Array.from({length:N+1},(_,i)=>rim(r,start+span*i/N));
      line([O,...arc(1,132)],front?'#5484ac':'#7398bd',front?.069:.054,0,[],true);
      for(let i=1;i<=8;i++){
        const end=i===8;
        line(arc(i/8,132),end?'#a1c3de':frame,end?(front?.75:.50):(front?.29:.16),end?1.4:.75);
      }
      for(let i=0;i<32;i++){
        const a=tau*i/32;
        if((cp*Math.cos(a-yaw)-sp>0)===front)
          line([O,rim(1,a)],frame,(i%4===0?.34:.17)*(front?1:.6),i%4===0?1:.72);
      }
      if(frontier>0&&frontier<Math.PI)line([rim(1,start),O,rim(1,start+span)],'#9cc5dd',.44,1.05);
    }
    mesh(false);
    // Clip each slanted plane against a slightly expanded octagonal cone.
    const cuts=grid?[{a:-1,b:2*k/cap,c:blue},{a:1,b:2*v/cap,c:green}]:[{a:eps,b:B/cap,c:gold}];
    function plate(cut){
      const {a,b,c}=cut, point=([x,y])=>project([x,y,b+a*x]);
      let poly=[[-1.07,-1.07],[1.07,-1.07],[1.07,1.07],[-1.07,1.07]];
      function clip(f){
        const next=[];
        poly.forEach((p,i)=>{
          const q=poly[(i+1)%poly.length], m=f(...p), n=f(...q);
          if(m>=0)next.push(p);
          if((m>=0)!==(n>=0)){
            const u=m/(m-n);
            next.push([p[0]+u*(q[0]-p[0]),p[1]+u*(q[1]-p[1])]);
          }
        });poly=next;
      }
      clip(x=>b+a*x);clip(x=>1.018-b-a*x);
      for(let i=0;i<8;i++){
        const r=i*tau/8;
        clip((x,y)=>.117+b+a*x-Math.cos(r)*x-Math.sin(r)*y);
      }
      if(!poly.length)return;
      const ps=poly.map(point);
      line(ps,c,grid?.094:.127,0,[],true);line([...ps,ps[0]],c,.50,.92);
      for(const dim of [0,1]) for(let i=-6;i<=6;i++){
        const at=i/6, pair=[];
        poly.forEach((p,j)=>{
          const q=poly[(j+1)%poly.length];
          if((p[dim]<=at)===(q[dim]<=at))return;
          const s=(at-p[dim])/(q[dim]-p[dim]);
          pair.push(point([p[0]+s*(q[0]-p[0]),p[1]+s*(q[1]-p[1])]));
        });
        if(pair.length===2)line(pair,c,i?.12:.29,i?.65:1);
      }
    }
    cuts.forEach(plate);mesh(true);
    function trace({a,b,c},sign) {
      // Work on D' = sign(a) D. Then -b/(1+|a|) ≤ D' ≤ min(T cap, other root).
      const f=Math.abs(a),lo=-b/(1+f),hi=Math.min(f?(1-b)/f:1, f<1?b/(1-f):1);
      if(hi<lo-1e-9)return;
      const points=[];
      for(let i=0;i<=220;i++){
        const x=lo+(hi-lo)*(.5-.5*Math.cos(Math.PI*i/220));
        const t=b+f*x, y=sign*Math.sqrt(Math.max(0,(t-x)*(t+x)));
        points.push(project([a<0?-x:x,y,t]));
      }
      if(sign<0)line(points,c,.65,1.6,[5,5]);
      else{
        line(points,c,.11,9);line(points,c,.19,5);
        line(points,c,1,2.45);
      }
    }
    for(const cut of cuts)if(cut.b>0)trace(cut,-1);
    cuts.forEach(c=>trace(c,1));
    if(grid){
      const y=2*Math.sqrt(k*v)/cap, d=(k-v)/cap,t=t0/cap;
      const top=project([d,y,t]), mirror=project([d,-y,t]), foot=project([d,y,0]);
      if(y>0){
        line([top,mirror],white,.35,1,[3,4]);dot(mirror,4,'#0c141e');dot(mirror,4,white,.82,1.4);
      }
      if(t>0){line([top,foot],white,.32,1,[3,4]);dot(foot,2.4,white,.55);}
      dot(top,11,white,.105);dot(top,7,white,.66,1.2);dot(top,4.1,white);
      label(top,'('+k+', '+v+')',white,0,-20,true);
    }
    if(!grid&&t0<=cap){
      const on=Math.abs(t0-eps*(k-v)-B)<1e-8;
      const p=project([(k-v)/cap,2*Math.sqrt(k*v)/cap,t0/cap]);
      if(t0>0){
        dot(p,10,on?gold:white,.15);dot(p,7,on?gold:white,.92,1.3);dot(p,4,white);
        label(p,k===2&&v===2?'17':'('+k+', '+v+')',on?gold:white,0,-18,true);
      }
    }
    if(!grid||t0>0){dot(O,5,'#0c141e');dot(O,3.2,white);}
    ['D','Y','T'].forEach((txt,i)=>{
      const p=axis[i],angle=Math.atan2(p[1]-O[1],p[0]-O[0]);
      label(p,txt,'#bdcfdf',Math.cos(angle)*14,Math.sin(angle)*14,true);
    });
    if(!compact&&(!grid||t0>0))label(O,'0',frame,-10,15);
    ctx.restore();
  }

  function queue(){
    if(!dirty&&!dead)dirty=requestAnimationFrame(()=>{dirty=0;paint()});
  }
  function zoom(factor){if(factor>0){mag=clamp(mag*factor,.48,5);queue();}}
  function reset(){yaw=.75;pitch=.30;mag=1;queue();}
  function on(type,fn,opts){
    canvas.addEventListener(type,fn,opts);listeners.push(()=>canvas.removeEventListener(type,fn,opts));
  }
  on('pointerdown',e=>{
    if(e.button!==0)return;
    pointers.set(e.pointerId,[e.clientX,e.clientY]);canvas.setPointerCapture(e.pointerId);
    canvas.style.cursor='grabbing';
  });
  on('pointermove',e=>{
    const from=pointers.get(e.pointerId);if(!from)return;
    const next=[e.clientX,e.clientY];pointers.set(e.pointerId,next);
    if(pointers.size===2){
      const other=[...pointers].find(([id])=>id!==e.pointerId)[1];
      const distance=p=>Math.hypot(p[0]-other[0],p[1]-other[1]);
      zoom(distance(next)/Math.max(2,distance(from)));
    }else if(pointers.size===1){
      yaw-=(next[0]-from[0])*.009;
      pitch=clamp(pitch+(next[1]-from[1])*.008,-1.48,1.48);
      queue();
    }
  });
  function up(e){pointers.delete(e.pointerId);if(!pointers.size)canvas.style.cursor='grab';}
  for(const name of ['pointerup','pointercancel','lostpointercapture'])on(name,up);
  on('wheel',e=>{e.preventDefault();zoom(Math.exp(-clamp(e.deltaY*(e.deltaMode===1?16:1),-180,180)*.0018));},{passive:false});
  on('dblclick',reset);
  return {
    update(cfg){config={...cfg};paint();},
    reset,zoom,
    destroy(){dead=true;cancelAnimationFrame(dirty);listeners.forEach(f=>f());pointers.clear();canvas.style.touchAction=originalTouch;canvas.style.cursor=originalCursor;}
  };
}
