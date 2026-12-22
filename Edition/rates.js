(()=>{
  const get=id=>document.getElementById('rates-'+id), lab=get('lab');
  if(!lab)return;
  const clocks=[3,7,31,127,2047], period=clocks.reduce((x,y)=>x*y);
  function best(length,num,den){
    const row=Array.from({length},(_,i)=>i);
    let opt;
    // On eight sites each of the three large clocks can hit at most once.
    // For any number of extra strikes the largest available clocks cost least.
    for(let a=-1;a<3;a++)for(let b=-1;b<7;b++){
      const spare=row.filter(i=>i%3!==a&&i%7!==b);
      for(let k=0;k<=Math.min(3,spare.length);k++){
        const marks=[a,b,-1,-1,-1];
        for(let i=0;i<k;i++)marks[4-i]=spare[i];
        const good=clocks.reduce((v,m,i)=>v*(m-(marks[i]>=0)),1);
        if(good*den<num*period)continue;
        const left=spare.slice(k), used=k+(a>=0)+(b>=0);
        if(!opt||left.length<opt.left.length||(left.length===opt.left.length&&
            (used<opt.used||(used===opt.used&&good>opt.good))))
          opt={marks,good,used,left,row};
      }
    }
    return opt;
  }
  function show(){
    const L=Number(get('sites').value), [n,d]=get('floor').value.split('/').map(Number);
    const {marks,good,left,row}=best(L,n,d);
    let gap=7;
    while(gap&&best(gap,n,d).left.length)gap--;
    get('void').textContent=String(gap);
    get('left').textContent=String(left.length);
    get('share').textContent=(100*good/period).toFixed(2)+'%';
    const grid=get('grid');
    grid.style.setProperty('--count',L);
    grid.replaceChildren();
    function cell(t,kind=''){
      const c=document.createElement('span');
      c.textContent=t;c.className=kind;grid.append(c);
    }
    cell('Site','name');row.forEach(i=>cell(i,'name'));
    const used=[];
    clocks.forEach((m,k)=>{
      cell(m,'name');
      if(marks[k]>=0)used.push(marks[k]+' mod '+m);
      for(const i of row)i%m===marks[k]?cell('●','strike'):cell('·');
    });
    cell('Left','name');for(const i of row)left.includes(i)?cell('○','kept'):cell('–');
    get('explain').textContent=(used.length?'Forbid '+used.join(', '):'Use no prohibitions')+
       '. '+(left.length?'Sites left in the row are '+left.join(', ')+'.':'Every site is struck.')+
       ' Expected survivors at a uniform start ≈ '+(L*good/period).toFixed(3)+'.';
  }
  lab.addEventListener('change',show);
  show();lab.hidden=false;
})();
