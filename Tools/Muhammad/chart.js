/* Pair counts are measured before contraction. One interactive copy per cell. */
function drawConics(svg, cfg, onPick) {
  const box = svg.getBoundingClientRect();
  const W = Math.round(box.width || svg.clientWidth || 640);
  const H = Math.round(box.height || svg.clientHeight || 480);
  const L = +cfg.limit, k = +cfg.k, v = +cfg.v, c = +cfg.eps, B = +cfg.B;
  const J = Math.min(9,L);
  const cut = cfg.mode === 'cut', mirror = !!cfg.mirror;
  const region = !!cfg.region && !cut;
  const small = W < 500 || H < 400, edge = small ? 19 : 26;
  const top = small ? 21 : 30, bottom = mirror ? top : (small ? 35 : 44);
  const room = H - top - bottom, half = (W - 2*edge)/2;
  const span = (mirror ? 4 : 2)*Math.sqrt(L*J);
  // Scale x and y identically. Keep at least the nearest vertex of a mixed cut visible.
  let unit = Math.min(half / L, room / span);
  if (cut) {
    unit = Math.min(unit, half / Math.max(0.01, B / (1 + Math.abs(c))),room / ((mirror?2:1)*B));
    if (Math.abs(c) < 1) {
      const fit = Math.min(half*(1-Math.abs(c))/B, room*Math.sqrt(1-c*c)/((mirror ? 2 : 1)*B));
      unit = Math.min(unit, Math.max(unit*.47,fit));
    }
  }
  const ox = W/2, oy = mirror ? H/2 : H-bottom, x = d => ox+unit*d, y = z => oy-unit*z;
  const dMax = (W/2-9)/unit, yMax = (oy-8)/unit;
  const fmt = n => String(+n.toFixed(2)), pair = (a,b) => fmt(a)+','+fmt(b);
  const map = (d,z) => pair(x(d),y(z));
  const P = '#64a9ff', M = '#64dec0', G = '#edc17c', F = '#f3f8ff';
  const ticks = unit > 36 ? 1 : unit > 17 ? 2 : unit > 9 ? 4 : 5;
  const r = Math.max(2.4, Math.min(12.5, unit*.347));
  const hit = Math.min(Math.max(8,unit*.47),21,unit*.49);
  const b = [], labels = [], points = [];
  const path = (d,col,w,a=1,dash='') =>
    '<path d="'+d+'" stroke="'+col+'" stroke-width="'+w+'" stroke-opacity="'+a+'" fill="none" stroke-linecap="round" stroke-linejoin="round"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>';
  const text = (X,Y,t,col,size=11,anchor='middle',weight=500) =>
    '<text x="'+fmt(X)+'" y="'+fmt(Y)+'" fill="'+col+'" font-size="'+size+'" text-anchor="'+anchor+'" font-weight="'+weight+'">'+t+'</text>';
  const clip = svg._sectionClip || (svg._sectionClip = 'budgetCut'+(drawConics.serial=(drawConics.serial||0)+1));
  const focusInChart = svg.contains(document.activeElement) && document.activeElement?.classList.contains('bc-dot');
  svg.setAttribute('viewBox','0 0 '+W+' '+H);
  svg.setAttribute('role','group');
  svg.setAttribute('aria-label','Budget intersections. Left and right change the X count. Up and down change the V count. Press Enter to select.');
  b.push('<defs><clipPath id="'+clip+'"><rect x="4" y="6" width="'+(W-8)+'" height="'+(mirror?H-12:oy+1)+'"/></clipPath></defs>',
    '<style>.bc-dot{outline:none;cursor:pointer;touch-action:manipulation}.bc-dot:hover .bc-hover,.bc-dot:focus-visible .bc-hover{stroke:#fff;stroke-opacity:.97}.bc-dot text{pointer-events:none}</style>',
    '<g font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" style="font-variant-numeric:tabular-nums">');
  // Cartesian units remain visible when the only family in focus is a ray.
  for(let i=0;i<=Math.floor(dMax/ticks);i++){
    for(const d of i ? [i*ticks,-i*ticks] : [0]){
      const X=x(d);
      b.push(path('M'+pair(X,8)+'V'+fmt(mirror?H-8:oy), '#9cbed4',1,d===0?.34:.068));
      if(Math.abs(d)<dMax-14/unit && (!mirror || Math.abs(d)>L+1)) {
        const label = d<0 ? '−'+(-d) : d;
        labels.push(text(X,oy+Math.max(20,r+17),label,'#8da6ba',small?10:11));
      }
    }
  }
  for(let i=1;i*ticks<=yMax;i++){
    const z=i*ticks;
    for(const sign of mirror ? [1,-1] : [1]) {
      const Y=y(sign*z);
      b.push(path('M9,'+fmt(Y)+'H'+(W-9),'#9cbed4',1,.068));
    }
  }
  b.push(path('M8,'+fmt(oy)+'H'+(W-8),'#9cbed4',1,.38));
  labels.push(text(W-9,oy-9,'D','#aac3d4',12,'end',600),text(ox+10,16,'Y','#aac3d4',12,'start',600));
  const arcs = [], principal = [];
  // Vary the square root of the free budget. Each parabola is an exact quadratic Bézier.
  for(let i=1;i<=L;i++) for(const s of [1,-1]){
    if(s===-1&&i>J)continue;
    const active = s===1 ? i===k : i===v, col = s===1 ? P : M;
    const z = Math.min(2*Math.sqrt(i*(i+dMax)),yMax);
    const val = u => s*(i-u*u/(4*i));
    const make = (a,b) => 'M'+map(val(a),a)+'Q'+map(s*(i-a*b/(4*i)),(a+b)/2)+' '+map(val(b),b);
    const z0 = Math.min(z,2*Math.sqrt(i*(s===1?J:L)));
    const stroke = active && !cut;
    const layer = stroke ? principal : arcs;
    const w=stroke ? 2.45 : (unit<16 ? .78 : 1.15);
    if(z>z0) layer.push(path(make(z0,z),col,w,stroke?.62:(cut?.085:.14),'3 5'));
    const a=make(0,z0);
    if(stroke) layer.push(path(a,col,7,.082));
    layer.push(path(a,col,w,stroke?.98:(cut?.20:.36)));
  }
  if(!cut && k===0) principal.push(path('M'+map(0,0)+'L'+map(-J,0),P,2.7));
  if(!cut && v===0) principal.push(path('M'+map(0,0)+'L'+map(L,0),M,2.7));
  if(region){
    const u=Math.sqrt(k*v);
    if(k*v>0) {
      // Bound the two ceilings with the same exact quadratic arcs as the grid.
      const lens='M'+map(k,0)+' Q'+map(k,u)+' '+map(k-v,2*u)+' Q'+map(-v,u)+' '+map(-v,0)+'Z';
      principal.unshift('<path d="'+lens+'" fill="'+G+'" opacity=".14"/>');
    }
    principal.push(path('M'+map(-v,0)+'L'+map(k,0),G,2,.75));
  }
  if(cut && B>0) {
    // Radial equation T = B / (1 − ε cos θ). Limit T to the plotting rectangle's
    // circumradius, which avoids the other hyperbola branch and either asymptote.
    const maxR = Math.hypot(dMax+1,yMax+1);
    let lo=0, hi=Math.PI;
    if (c>0) lo=Math.acos(Math.min(1,Math.max(-1,(1-B/maxR)/c)));
    if (c<0) hi=Math.acos(Math.min(1,Math.max(-1,(1-B/maxR)/c)));
    const n = Math.max(300,Math.round((hi-lo)*Math.max(W,H)/3));
    let d='';
    for(let i=0;i<=n;i++){
      const a=lo+(hi-lo)*i/n, co=Math.cos(a), T=B/(1-c*co);
      d+=(i?'L':'M')+map(T*co,T*Math.sin(a));
    }
    principal.push(path(d,G,9,.087),path(d,G,2.65));
  }
  b.push('<g clip-path="url(#'+clip+')">',arcs.join(''),principal.join(''));
  if(mirror) b.push('<g opacity=".42" transform="translate(0 '+(2*oy)+') scale(1 -1)">',arcs.join(''),principal.join(''),'</g>');
  b.push('</g>');
  const sx=x(k-v), sy=y(2*Math.sqrt(k*v));
  if(k+v>0 && k*v>0) {
    b.push(path('M'+pair(ox,oy)+'L'+pair(sx,sy),F,1.3,.52,'3 4'));
    if(!cut && unit>=22) {
      const u=Math.sqrt(v/(k+v)), t=Math.sqrt(k/(k+v)), a=Math.min(unit*.48,r+5);
      const mark=(h,j)=>pair(sx+a*(u*h-t*j),sy+a*(t*h+u*j));
      b.push(path('M'+mark(1,0)+'L'+mark(1,1)+'L'+mark(0,1),F,1.3,.93));
    }
  }
  if(mirror) labels.push(text(ox,oy+Math.max(18,r+11),'O','#b7ccda',11));
  // Preserve the actual word count as a tooltip and accessible name even when dense.
  for(let a=0;a<=L;a++) for(let j=0;j<=J;j++){
    const count=cfg.counts(a,j), d=a-j, ordinate=2*Math.sqrt(a*j);
    const selected=a===k && j===v;
    const match=cut && Math.abs(a+j-c*d-B)<1e-8*(1+B);
    const within=region&&a<=k&&j<=v;
    const stroke=match?G:selected?F:within?G:!cut&&a===k?P:!cut&&j===v?M:'#98b4cc';
    const active=selected||match||within||(!cut&&(a===k||j===v));
    const X=x(d),Y=y(ordinate);
    const num=String(count), digits=num.length;
    const size=Math.min(12,r*1.15,r*2.7/digits);
    const number=!!count && size>=8.25;
    const R=!count?Math.max(2.2,r*.58):number ? r : r*.76;
    const chosen=selected && count;
    const fill=chosen?F:!count?'#0c141e':(match||within)?'#45371f':!cut&&a===k?'#14325a':!cut&&j===v?'#123939':cut?'#142230':'#192e42';
    const t='k = '+a+', v = '+j+', '+count+(count===1?' legal word':' legal words')+(match?', on the cut':'')+(within?', within both ceilings':'');
    const ringR=Math.min(R+4,unit*.48);
    const dot=['<g class="bc-dot" data-within="'+within+'" data-k="'+a+'" data-v="'+j+'" data-n="'+count+'" transform="translate('+fmt(X)+' '+fmt(Y)+')" role="button" aria-label="'+t+'" aria-pressed="'+selected+'" tabindex="'+(selected?'0':'-1')+'">',
       '<title>'+t+'</title>'];
    if(selected) dot.push('<circle r="'+ringR+'" stroke="'+(match?G:F)+'" stroke-opacity=".85" stroke-width="1.15" fill="none"/>');
    dot.push('<circle r="'+R+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+(active?1.65:1.04)+'" stroke-opacity="'+(active?1:(cut?.51:.70))+'"/>');
    if(number) dot.push(text(0,size*.35,num,chosen?'#112235':active?'#f7fbff':'#c3d6e5',size,'middle',600));
    else if(count) dot.push('<circle r="'+Math.max(1.25,R*.65)+'" fill="'+(active?stroke:'#9baec0')+'"/>');
    dot.push('<circle class="bc-hover" r="'+ringR+'" fill="none" stroke="transparent" stroke-width="1.4"/>',
      '<circle r="'+hit+'" fill="transparent"/></g>');
    points.push(dot.join(''));
  }
  b.push(labels.join(''),points.join(''),'</g>');
  svg.innerHTML=b.join('');
  const dots=svg.querySelectorAll('.bc-dot');
  let tab=dots[k*(J+1)+v] || dots[0];
  const moveFocus=(a,j)=>{
    const target=dots[a*(J+1)+j];
    if(!target) return;
    if(tab) tab.setAttribute('tabindex','-1');
    tab=target;
    tab.setAttribute('tabindex','0');
    tab.focus({preventScroll:true});
  };
  dots.forEach(node=>{
    const a=+node.dataset.k, j=+node.dataset.v;
    node.addEventListener('click',()=>onPick(a,j));
    node.addEventListener('keydown',e=>{
      const key=e.key;
      if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Enter',' '].includes(key)) return;
      e.preventDefault();
      e.stopPropagation();
      if(key==='Enter'||key===' '){onPick(a,j);return;}
      const horiz=a+(key==='ArrowRight')-(key==='ArrowLeft');
      const vert=j+(key==='ArrowUp')-(key==='ArrowDown');
      if(horiz>=0&&horiz<=L&&vert>=0&&vert<=J) moveFocus(horiz,vert);
    });
  });
  if(focusInChart && tab) tab.focus({preventScroll:true});
}
