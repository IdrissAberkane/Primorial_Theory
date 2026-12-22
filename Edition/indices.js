(function(){
  'use strict';
  const panel=document.getElementById('index-lab');
  if(!panel)return;
  const el=k=>document.getElementById('ix-'+k);
  const put=(k,v)=>{el(k).textContent=String(v);};
  function show(){
    const mode=el('mode').value,s=+el('s').value,t=+el('t').value;
    const n=mode==='off'?58:59,m=mode==='off'?256:mode==='equal'?59:257;
    const request=mode==='same'?66:127;
    let D=0,extra=0,L=0,R=0;
    for(const a of [false,true])for(const b of [false,true]){
      const weight=(a?1:n-1)*(b?1:m-1);
      const successful=q=>(a&&b)||(a&&q===66)||(b&&q===request);
      for(let q=0;q<173;q++){
        if(successful(q))D+=weight;
        else if((a||q===request)&&(b||q===66))extra+=weight;
      }
      if(successful(s)&&!successful(t))L+=weight;
      if(successful(t)&&!successful(s))R+=weight;
    }
    const fine=L+R,coarse=Math.abs(L-R);
    const story={basic:'The private tests each have one winning phase.',off:'Exclude phase 8 at 59 and phase 160 at 257.',same:'Give both rows the request 66. A single shared prime still pays only one row.',equal:'Give each private test one winning outcome in 59. Keep the two distinct requests.'};
    put('story',story[mode]+' Private hit rates are 1/'+n+' and 1/'+m+'.');
    put('total',D);put('left',L);put('right',R);put('extra',extra);
    put('fine',fine+' / '+D);put('coarse',coarse+' / '+D);
    el('full-bar').style.width=(100*fine/D)+'%';
    el('one-bar').style.width=(100*coarse/D)+'%';
    const result=!fine?'The full law is unchanged.':!coarse?'Only the full observation detects this swap.':
      fine===coarse?'Both observers see the entire loss.':'Erasing the earlier tests hides '+(fine-coarse)+' / '+D+' of the unit probability mass.';
    put('note',result+' “Hit but fail” counts addresses hitting both rows without two distinct witnesses.');
    panel.dataset.law=[mode,s,t,D,extra,L,R,fine,coarse].join(' ');
  }
  for(const k of ['mode','s','t'])el(k).addEventListener('change',show);
  show();panel.hidden=false;
})();
