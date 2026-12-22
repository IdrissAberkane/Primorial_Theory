(function(){
  'use strict';
  const el=id=>document.getElementById('pa-'+id);
  const panel=document.getElementById('partner-lab');
  if(!panel)return;
  // Strike zero in both lists. A different reading never edits a later list.
  function read(z,mode){
    let sites=[],live=[],primorial=1,signed=0,S=0;
    for(let v=6*(Math.floor((z+1)/6)+1);v<z*z;v+=6){
      sites.push(v);
      live.push(v-1,v+1);
    }
    const tickets=new Map(),groups=[[],[]];
    for(let q=5;q<=z;q++){
      let prime=true;
      for(let d=2;d*d<=q;d++)if(q%d===0){prime=false;break;}
      if(!prime)continue;
      if(primorial<=z)primorial*=q;
      if(primorial>z && q>Math.pow(z,200/427)){
        const R=sites.length,N=live.length;
        const F=Array(q).fill(0),E=Array(q).fill(0);
        for(const v of sites){F[(v-1)%q]++;F[(v+1)%q]++;}
        for(const t of live)E[t%q]++;
        const score=F.map((h,a)=>N*h-2*R*E[a]);
        const peak=Math.max(...score);
        const a=mode==='low'?score.indexOf(peak):mode==='high'?score.lastIndexOf(peak):
          (Number(mode)%q+q)%q;
        const s=score[a]/(R*N),b=Math.log(z/q)>=1?0:1;
        groups[b].push(q);
        signed+=s;
        if(s>0){
          S+=s;
          for(const v of sites)if((v-1)%q===a||(v+1)%q===a){
            if(!tickets.has(v))tickets.set(v,[0,0]);
            tickets.get(v)[b]+=s/F[a];
          }
        }
      }
      sites=sites.filter(v=>(v*v-1)%q!==0);
      live=live.filter(t=>t%q!==0);
    }
    let aa=0,ab=0,bb=0;
    for(const [u,v] of tickets.values()){
      const weight=1/((u+v)*S);
      aa+=u*u*weight;ab+=u*v*weight;bb+=v*v*weight;
    }
    const a=aa+ab,b=bb+ab,same=aa+bb,other=a*a+b*b;
    return {n:tickets.size,signed,S,groups,aa,ab,bb,same,other,a,b};
  }
  let switched=false,law;
  const say=(key,t)=>{el(key).textContent=t;};
  const percent=p=>(100*p).toFixed(4)+'%';
  function paint(){
    const {n,signed,S,groups,aa,ab,bb,same,other,a,b}=law;
    const [x,y,z]=switched?[a*a,a*b,b*b]:[aa,ab,bb];
    el('within').setAttribute('aria-pressed',String(!switched));
    el('across').setAttribute('aria-pressed',String(switched));
    say('groups',groups.map((g,i)=>'Group '+(i?'B':'A')+' covers primes '+g[0]+' to '+g[g.length-1]+'.').join(' '));
    say('count',String(n));say('price',S.toFixed(6));say('same',percent(same));say('other',percent(other));
    say('caption',switched?'Independent centres · draw 2 →':'One centre · draw 2 →');
    for(const [k,p] of Object.entries({aa:x,ab:y,ba:y,bb:z}))say(k,p.toFixed(6));
    say('result','Switching lowers agreement by '+(100*(same-other)).toFixed(4)+
      ' percentage points. '+(ab===0?'At zero a paid centre leaves on its only paying strike. ':
      'Each draw still has probability '+percent(a)+' of landing in A. ')+
      'The sum before clipping is '+signed.toFixed(6)+'.');
    panel.dataset.law=[n,signed,S,aa,ab,bb,same,other,same-other].map((p,i)=>i?Math.round(p*1e6):p).join(' ');
  }
  function change(){law=read(Number(el('z').value),el('mode').value);paint();}
  for(const key of ['z','mode'])el(key).addEventListener('change',change);
  el('within').addEventListener('click',()=>{switched=false;paint();});
  el('across').addEventListener('click',()=>{switched=true;paint();});
  change();panel.hidden=false;
})();
