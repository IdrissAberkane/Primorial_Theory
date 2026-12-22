(()=>{
  const el=k=>document.getElementById('wd-'+k);
  const panel=document.getElementById('width-lab');
  if(!panel)return;
  const wheel=el('wheel'), length=el('m');
  const label=m=>(m?m:'')+'½';
  let W=0, prefix;
  function show(){
    const m=Number(length.value);
    if(W!==Number(wheel.value)){
      W=Number(wheel.value);
      const primes=W===210?[2,3,5,7]:[2,3,5,7,11,13];
      prefix=new Int32Array(W+513);
      for(let i=0;i<W+512;i++)prefix[i+1]=prefix[i]+Number(primes.every(p=>i%p));
    }
    const hist=new Int32Array(m+2);
    for(let i=0;i<W;i++){
      hist[prefix[i+m]-prefix[i]]++;
      hist[prefix[i+m+1]-prefix[i]]++;
    }
    const count=2*W, total=(2*m+1)*prefix[W];
    let left=0, right=m+1, num=0, lower=0, mass=0;
    while(!hist[left])left++;
    while(!hist[right])right--;
    el('length').textContent=label(m);
    length.setAttribute('aria-valuetext',label(m)+' sites');
    for(const button of panel.querySelectorAll('button[data-wd]')){
      button.setAttribute('aria-pressed',String(Number(button.dataset.wd)===m));
    }
    const rows=document.createDocumentFragment();
    for(let i=left;i<=right;i++){
      const n=hist[i];
      num+=n*(i*lower-mass);
      lower+=n;
      mass+=i*n;
      const row=document.createElement('div'), head=document.createElement('b');
      head.textContent=i;
      row.appendChild(head);
      for(const [votes,all] of [[n,count],[n*i,total]]){
        const pct=100*votes/all, cell=document.createElement('span');
        cell.textContent=pct>0&&pct<.01?'<0.01%':pct.toFixed(2)+'%';
        cell.title=votes.toLocaleString('en-US')+' / '+all.toLocaleString('en-US');
        cell.setAttribute('aria-label',cell.title);
        cell.style.setProperty('--share',pct+'%');
        row.appendChild(cell);
      }
      rows.appendChild(row);
    }
    el('bars').replaceChildren(rows);
    el('endpoints').textContent=left+' to '+right;
    el('width').textContent=right-left;
    el('swap').textContent=(100*num/(count*total)).toFixed(3)+'%';
    el('note').textContent='Across '+count.toLocaleString('en-US')+' windows of '+m+' or '+(m+1)+
      ' sites, the units cast '+total.toLocaleString('en-US')+' votes. '+
      (left===0?hist[0].toLocaleString('en-US')+' windows receive none.':'Every window receives at least one vote.');
  }
  for(const button of panel.querySelectorAll('button[data-wd]')){
    button.addEventListener('click',()=>{length.value=button.dataset.wd;show()});
  }
  wheel.addEventListener('change',show);
  length.addEventListener('input',show);
  show();
  panel.hidden=false;
})();
