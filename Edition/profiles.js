(() => {
  'use strict';
  const lab=document.getElementById('profiles-lab');
  if (!lab) return;
  const get=id=>document.getElementById('pv-'+id);
  function fraction(a,b){
    let x=a,y=b;
    while(y) [x,y]=[y,x%y];
    return x===b?String(a/x):a/x+'/'+(b/x);
  }
  function show(){
    const [n,p,m,h,x]=['sample','wheel','label','h','x'].map(id=>Number(get(id).value));
    const a=n===210?0:x;
    get('origin').hidden=n===210;
    get('first').value=String(a);
    get('length').value=String(h);
    const primes=[2,3,5,7].filter(q=>q<=p);
    const passes=t=>primes.every(q=>(t*t-1)%q!==0);
    const items=[];
    let c=0;
    for(let i=0;i<h;i++) c+=Number(passes(a+i));
    for(let t=a;t<a+n;t++){
      const left=passes(t);
      const next=c+Number(passes(t+h))-Number(left);
      items.push({t,left,c,next});
      c=next;
    }
    function total(rows,mod){
      const net=new Map();
      for(const row of rows){
        const key=row.t%mod+' '+Math.max(row.c,row.next);
        net.set(key,(net.get(key)||0)+row.c-row.next);
      }
      return fraction(Array.from(net.values()).reduce((s,u)=>s+Math.abs(u),0),rows.length);
    }
    const six=items.filter(row=>row.t%6===0);
    get('hidden').textContent=total(items,1);
    get('kept').textContent=total(items,m);
    get('six').textContent=total(six,1);
    const drops=items.filter(row=>row.c>row.next).length;
    const rises=items.filter(row=>row.c<row.next).length;
    const survived=six.filter(row=>row.left).length;
    get('message').textContent='Centres '+a+' to '+(a+n-1)+' give '+drops+' down, '+rises+' up and '+(n-drops-rises)+' tied. '+
      'Among the '+six.length+' multiples of six, '+survived+' pass. '+
      (h%6?'The far endpoint always fails on these launches. Every fall counts one pass.':
            'Both endpoints can pass on this wheel. The conditional defect alone can miss survivors.');
    const dest=get('pairs');
    dest.replaceChildren();
    for(const row of six){
      const tile=document.createElement('span');
      tile.className=row.c>row.next?'pv-drop':row.c<row.next?'pv-rise':'pv-tie';
      const counts=document.createElement('b');
      counts.textContent='('+row.c+', '+row.next+')';
      tile.append(''+row.t,counts);
      dest.append(tile);
    }
  }
  lab.querySelectorAll('input,select').forEach(el=>el.addEventListener('input',show));
  lab.querySelectorAll('[data-pv]').forEach(el=>el.addEventListener('click',()=>{
    const preset=el.dataset.pv.split(',');
    ['sample','wheel','label','h'].forEach((id,i)=>get(id).value=preset[i]);
    get('x').value='73';
    show();
  }));
  show();
  lab.hidden=false;
})();
