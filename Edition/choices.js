(() => {
  'use strict';
  const lab=document.getElementById('choices-lab');
  if(!lab) return;
  const get=id=>document.getElementById('ch-'+id);
  const menu=get('order'), buttons=Array.from(get('path').querySelectorAll('button'));
  const examples=lab.querySelectorAll('[data-ch-example]');
  const primes=[2,3,5,7];
  const addresses=Array.from({length:210},(_,u)=>u);
  const offsets=Array.from({length:24},(_,j)=>73+j);
  // Two overlapping length-18 voids with starts 73+u and 79+u.
  const goal=addresses.filter(u=>offsets.every(x=>primes.some(q=>((x+u)**2-1)%q===0)));
  const paid=new Set();

  function orders(prefix,rest){
    if(!rest.length){
      const option=document.createElement('option');
      option.value=prefix.join('');
      option.textContent=prefix.join(' → ');
      menu.append(option);
    }
    for(const q of rest) orders([...prefix,q],rest.filter(r=>r!==q));
  }
  orders([],primes);

  // Values are numerators over the number of possible remaining paid inputs.
  // Maximal success and minimal mean cost may use different free choices.
  function solve(order){
    const den=[1,1,1,1,1];
    for(let i=3;i>=0;i--) den[i]=den[i+1]*(paid.has(order[i])?order[i]:1);
    function branch(i,targets){
      if(!targets.length) return [0,Infinity];
      if(i===order.length) return [1,0];
      const q=order[i];
      const children=Array.from({length:q},(_,x)=>branch(i+1,targets.filter(v=>v%q===x)));
      const min=Math.min(...children.map(t=>t[1]));
      if(!paid.has(q)) return [Math.max(...children.map(t=>t[0])),min];
      // At a paid reading keep x or spend one change for the cheapest child.
      return [children.reduce((s,t)=>s+t[0],0),children.reduce((s,t)=>s+Math.min(t[1],min+den[i+1]),0)];
    }
    const [wins,cost]=branch(0,goal);
    return {wins,cost,den:den[0]};
  }

  function show(){
    const order=Array.from(menu.value,Number);
    const charged=primes.filter(q=>paid.has(q)), free=primes.filter(q=>!paid.has(q));
    const key=menu.value+'-'+charged.join('');
    examples.forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.chExample===key)));
    buttons.forEach((button,j)=>{
      const q=order[j];
      button.querySelector('b').textContent=String(q);
      button.querySelector('span').textContent=paid.has(q)?'Charged':'Free';
      button.setAttribute('aria-label','Charge prime '+q);
      button.setAttribute('aria-pressed',String(paid.has(q)));
    });
    const {wins,cost,den}=solve(order);
    // Every integer below den gives one possible word on the charged primes.
    let known=0;
    for(let u=0;u<den;u++)
      known+=Math.min(...goal.map(v=>charged.filter(q=>u%q!==v%q).length));
    get('pass').textContent=wins+'/'+den;
    get('cost').textContent=cost+'/'+den;
    get('known').textContent=known+'/'+den;
    const low=solve([...free,...charged]).wins, high=solve([...charged,...free]).wins;
    get('range').textContent=!paid.size
      ? 'Every answer is free. The demon can choose a winning address in any order.'
      : low===high
      ? 'Every order lets the demon win on '+high+' of '+den+' inputs without edits.'
      : 'Without edits the demon can win on '+low+' of '+den+' inputs with free choices first, or '+high+' of '+den+' with free choices last.';
  }

  function preset(el){
    const [order,charged]=el.dataset.chExample.split('-');
    menu.value=order;
    paid.clear();
    for(const q of charged) paid.add(Number(q));
    show();
  }
  examples.forEach(el=>el.addEventListener('click',()=>preset(el)));
  buttons.forEach((el,j)=>el.addEventListener('click',()=>{
    const q=Number(menu.value[j]);
    if(paid.has(q)) paid.delete(q);
    else paid.add(q);
    show();
  }));
  menu.addEventListener('change',show);
  preset(examples[0]);
  lab.hidden=false;
})();
