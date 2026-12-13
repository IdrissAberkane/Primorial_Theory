/* Shared orbit controls. A Mac secondary click is a single pointer
   with button 2. A trackpad glide arrives as a stream of pixel deltas. */
function orbitControls(canvas,actions){
 const points=new Map(), listeners=[];
 let moved=false, gesture=0, glideUntil=0;
 const on=(key,fn,opts)=>{canvas.addEventListener(key,fn,opts);listeners.push(()=>canvas.removeEventListener(key,fn,opts))};
 const local=e=>{const b=canvas.getBoundingClientRect();return [e.clientX-b.left,e.clientY-b.top]};
 function turn(x,y,pan){
   if(pan&&actions.pan)actions.pan(x,y);
   else actions.orbit(x,y);
 }
 function end(){
   points.clear();canvas.style.cursor='grab';gesture=0;moved=false;
 }
 on('contextmenu',e=>e.preventDefault());
 on('pointerdown',e=>{
   if(e.button>2)return;
   e.preventDefault();
   const [x,y]=local(e);
   if(!points.size){moved=false;canvas.focus?.({preventScroll:true})}
   canvas.setPointerCapture(e.pointerId);
   points.set(e.pointerId,{x,y,x0:x,y0:y,pan:e.shiftKey||e.button===1,select:e.button===0});
   if(points.size>1)moved=true;
   canvas.style.cursor='grabbing';actions.clear?.();
 });
 on('pointermove',e=>{
   const p=points.get(e.pointerId),[x,y]=local(e);
   if(!p){
     if(!points.size&&e.pointerType!=='touch')actions.hover?.(x,y);
     return;
   }
   if(points.size===2){
     const other=[...points.values()].find(a=>a!==p);
     const d=Math.hypot(p.x-other.x,p.y-other.y),next=Math.hypot(x-other.x,y-other.y);
     if(next>3&&d>3)actions.zoom(next/d,(x+other.x)/2,(y+other.y)/2);
     turn((x-p.x)/2,(y-p.y)/2,p.pan);
   }else if(points.size===1){
     if(!moved&&Math.hypot(x-p.x0,y-p.y0)>3)moved=true;
     if(moved)turn(x-p.x,y-p.y,p.pan||e.shiftKey);
   }
   p.x=x;p.y=y;
 });
 function release(e){
   const p=points.get(e.pointerId);if(!p)return;
   points.delete(e.pointerId);
   if(!points.size)canvas.style.cursor='grab';
   if(!moved&&e.type==='pointerup'&&p.select&&!p.pan)actions.click?.(...local(e));
 }
 for(const type of ['pointerup','lostpointercapture','pointercancel'])on(type,release);
 on('pointerleave',()=>{if(!points.size)actions.clear?.()});
 // Some browsers emit dblclick even after a drag on the second press.
 on('dblclick',e=>{e.preventDefault();if(!moved)actions.reset();moved=false});
 on('wheel',e=>{
   e.preventDefault();if(gesture||points.size)return;
   const x=e.deltaX||0,y=e.deltaY||0,t=e.timeStamp||Date.now();
   const precise=e.deltaMode===0&&(x!==0||Math.abs(y)<64||t<glideUntil);
   actions.clear?.();
   if(precise&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&actions.glide()){
     glideUntil=t+150;turn(-x*.76,-y*.76,e.shiftKey);
   }else{
     const delta=y*(e.deltaMode===1?16:e.deltaMode===2?140:1);
     actions.zoom(Math.exp(-Math.max(-180,Math.min(180,delta))*(e.ctrlKey?.009:.0024)),...local(e));
   }
 },{passive:false});
 // Safari exposes a native pinch, whereas Chromium sends Ctrl+wheel.
 on('gesturestart',e=>{e.preventDefault();gesture=e.scale||1;actions.clear?.()},{passive:false});
 on('gesturechange',e=>{
   e.preventDefault();
   if(gesture&&e.scale>0){actions.zoom(e.scale/gesture);gesture=e.scale}
 },{passive:false});
 on('gestureend',e=>{e.preventDefault();gesture=0},{passive:false});
 return {cancel:end,destroy(){end();listeners.forEach(f=>f())}};
}
