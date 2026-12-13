// Level n holds the integers [2^n-1,2^(n+1)-2]. Horizontal position is a
// drawing coordinate. Reserve the exact x-coordinate of every playable V.
const Lanes=(()=>{
  const rows=[],lane=[],level=v=>Math.floor(Math.log2(v+1));
  function add(row){
    let h=rows.length;
    rows.push(row.sort((a,b)=>a[1]-b[1]).map(([v,u])=>lane[v]={v,h,u}));
  }
  add([[0,.5]]);
  add([[2,.206],[1,.5]]);
  add([[4,.095],[6,.312],[5,.5],[3,.789]]);
  add([[8,.047],[7,.16],[9,.27],[11,.388],[12,.55],[10,.673],[13,.789],[14,.923]]);
  for(let n=4;n<=10;n++){
    const m=2**n,anchors=[],others=[],places=[];
    for(let v=m-1;v<2*m-1;v++){
      if(v%8===5)anchors.push([v,lane[(v-1)/4].u]);
      else others.push(v);
    }
    // Allocate the unpinned sites proportionally between adjacent V rails.
    anchors.sort((a,b)=>a[1]-b[1]);
    const slots=[[-1,0],...anchors,[-1,1]];
    let free=others.length;
    const gaps=slots.slice(1).map((a,i)=>({left:slots[i][1],width:a[1]-slots[i][1],i,k:0}));
    function space(g){return g.width/(g.k+(g.i===0||g.i===anchors.length?.5:1))}
    while(free-->0)gaps.reduce((p,g)=>space(g)>space(p)?g:p).k++;
    for(const g of gaps)for(let j=0;j<g.k;j++)places.push(g.left+space(g)*(j+(g.i===0?.5:1)));
    // Keep major cross-branches separated on the first crowded levels.
    function move(v,at){
      const i=others.indexOf(v);if(i<0)return;
      const j=places.reduce((a,x,b)=>Math.abs(x-at)<Math.abs(places[a]-at)?b:a,0);
      [others[i],others[j]]=[others[j],others[i]];
    }
    if(n===4){move(17,.31);move(23,.206);move(15,.07)}
    if(n===5){move(35,.275);move(49,.6)}

    add([...anchors,...others.map((v,i)=>[v,places[i]])]);
  }
  return {rows,lane,level};
})();
function createField(canvas,get) {
  const c=canvas.getContext('2d'),{rows,lane,level}=Lanes;
  const {phase,colors}=Graft,TAU=Math.PI*2;
  let W=0,H=0,dpr=1,zoom=1,dx=0,dy=0,pts=[],fx=[],start=0,raf=0,hover=null;
  const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp=(n,lo,hi)=>Math.max(lo,Math.min(hi,n));
  const color=v=>colors[phase(v)];
  function resize(){
    const a=canvas.getBoundingClientRect();W=a.width;H=a.height;dpr=Math.min(window.devicePixelRatio||1,2.5);
    canvas.width=Math.round(W*dpr);canvas.height=Math.round(H*dpr);
    c.setTransform(dpr,0,0,dpr,0,0);draw();
  }
  function pan(x,y){
    dx=clamp(x,-W*(zoom-1)/2,W*(zoom-1)/2);
    dy=clamp(y,-H*(zoom-1)/2,H*(zoom-1)/2);
    draw();
  }
  function scale(z,x=W/2,y=H/2){
    z=clamp(z,1,16);if(z<1.005)z=1;
    const f=z/zoom;zoom=z;
    pan(dx*f+(x-W/2)*(1-f),dy*f+(y-H/2)*(1-f));
    document.getElementById('scale').textContent=Math.round(zoom*100)+'%';
    document.getElementById('less').disabled=zoom===1;
    document.getElementById('more').disabled=zoom===16;
  }
  function focus(v) {
    const p=pts[v];if(!p)return;
    const x=p.x,y=p.y,prev=zoom;
    scale(Math.max(zoom,Math.min(10,Math.max(1.7,2**p.h*40/W))));
    pan(-(x-W/2-dx)*zoom/prev,-(y-H/2-dy)*zoom/prev);
  }
  function circle(x,y,r,fill,stroke,width=1){
    if(r<=0)return;
    c.beginPath();c.arc(x,y,r,0,TAU);
    if(fill){c.fillStyle=fill;c.fill()}
    if(stroke){c.lineWidth=width;c.strokeStyle=stroke;c.stroke()}
  }
  function line(a,b,col,w){
    c.beginPath();c.moveTo(a.x,a.y);c.lineTo(b.x,b.y);c.strokeStyle=col;c.lineWidth=w;c.stroke();
  }
  function text(s,x,y,size,fill,weight=550,mono=false){
    c.fillStyle=fill;c.font=Math.round(weight/100)*100+' '+size+'px '+(mono?'Menlo,Consolas,monospace':'Arial,sans-serif');
    c.textAlign='center';c.textBaseline='middle';c.fillText(s,x,y+.55);
  }
  function inside(p,m=35){return p&&p.x>-m&&p.x<W+m&&p.y>-m&&p.y<H+m}
  function makeLink(p,q,op,preview,emph,label,gap,room){
    const v=op==='V',hue=preview?'#bfa5ff':v?'#b9b1ed':op==='A'?'#86bfff':'#68dfb2';
    if(!p||!q)return;
    const sx=p.x,sy=p.y,ex=q.x,ey=q.y;
    let lift=v?0:Math.min(gap*.77,Math.max(21,Math.abs(sx-ex)*.15));
    if(!v&&Math.abs(ex-sx)>34&&room.obstacles.length<75){
      // Bend an X around active vertices instead of making them look connected.
      function penalty(l){
        let cost=Math.abs(l-lift)*.03;
        for(const z of room.obstacles){
          if(z===p||z===q)continue;
          const t=(z.x-sx)/(ex-sx);if(t<=0||t>=1)continue;
          const y=sy+(ey-sy)*t-2*l*t*(1-t);
          cost+=Math.max(0,z.r+7-Math.abs(z.y-y));
        }
        return cost;
      }
      if(penalty(lift)>0)lift=[lift,-lift,lift*1.7,-lift*1.7,lift*.4,-lift*.4].reduce((a,b)=>penalty(a)<=penalty(b)?a:b);
    }
    const mx=(sx+ex)/2,my=(sy+ey)/2-lift;
    function trace(){
      c.beginPath();c.moveTo(sx,sy);
      if(v)c.lineTo(ex,ey);else c.quadraticCurveTo(mx,my,ex,ey);
    }
    c.save();c.lineCap='round';trace();
    if(emph){c.strokeStyle=hue+'15';c.lineWidth=8;c.stroke()}
    c.strokeStyle=hue+(preview?'bf':emph?'ff':'ac');
    c.lineWidth=(v?1.9:2.7)*(emph?1.13:1);
    if(!v)c.setLineDash([.1,7.2]);
    c.stroke();c.setLineDash([]);
    // Direction marker on the actual curve, clear of the two vertices.
    const dist=Math.hypot(sx-ex,sy-ey);
    if(dist>q.r+p.r+16){
      const t=1-(q.r+9)/dist;
      const x=sx*(1-t)+ex*t,y=sy*(1-t)+ey*t-2*lift*t*(1-t);
      const a=Math.atan2(ey-sy-2*lift*(1-2*t),ex-sx);
      c.save();c.translate(x,y);c.rotate(a);c.fillStyle=hue;
      c.beginPath();c.moveTo(3.2,0);c.lineTo(-2.2,-3);c.lineTo(-2.2,3);c.closePath();c.fill();c.restore();
    }
    if(label&&dist>(v?40:65)){
      const x=mx+(v?14:0),y=(sy+ey)/2-lift*.5+(v?-2:0);
      if(room(x,y)){
        circle(x,y,9.5,'#191a2b',hue+'57',1);
        text(op,x,y,10.5,hue,650);
      }
    }
    c.restore();
  }
  function draw(){
    if(!W||!H)return;
    const {state:s,t,sites,plan,target,dragging,source}=get();
    const seen=s.board,mobile=W<540||H<440;
    let last=0;
    for(const v of seen.keys())last=Math.max(last,level(v));
    // A hover may reveal deeper outputs. Only re-space the empty rows below
    // the last occupied level, so no drop site can move under the pointer.
    const base=last>=7?10:Math.max(7,last+2);
    let n=base;
    if(plan?.added)for(const y of plan.added)n=Math.max(n,level(y));
    const a=mobile?Math.max(50,Math.min(67,H*.153)):clamp(H*.117,68,99);
    const b=mobile?Math.max(37,Math.min(55,H*.126)):clamp(H*.123,63,102);
    const gutter=mobile?26:clamp(W*.053,39,68),width=W-2*gutter;
    const gap=(H-a-b)*zoom/base;
    const sy=h=>H/2+(a-H/2)*zoom+gap*(h<=last||base===n?h:last+(h-last)*(base-last)/(n-last))+dy;
    const laneX=u=>W/2+(u-.5)*width*zoom+dx;
    const projected=new Set(plan?.added||[]),sitesSet=new Set(sites.map(o=>o.x));
    const highlight=new Set();
    if(t&&t.n>1&&t.n<100)for(const node of t.nodes) highlight.add(node.x);
    if(source!=null&&seen.has(source)){
      highlight.clear();const word=seen.get(source).word;
      for(const nd of seen.values())if(nd.word.startsWith(word))highlight.add(nd.x);
    }
    c.clearRect(0,0,W,H);c.save();c.lineCap='butt';
    const pitch=mobile?19:24;
    c.fillStyle='#9a91c71b';
    for(let x=W*.5%pitch;x<W;x+=pitch)for(let y=sy(0)%pitch;y<H;y+=pitch)c.fillRect(x,y,1.15,1.15);
    pts=[];
    const visible=[],marked=[],labels=[],rmax=clamp(gap*.29,10,mobile?17:23);
    for(let h=0;h<=n;h++){
      const row=rows[h],y=sy(h);
      const sz=width*zoom/row.length;
      const localGap=Math.min(y-sy(h-1),sy(h+1)-y);
      const significant=row.filter(o=>seen.has(o.v)||projected.has(o.v));
      for(const node of row){
        const {v,u}=node,x=laneX(u),hot=seen.has(v),ghost=projected.has(v);
        const point={x,y,v,h,hot,ghost,r:clamp(sz*.23,.6,clamp(gap*.143,3,10))};
        if(hot||ghost){
          // Size by the distance to the next active point, even when grey sites are dense.
          const near=significant.reduce((d,o)=>o===node?d:Math.min(d,Math.abs(o.u-u)*width*zoom),Infinity);
          point.r=Math.min(clamp(near*.40,2.8,rmax),rmax*(ghost?.86:1),Math.max(7,localGap*.36));
          marked.push(point);
        }
        pts[v]=point;
        if(inside(point))visible.push(point);
      }
      if(y<-20||y>H+20)continue;
      c.setLineDash([2,6]);
      line({x:mobile?27:44,y},{x:W-15,y},'#9898c127',1);c.setLineDash([]);
      if(zoom===1){
        const ss=String(h).split('').map(v=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[+v]).join('');
        text('2'+ss,mobile?13:25,y,mobile?10:12,'#8587a4',500,true);
      }
    }
    // A complete binary scaffold, independent of the growing ACV edges.
    for(let h=0;h<n;h++){
      if(sy(h)>H||sy(h+1)<0)continue;
      c.lineWidth=h>=6?.7:1.15;
      c.globalAlpha=clamp(width*zoom/(6*2**h),.13,1);
      c.strokeStyle=h>=6?'#62678443':'#63698858';
      c.beginPath();
      for(let j=0;j<rows[h].length;j++){
        const p=pts[rows[h][j].v];
        for(let k=0;k<2;k++){
          const q=pts[rows[h+1][2*j+k].v];
          if(Math.max(p.x,q.x)<0||Math.min(p.x,q.x)>W)continue;
          c.moveTo(p.x,p.y);c.lineTo(q.x,q.y);
        }
      }
      c.stroke();c.globalAlpha=1;
    }
    for(const p of visible){
      if(p.hot||p.ghost)continue;
      const {x,y,r}=p;
      if(r<1)c.globalAlpha=clamp(width*zoom/(2.8*2**p.h),.12,1);
      circle(x,y,r,r>3?'#3a3d50':'#62667f',r>3?'#636782':null,1);
      c.globalAlpha=1;
      if(r>7&&zoom>1.3&&String(p.v).length<=3)text(p.v,x,y,9,'#cccee0',450);
    }
    const now=performance.now(),dt=now-start;
    const arrival=v=>rm?1000:dt-(fx.find(f=>f.x===v)?.delay??-900);
    const room=(x,y)=>{
      if(marked.some(p=>Math.hypot(p.x-x,p.y-y)<p.r+12)||labels.some(p=>Math.hypot(p.x-x,p.y-y)<24))return false;
      labels.push({x,y});return true;
    };
    room.obstacles=marked;
    for(const nd of seen.values()){
      if(nd.parent===null)continue;
      c.globalAlpha=clamp((arrival(nd.x)+35)/140,0,1);
      const emph=highlight.has(nd.x)&&highlight.has(nd.parent);
      makeLink(pts[nd.parent],pts[nd.x],nd.op,false,emph,marked.length<23&&gap>47||emph&&gap>65,gap,room);
      c.globalAlpha=1;
    }
    if(plan?.added)for(let i=1;i<t.nodes.length;i++){
      const node=t.nodes[i],end=plan.values[i];
      if(!seen.has(end))makeLink(pts[plan.values[node.p]],pts[end],node.op,true,false,projected.size<13&&gap>45,gap,room);
    }
    for(const p of marked){
      if(!inside(p,64))continue;
      const {x,y,v,ghost}=p;
      const tint=color(v),site=sitesSet.has(v),chosen=v===target&&site;
      const ago=arrival(v);
      c.globalAlpha=clamp(ago/100,0,1);
      const burst=ago<620&&ago>=0&&!rm;
      const r=p.r*(burst?1+.13*Math.sin(Math.PI*clamp(ago/310,0,1)):1);
      if(r>7&&!ghost){
        const glow=c.createRadialGradient(x,y,0,x,y,2.2*r);
        glow.addColorStop(0,tint+(chosen?'65':'43'));glow.addColorStop(1,tint+'00');
        circle(x,y,2.2*r,glow);
      }
      if(!ghost){
        if(burst)circle(x,y,r+ago*.055,null,tint+Math.floor(190*(1-ago/620)).toString(16).padStart(2,'0'),2);
        if(site){
          circle(x,y,r+5,'#201934',chosen?'#c5aaff':'#ac92ed',chosen?2.6:1.8);
          if(chosen||dragging)circle(x,y,r+9,null,'#b098ff63',1.25);
        }else if(v===hover||v===source)circle(x,y,r+4,null,'#f1eaff',1.8);
        const g=c.createLinearGradient(x,y-r,x,y+r);
        g.addColorStop(0,tint);g.addColorStop(.52,tint);g.addColorStop(1,{B:'#f4605b',A:'#438fee',C:'#33be8c'}[phase(v)]);
        circle(x,y,r,g,'#fdfaff8a',1.1);
        c.beginPath();c.arc(x,y,r-1.6,Math.PI*1.12,Math.PI*1.88);
        c.strokeStyle='#ffffff45';c.lineWidth=1.5;c.stroke();
      }else{
        circle(x,y,r,'#29283c');
        c.setLineDash([3.5,3]);circle(x,y,r,null,'#b8a2f9',1.6);c.setLineDash([]);
      }
      const fs=Math.min(r*1.05,r*2.85/(String(v).length+.3),mobile?13:16);
      if(fs>=7.4)text(v,x,y,fs,ghost?'#d3c3fc':'#121428',680);
      c.globalAlpha=1;
    }
    if(hover!=null&&pts[hover]&&!seen.has(hover)&&!projected.has(hover)){
      const p=pts[hover];circle(p.x,p.y,Math.max(5,p.r+3),null,'#b6b5c5',1.2);
    }
    c.restore();
    if(fx.length&&!rm&&dt<980){cancelAnimationFrame(raf);raf=requestAnimationFrame(draw)}
  }
  function hit(x,y,touch=false,onlyReached=false){
    let min=Infinity,found=null;
    for(const p of pts){
      if(!p||(!p.hot&&onlyReached))continue;
      const dist=Math.hypot(x-p.x,y-p.y);
      const r=p.hot?Math.max(touch?20:12,p.r+(touch?11:7)):Math.max(4,p.r+2);
      const score=dist/r+(p.hot?0:.65);
      if(dist<=r&&score<min){min=score;found=p.v}
    }
    return found;
  }
  function burst(added){
    fx=added.map((x,i)=>({x,delay:Math.min(330,i*70)}));start=performance.now();draw();
  }
  return {resize,draw,pan,scale,focus,hit,burst,at:v=>pts[v],hover:v=>{if(hover!==v){hover=v;draw()}},cam:()=>({zoom,dx,dy})};
}
