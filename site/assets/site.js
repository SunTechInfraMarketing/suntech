{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const ROOT=document.body.dataset.root||'';
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- mobile nav ---------- */
const mb=$('[data-mnav]'), mn=$('#mnav');
if(mb&&mn){mb.addEventListener('click',()=>{const o=mn.classList.toggle('is-open');mb.setAttribute('aria-expanded',o);});}

/* ---------- mega menus ---------- */
const megaBtns=$$('[data-mega]');
const closeAll=except=>megaBtns.forEach(b=>{if(b!==except){b.setAttribute('aria-expanded','false');$('#'+b.getAttribute('aria-controls')).classList.remove('is-open');}});
megaBtns.forEach(b=>{
  const panel=$('#'+b.getAttribute('aria-controls')), li=b.closest('.nav__item'); let t;
  const open=()=>{closeAll(b);b.setAttribute('aria-expanded','true');panel.classList.add('is-open');};
  const close=()=>{b.setAttribute('aria-expanded','false');panel.classList.remove('is-open');};
  b.addEventListener('click',()=>b.getAttribute('aria-expanded')==='true'?close():open());
  li.addEventListener('mouseenter',()=>{clearTimeout(t);t=setTimeout(open,120);});
  li.addEventListener('mouseleave',()=>{clearTimeout(t);t=setTimeout(close,180);});
  li.addEventListener('keydown',e=>{if(e.key==='Escape'){close();b.focus();}});
});
document.addEventListener('click',e=>{if(!e.target.closest('.nav__item'))closeAll();});

/* ---------- hero carousel ---------- */
const car=$('[data-carousel]');
if(car){
  const sl=$$('.slide',car), dots=$$('.dots button',car); let i=0, timer=null, paused=RM;
  const pb=$('[data-pause]',car);
  const show=n=>{i=(n+sl.length)%sl.length;sl.forEach((s,k)=>{s.classList.toggle('is-on',k===i);s.setAttribute('aria-hidden',k===i?'false':'true');$$('a',s).forEach(a=>a.tabIndex=k===i?0:-1);});dots.forEach((d,k)=>d.setAttribute('aria-current',k===i?'true':'false'));};
  const play=()=>{clearInterval(timer);if(!paused)timer=setInterval(()=>show(i+1),7000);};
  $('[data-prev]',car).addEventListener('click',()=>{show(i-1);play();});
  $('[data-next]',car).addEventListener('click',()=>{show(i+1);play();});
  dots.forEach((d,k)=>d.addEventListener('click',()=>{show(k);play();}));
  pb.addEventListener('click',()=>{paused=!paused;pb.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow');pb.innerHTML=paused?'<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 2l9 5-9 5z" fill="currentColor"/></svg>':'<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 2h3v10H3zM8 2h3v10H8z" fill="currentColor"/></svg>';play();});
  car.addEventListener('mouseenter',()=>clearInterval(timer));car.addEventListener('mouseleave',play);
  car.addEventListener('focusin',()=>clearInterval(timer));
  show(0);play();
}

/* ---------- horizontal tracks ---------- */
$$('[data-track-prev],[data-track-next]').forEach(b=>b.addEventListener('click',()=>{
  const t=$('#'+(b.dataset.trackPrev||b.dataset.trackNext)); const w=t.firstElementChild?t.firstElementChild.getBoundingClientRect().width+20:300;
  t.scrollBy({left:(b.dataset.trackPrev?-w:w),behavior:RM?'auto':'smooth'});}));

/* ---------- counters ---------- */
const cs=$$('[data-count]');
if(cs.length&&'IntersectionObserver' in window&&!RM){
  const fmt=n=>n.toLocaleString('en-IN');
  cs.forEach(c=>c.textContent='0'+c.dataset.suffix);
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;io.unobserve(e.target);const el=e.target,end=+el.dataset.count,t0=performance.now(),d=1400;
    const step=t=>{const k=Math.min(1,(t-t0)/d),v=Math.round(end*(1-Math.pow(1-k,3)));el.textContent=fmt(v)+el.dataset.suffix;if(k<1)requestAnimationFrame(step);};requestAnimationFrame(step);}),{threshold:.4});
  cs.forEach(c=>io.observe(c));
} else cs.forEach(c=>c.textContent=(+c.dataset.count).toLocaleString('en-IN')+c.dataset.suffix);

/* ---------- project filters ---------- */
const reg=$('[data-register]');
if(reg){
  const fs=$$('[data-filter]'), rows=$$('tr[data-ref]',reg), cards=$$('[data-cases] .card'), dots=$$('[data-dots] circle'), out=$('[data-count-out]');
  const match=el=>fs.every(f=>{const v=f.value.trim();if(!v)return true;const k=f.dataset.filter;return k==='q'?el.dataset.text.includes(v.toLowerCase()):el.dataset[k]===v;});
  const run=()=>{let n=0;const on=new Set();rows.forEach(r=>{const m=match(r);r.hidden=!m;if(m){n++;on.add(r.dataset.ref);}});
    let c=0;cards.forEach(k=>{const m=match(k);k.hidden=!m;if(m)c++;});$('[data-cases-empty]').hidden=c>0;
    dots.forEach(d=>d.classList.toggle('off',!on.has(d.dataset.ref)));
    out.textContent=`${n} project${n===1?'':'s'} in the register · ${c} case stud${c===1?'y':'ies'}`;};
  fs.forEach(f=>f.addEventListener(f.tagName==='INPUT'?'input':'change',run));
  $('[data-clear]').addEventListener('click',()=>{fs.forEach(f=>f.value='');run();});
  rows.forEach(r=>{const d=dots.find(x=>x.dataset.ref===r.dataset.ref);if(!d)return;r.addEventListener('mouseenter',()=>d.classList.add('on'));r.addEventListener('mouseleave',()=>d.classList.remove('on'));});
  const h=location.hash.replace('#','');
  if(h.startsWith('sector-')){const s=$('#f-sector'),w=h.slice(7);const o=[...s.options].find(o=>o.value.toLowerCase().startsWith(w));if(o)s.value=o.value;}
  run();
}

/* ---------- equipment catalogue ---------- */
const grid=$('[data-eqgrid]');
if(grid){
  const items=$$('.eq',grid), order=items.slice(), tabs=$$('[data-tab]'), q=$('#eq-q'), cap=$('#eq-cap'), sort=$('#eq-sort'), cnt=$('[data-eq-count]');
  let cat='';
  const fillCap=()=>{cap.innerHTML='';if(!cat){cap.disabled=true;cap.add(new Option('Choose a category first',''));return;}
    const pairs=[...new Set(items.filter(i=>i.dataset.cat===cat&&i.dataset.cap).map(i=>i.dataset.unit+'|'+i.dataset.cap))].map(s=>s.split('|')).sort((a,b)=>a[0].localeCompare(b[0])||a[1]-b[1]);
    if(!pairs.length){cap.disabled=true;cap.add(new Option('No capacity data',''));return;}
    cap.disabled=false;cap.add(new Option('Any',''));pairs.forEach(([u,v])=>cap.add(new Option(`${v} ${u} or more`,u+'|'+v)));};
  const run=()=>{const s=q.value.trim().toLowerCase(), [cu,cv]=(cap.value||'|').split('|'), mn=+cv||0;let n=0;
    items.forEach(i=>{const m=(!cat||i.dataset.cat===cat)&&(!s||i.dataset.name.includes(s))&&(!mn||(i.dataset.unit===cu&&+i.dataset.cap>=mn));i.hidden=!m;if(m)n++;});
    const arr=order.slice();if(sort.value==='name')arr.sort((a,b)=>a.dataset.title.localeCompare(b.dataset.title));
    if(sort.value.startsWith('cap'))arr.sort((a,b)=>((+b.dataset.cap||-1)-(+a.dataset.cap||-1))*(sort.value==='cap-asc'?-1:1));
    arr.forEach(a=>grid.appendChild(a));cnt.textContent=`${n} item${n===1?'':'s'}`;$('[data-eq-empty]').hidden=n>0;};
  const pick=t=>{tabs.forEach(x=>x.setAttribute('aria-selected',x===t?'true':'false'));cat=t.dataset.tab;fillCap();run();};
  tabs.forEach((t,k)=>{t.addEventListener('click',()=>pick(t));t.addEventListener('keydown',e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;const n=tabs[(k+d+tabs.length)%tabs.length];n.focus();pick(n);});});
  q.addEventListener('input',run);cap.addEventListener('change',run);sort.addEventListener('change',run);
  $('[data-eq-clear]').addEventListener('click',()=>{q.value='';sort.value='';pick(tabs[0]);});
  const h=location.hash.replace('#','');const ht=h&&tabs.find(t=>t.id===h);ht?pick(ht):run();
  // compare
  const tray=$('[data-tray]'), list=$('[data-tray-list]'), dlg=$('[data-cmp-dlg]');
  const sel=()=>items.filter(i=>$('[data-compare]',i).checked);
  const upd=()=>{const s=sel();tray.classList.toggle('is-on',s.length>0);list.innerHTML='';s.forEach(i=>{const c=document.createElement('span');c.className='chip';c.textContent=i.dataset.title;const x=document.createElement('button');x.type='button';x.setAttribute('aria-label','Remove '+i.dataset.title);x.textContent='✕';x.onclick=()=>{$('[data-compare]',i).checked=false;upd();};c.appendChild(x);list.appendChild(c);});
    items.forEach(i=>{const cb=$('[data-compare]',i);cb.disabled=!cb.checked&&s.length>=3;});};
  items.forEach(i=>$('[data-compare]',i).addEventListener('change',upd));
  $('[data-cmp-clear]').addEventListener('click',()=>{items.forEach(i=>$('[data-compare]',i).checked=false);upd();});
  $('[data-cmp-open]').addEventListener('click',()=>{const s=sel();if(s.length<2){alertMsg('Choose at least two machines to compare.');return;}
    const rows=[['Type','type'],['Category','cat'],['Capacity',null],['Owned','owned']];
    const t=document.createElement('table');t.className='cmpt';
    t.innerHTML='<thead><tr><th scope="col"></th>'+s.map(i=>`<th scope="col">${esc(i.dataset.title)}</th>`).join('')+'</tr></thead><tbody>'+
      rows.map(([l,k])=>`<tr><th scope="row">${l}</th>`+s.map(i=>`<td>${esc(k?(i.dataset[k]||'–'):(i.dataset.cap?`${i.dataset.cap} ${i.dataset.unit}`:'To confirm'))}</td>`).join('')+'</tr>').join('')+
      '<tr><th scope="row"></th>'+s.map(i=>`<td><a href="${i.dataset.href}">View details</a></td>`).join('')+'</tr></tbody>';
    const b=$('[data-cmp-body]');b.innerHTML='';b.appendChild(t);dlg.showModal();});
  $('[data-cmp-close]').addEventListener('click',()=>dlg.close());
  const alertMsg=m=>{cnt.textContent=m;};
}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}

/* ---------- equipment detail: gallery + model selector ---------- */
const cfg=$('[data-cfg]');
if(cfg){
  const stage=$('[data-stage] img',cfg), th=$$('[data-thumbs] button',cfg); let gi=0;
  const go=n=>{if(!th.length)return;gi=(n+th.length)%th.length;stage.src=th[gi].dataset.img;th.forEach((b,k)=>b.setAttribute('aria-current',k===gi?'true':'false'));const c=$('[data-g-count]',cfg);if(c)c.textContent=`${gi+1} / ${th.length}`;};
  th.forEach((b,k)=>b.addEventListener('click',()=>go(k)));
  const gp=$('[data-g-prev]',cfg),gn=$('[data-g-next]',cfg);if(gp){gp.onclick=()=>go(gi-1);gn.onclick=()=>go(gi+1);}
  $('[data-stage]',cfg).addEventListener('keydown',e=>{if(e.key==='ArrowLeft')go(gi-1);if(e.key==='ArrowRight')go(gi+1);});
  const vs=$$('.variant',cfg), capOut=$('[data-cap-out]',cfg), sm=$('[data-sticky-model]'), eqSel=$('#equipment');
  const choose=v=>{vs.forEach(x=>x.setAttribute('aria-pressed',x===v?'true':'false'));if(capOut)capOut.textContent=v.dataset.cap||'–';if(sm)sm.textContent=v.dataset.model;
    if(eqSel){const o=[...eqSel.options].find(o=>o.value===v.dataset.model||o.text===v.dataset.model);if(o)eqSel.value=o.value;}};
  vs.forEach(v=>v.addEventListener('click',()=>choose(v)));
  const h=decodeURIComponent(location.hash.replace('#',''));const hv=h&&vs.find(v=>v.id===h);if(hv)choose(hv);else if(vs[0])choose(vs[0]);
}

/* ---------- forms ---------- */
const MSG={name:'Enter your name.',company:'Enter your company name.',phone:'Enter a phone number we can call.',email:'Enter an email address like name@company.com.',service:'Choose the service you need.',
  equipment:'Choose the equipment you need.',quantity:'Enter how many machines you need.',location:'Enter the site location, for example the city.',start:'Choose a start date.',topic:'Choose a topic.',message:'Write a short message.'};
$$('[data-form]').forEach(f=>{
  const req=$$('[required]',f);
  const check=el=>{const e=$('#'+el.id+'-err',f);const ok=el.checkValidity()&&el.value.trim()!=='';el.setAttribute('aria-invalid',ok?'false':'true');
    if(ok){e.hidden=true;el.removeAttribute('aria-describedby');}else{e.textContent=MSG[el.id]||'Fill in this field.';e.hidden=false;el.setAttribute('aria-describedby',e.id);}return ok;};
  req.forEach(el=>el.addEventListener('blur',()=>{if(el.hasAttribute('aria-invalid'))check(el);}));
  f.addEventListener('submit',ev=>{ev.preventDefault();let first=null;req.forEach(el=>{if(!check(el)&&!first)first=el;});if(first){first.focus();return;}
    const s=$('.status',f), b=$('button[type=submit]',f), label=b.textContent;
    if(!f.dataset.endpoint){ s.textContent=f.dataset.done+' (Preview: this form is not connected yet.)';s.hidden=false;b.textContent='Sent';b.disabled=true;return; }
    // config/settings.json -> forms.endpoint is set: send the fields (multipart, so file uploads work)
    b.disabled=true; b.textContent='Sending…'; s.hidden=true;
    fetch(f.dataset.endpoint,{method:'POST',body:new FormData(f),headers:{'Accept':'application/json'}})
      .then(r=>{ if(!r.ok) throw new Error(r.status); s.textContent=f.dataset.done; s.hidden=false; b.textContent='Sent'; f.reset(); })
      .catch(()=>{ s.textContent='This could not be sent. Check your connection and try again, or email '+(f.dataset.fallback||'us')+'.'; s.hidden=false; b.disabled=false; b.textContent=label; });
  });
});

/* ---------- news + document tabs ---------- */
const ntabs=$$('[data-ntab]');
ntabs.forEach(t=>t.addEventListener('click',()=>{ntabs.forEach(x=>x.setAttribute('aria-selected',x===t?'true':'false'));$$('[data-news] article').forEach(a=>a.hidden=!!t.dataset.ntab&&a.dataset.type!==t.dataset.ntab);}));
const ftabs=$$('[data-fy]').filter(e=>e.classList.contains('tab'));
ftabs.forEach(t=>t.addEventListener('click',()=>{ftabs.forEach(x=>x.setAttribute('aria-selected',x===t?'true':'false'));$$('[data-docs] .doc').forEach(a=>a.hidden=!!t.dataset.fy&&a.dataset.fy!==t.dataset.fy);}));

/* ---------- site search ---------- */
const sf=$('[data-search]');
if(sf&&window.SEARCH){
  const inp=$('#sq'), out=$('[data-s-results]'), cnt=$('[data-s-count]');
  const run=()=>{const q=inp.value.trim().toLowerCase();out.innerHTML='';if(!q){cnt.textContent='';return;}
    const terms=q.split(/\s+/);const hits=window.SEARCH.map(r=>{const h=(r.t+' '+r.d).toLowerCase();let s=0;terms.forEach(t=>{if(r.t.toLowerCase().includes(t))s+=3;else if(h.includes(t))s+=1;else s-=10;});return [s,r];}).filter(x=>x[0]>0).sort((a,b)=>b[0]-a[0]).slice(0,40);
    cnt.textContent=hits.length?`${hits.length} result${hits.length===1?'':'s'}`:'No results. Try a shorter word, or browse the sitemap.';
    hits.forEach(([,r])=>{const li=document.createElement('li');const a=document.createElement('a');a.href=/^https?:/.test(r.u)?r.u:ROOT+r.u;a.textContent=r.t;const p=document.createElement('p');p.textContent=r.d;li.append(a,p);out.appendChild(li);});};
  sf.addEventListener('submit',e=>{e.preventDefault();run();});inp.addEventListener('input',run);
  try{const q=new URLSearchParams(location.search).get('q');if(q){inp.value=q;run();}}catch(e){}
}
}

/* ---------- copy link ---------- */
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{const u=b.dataset.copy;const done=()=>{const t=b.textContent;b.textContent='Link copied';setTimeout(()=>b.textContent=t,1800);};if(navigator.clipboard)navigator.clipboard.writeText(u).then(done,done);else done();}));
/* ---------- testimonial rotator (home) ---------- */
document.querySelectorAll('[data-qrot]').forEach(root=>{
  const items=[...root.querySelectorAll('.qrot__item')], dots=[...root.querySelectorAll('[data-qi]')];
  const DUR=7000, RM=matchMedia('(prefers-reduced-motion: reduce)');
  let i=0, timer=null, held=false;
  root.style.setProperty('--qrot-dur', DUR+'ms');
  const show=k=>{ i=(k+items.length)%items.length;
    items.forEach((el,n)=>{el.classList.toggle('is-on',n===i); el.toggleAttribute('aria-hidden',n!==i);});
    dots.forEach((d,n)=>{ if(n===i){d.removeAttribute('aria-current'); void d.offsetWidth; d.setAttribute('aria-current','true');} else d.removeAttribute('aria-current'); }); };
  const stop=()=>{clearTimeout(timer); timer=null;};
  const play=()=>{stop(); if(RM.matches||held||items.length<2) return; timer=setTimeout(()=>{show(i+1); play();},DUR);};
  const hold=on=>{held=on; root.classList.toggle('is-held',on); if(on) stop(); else {show(i); play();}};
  dots.forEach((d,n)=>d.addEventListener('click',()=>{show(n); play();}));
  root.addEventListener('mouseenter',()=>hold(true)); root.addEventListener('mouseleave',()=>hold(false));
  root.addEventListener('focusin',()=>hold(true)); root.addEventListener('focusout',e=>{ if(!root.contains(e.relatedTarget)) hold(false); });
  document.addEventListener('visibilitychange',()=>document.hidden?stop():play());
  // start only once the block is on screen, so the first quote gets its full time
  const io=new IntersectionObserver(es=>{ if(es[0].isIntersecting){ show(0); play(); io.disconnect(); } },{threshold:.4});
  io.observe(root);
});

/* ---------- interactive project map ---------- */
document.querySelectorAll('[data-pmap]').forEach(root=>{
  const data=JSON.parse(root.querySelector('.pmap__data').textContent);
  const stage=root.querySelector('.pmap__stage'), tip=root.querySelector('.pmap__tip'), pop=root.querySelector('.pmap__pop');
  const marks=[...root.querySelectorAll('.mk')]; const active=new Set(['In progress','Completed']);
  const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const ids=m=>m.dataset.ids.split(',').filter(i=>data[i]&&active.has(data[i].st==='In progress'?'In progress':'Completed'));
  const chip=st=>`<span class="pchip pchip--${st==='In progress'?'ong':'com'}">${esc(st)}</span>`;
  const place=(el,box)=>{const s=stage.getBoundingClientRect(),c=el.getBoundingClientRect();
    let x=c.left-s.left+c.width/2, y=c.top-s.top; box.style.left=Math.max(8,Math.min(x-box.offsetWidth/2,s.width-box.offsetWidth-8))+'px';
    box.style.top=(y-box.offsetHeight-10<0? y+c.height+10 : y-box.offsetHeight-10)+'px';};
  let lastCluster=null;
  const closePop=(refocus)=>{if(pop.hidden)return;pop.hidden=true;if(refocus&&lastCluster)lastCluster.focus();lastCluster=null;};
  const showTip=m=>{if(m.classList.contains('mk--cl')){const v=ids(m);tip.innerHTML=`<b>${v.length} projects</b><span>${esc(data[v[0]].pl)} and nearby</span><em>Select to see the list</em>`;}
    else{const d=data[m.dataset.ids];tip.innerHTML=`<b>${esc(d.n)}</b><span>${esc(d.pl)}</span>${chip(d.st)}<em>${d.cs?'Open the case study':'Open in the project register'}</em>`;}
    tip.hidden=false;place(m.querySelector('circle'),tip);};
  const hideTip=()=>{tip.hidden=true;};
  marks.forEach(m=>{
    m.addEventListener('mouseenter',()=>showTip(m));m.addEventListener('mouseleave',hideTip);
    m.addEventListener('focus',()=>showTip(m));m.addEventListener('blur',hideTip);
    if(m.classList.contains('mk--cl')) m.addEventListener('click',e=>{e.preventDefault();hideTip();
      const v=ids(m);lastCluster=m;
      pop.innerHTML=`<div class="pmap__pophd"><b>${v.length} projects here</b><button type="button" aria-label="Close list">×</button></div><ul>`+
        v.map(i=>{const d=data[i];return `<li><a href="${d.h}">${esc(d.n)}</a><span>${esc(d.pl)} ${chip(d.st)}${d.cs?' <i class="pcase">Case study</i>':''}</span></li>`}).join('')+'</ul>';
      pop.hidden=false;place(m.querySelector('circle'),pop);pop.querySelector('button').onclick=()=>closePop(true);
      const f=pop.querySelector('a');f&&f.focus();});
  });
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){closePop(true);hideTip();}});
  document.addEventListener('click',e=>{if(!pop.hidden&&!pop.contains(e.target)&&!e.target.closest('.mk--cl'))closePop(false);});
  const allMarks=[...root.querySelectorAll('.mk,.mkc')];
  root.querySelectorAll('button[data-st]').forEach(b=>b.addEventListener('click',()=>{
    const st=b.dataset.st,on=b.getAttribute('aria-pressed')!=='true';
    root.querySelectorAll(`button[data-st="${st}"]`).forEach(x=>x.setAttribute('aria-pressed',on));on?active.add(st):active.delete(st);closePop(false);
    allMarks.forEach(m=>{const v=ids(m);m.style.display=v.length?'':'none';
      if(m.classList.contains('mk--cl')){const t=m.querySelector('text');if(t)t.textContent=v.length;}});
    root.dispatchEvent(new CustomEvent('pmap:filter'));
  }));

  /* ---- phone view (9:16 card): tap a circle to zoom, tap a dot to preview, button opens the page ---- */
  const mq=matchMedia('(max-width:719px)'), svg=stage.querySelector('svg'), sheet=root.querySelector('.pmap__sheetin'), reset=root.querySelector('.pmap__reset');
  if(!svg||!sheet)return;
  const home=sheet.innerHTML, W=640, H=W*16/9, TOP=.10, MID=.42, FULL=[0,-TOP*H,W,H];
  const fine=[...root.querySelectorAll('.mk')];
  fine.forEach(m=>{const c=m.querySelector('circle');m._r=+c.getAttribute('r');
    const h=document.createElementNS('http://www.w3.org/2000/svg','circle');h.setAttribute('class','hit');h.setAttribute('cx',c.getAttribute('cx'));h.setAttribute('cy',c.getAttribute('cy'));m.insertBefore(h,c);});
  let vb=FULL.slice(), anim=0, zoomed=false;
  const setVB=v=>{vb=v;svg.setAttribute('viewBox',v.map(n=>n.toFixed(1)).join(' '));
    const ppu=svg.getBoundingClientRect().width/v[2]||1;
    fine.forEach(m=>{const cl=m.classList.contains('mk--cl'),c=m.querySelector('circle:not(.hit)'),h=m.querySelector('.hit');
      const n=cl?+(m.querySelector('text')||{}).textContent||2:1;
      c.setAttribute('r',(cl?Math.min(13+2*Math.sqrt(n-1),22):(m._r>6?9:7))/ppu);h.setAttribute('r',22/ppu);
      const t=m.querySelector('text');if(t){t.setAttribute('y',+c.getAttribute('cy')+4.5/ppu);t.style.fontSize=(12/ppu)+'px';}});};
  const goVB=(to,ms=450)=>{cancelAnimationFrame(anim);const from=vb.slice(),t0=performance.now();
    if(matchMedia('(prefers-reduced-motion: reduce)').matches)ms=0;
    const step=t=>{const k=ms?Math.min(1,(t-t0)/ms):1,e=1-Math.pow(1-k,3);setVB(from.map((f,i)=>f+(to[i]-f)*e));if(k<1)anim=requestAnimationFrame(step);};
    anim=requestAnimationFrame(step);};
  const pts=m=>m.dataset.ids.split(',').map(i=>{const el=root.querySelector(`.mk[data-ids~="${i}"],.mk[data-ids^="${i},"],.mk[data-ids$=",${i}"],.mk[data-ids*=",${i},"]`);const c=el&&el.querySelector('circle:not(.hit)');return c?[+c.getAttribute('cx'),+c.getAttribute('cy')]:null}).filter(Boolean);
  const zoomTo=m=>{const p=pts(m);if(!p.length)return;const xs=p.map(q=>q[0]),ys=p.map(q=>q[1]);
    const bw=Math.max(...xs)-Math.min(...xs),bh=Math.max(...ys)-Math.min(...ys),cx=(Math.max(...xs)+Math.min(...xs))/2,cy=(Math.max(...ys)+Math.min(...ys))/2;
    const w=Math.min(W,Math.max(150,bw/.7,bh/.55*9/16));const h=w*16/9;
    zoomed=true;root.classList.add('is-zoomed');reset.hidden=false;goVB([cx-w/2,cy-MID*h,w,h]);};
  const unzoom=()=>{zoomed=false;root.classList.remove('is-zoomed');reset.hidden=true;goVB(FULL);clearSel();sheet.innerHTML=home;};
  const clearSel=()=>root.querySelectorAll('.is-sel').forEach(x=>x.classList.remove('is-sel'));
  const card=i=>{const d=data[i];return `<div class="pmap__card"><b class="pmap__nm">${esc(d.n)}</b><span class="pmap__meta">${esc(d.pl)} ${chip(d.st)}${d.cs?' <i class="pcase">Case study</i>':''}</span>
    <span class="pmap__sec">${esc(d.sec||'')}</span><a class="btn btn--primary btn--sm" href="${d.h}">${d.cs?'Open the case study':'Open in the project register'}</a></div>`;};
  const list=v=>`<div class="pmap__listhd"><b>${v.length} projects here</b></div><ul class="pmap__list">`+v.map(i=>{const d=data[i];
    return `<li><a href="${d.h}"><b>${esc(d.n)}</b><span>${esc(d.pl)} ${chip(d.st)}${d.cs?' <i class="pcase">Case study</i>':''}</span></a></li>`}).join('')+'</ul>';
  root.addEventListener('click',e=>{if(!mq.matches)return;const m=e.target.closest('.mk,.mkc');if(!m)return;
    e.preventDefault();e.stopPropagation();hideTip();closePop(false);clearSel();
    const v=ids(m);if(!v.length)return;
    if(m.classList.contains('mkc')){ if(v.length===1){m.classList.add('is-sel');sheet.innerHTML=card(v[0]);} else {zoomTo(m);sheet.innerHTML=list(v);} return;}
    m.classList.add('is-sel');sheet.innerHTML=v.length===1?card(v[0]):list(v);},true);
  ['mouseenter','focus'].forEach(t=>root.addEventListener(t,()=>{if(mq.matches)hideTip();},true));
  reset.addEventListener('click',unzoom);
  root.addEventListener('pmap:filter',()=>{if(mq.matches){clearSel();if(!zoomed)sheet.innerHTML=home;}});
  const mode=()=>{if(mq.matches){setVB(zoomed?vb:FULL);}else{cancelAnimationFrame(anim);zoomed=false;root.classList.remove('is-zoomed');reset.hidden=true;svg.setAttribute('viewBox','0 0 640 720');
    fine.forEach(m=>{const c=m.querySelector('circle:not(.hit)');c.setAttribute('r',m.classList.contains('mk--cl')?c.dataset.r0||c.getAttribute('r'):m._r);const t=m.querySelector('text');if(t){t.style.fontSize='';t.setAttribute('y',+c.getAttribute('cy')+4);} m.querySelector('.hit').setAttribute('r',0);});sheet.innerHTML=home;}};
  fine.forEach(m=>{const c=m.querySelector('circle:not(.hit)');c.dataset.r0=c.getAttribute('r');});
  mq.addEventListener('change',mode);addEventListener('resize',()=>{if(mq.matches)setVB(vb);});mode();
});
/* ---------- immersive home hero: slides follow scroll ---------- */
(()=>{const sh=document.querySelector('[data-shero]'); if(!sh) return;
 const body=document.body, imgs=[...sh.querySelectorAll('.shero__img')], slides=[...sh.querySelectorAll('.shero__slide')], steps=[...sh.querySelectorAll('[data-go]')];
 const n=slides.length, RMq=matchMedia('(prefers-reduced-motion: reduce)'); let cur=0, tick=false;
 const set=i=>{ if(i===cur) return; cur=i;
  imgs.forEach((m,k)=>m.classList.toggle('is-on',k===i));
  slides.forEach((s,k)=>{const on=k===i; s.classList.toggle('is-on',on); on?s.removeAttribute('inert'):s.setAttribute('inert','');});
  steps.forEach((b,k)=>{k===i?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'); b.classList.toggle('is-past',k<i);});
  sh.dispatchEvent(new CustomEvent('shero:slide',{detail:i})); };
 const run=()=>{tick=false; const r=sh.getBoundingClientRect(), vh=innerHeight, span=Math.max(1,r.height-vh);
  const p=Math.min(1,Math.max(0,-r.top/span)); const f=p*n; const i=Math.min(n-1,Math.floor(f)); set(i);
  sh.style.setProperty('--sp',Math.min(1,f-i).toFixed(3)); sh.classList.toggle('is-moved',p>.03); if(!RMq.matches){ const local=Math.min(1,f-i); imgs[i].style.setProperty('--z',(1.12-0.08*local).toFixed(4)); }
  sh.classList.toggle('is-end',p>.97);
  body.classList.toggle('is-solid', r.bottom < 90); };
 addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(run);}},{passive:true});
 addEventListener('resize',run); run();
 steps.forEach((b,k)=>b.addEventListener('keydown',e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(!d) return; e.preventDefault(); const t=steps[(k+d+n)%n]; t.focus(); t.click();}));
  steps.forEach(b=>b.addEventListener('click',()=>{const i=+b.dataset.go; const r=sh.getBoundingClientRect(), span=r.height-innerHeight;
  const y=scrollY+r.top+span*(i+0.5)/n; scrollTo({top:y,behavior:RMq.matches?'auto':'smooth'}); }));
})();
/* ---------- featured projects cycling behind the map (home) ---------- */
document.querySelectorAll('.pmap--show').forEach(root=>{
  const feat=root.querySelector('.pmap__feat'); if(!feat) return;
  const bgs=[...root.querySelectorAll('.pmap__bgi')], fs=[...root.querySelectorAll('.pmap__fs')], n=fs.length;
  const glow=[...root.querySelectorAll('.pmap__glow path,.pmap__tint path')], num=root.querySelector('.pmap__fn');
  const marks=[...root.querySelectorAll('.pmap__mk .mk')], DUR=6500, RM=matchMedia('(prefers-reduced-motion: reduce)');
  let cur=0, timer=0, hold=false, visible=false;
  const show=i=>{cur=(i+n)%n; const f=fs[cur], st=f.dataset.state, tone=f.dataset.tone, ids=f.dataset.ids.split(',');
    fs.forEach((x,k)=>{x.hidden=k!==cur;});
    bgs.forEach((x,k)=>x.classList.toggle('is-on',k===cur));
    glow.forEach(p=>{const on=p.dataset.state===st;p.classList.toggle('is-lit',on);if(on)p.classList.toggle('is-com',tone==='com');});
    marks.forEach(m=>m.classList.toggle('is-feat',m.dataset.ids.split(',').some(x=>ids.includes(x))));
    num.textContent=`${cur+1} / ${n}`; restart();};
  const restart=()=>{clearTimeout(timer); if(!RM.matches&&!hold&&visible&&!document.hidden) timer=setTimeout(()=>show(cur+1),DUR);};
  /* hovering or keyboard-focusing the card holds the current project */
  feat.addEventListener('mouseenter',()=>{hold=true;restart();}); feat.addEventListener('mouseleave',()=>{hold=false;restart();});
  feat.addEventListener('focusin',()=>{hold=true;restart();}); feat.addEventListener('focusout',e=>{if(!feat.contains(e.relatedTarget)){hold=false;restart();}});
  document.addEventListener('visibilitychange',restart);
  new IntersectionObserver(es=>{visible=es[0].isIntersecting;restart();},{threshold:.35}).observe(root.querySelector('.pmap__stage'));
  show(0);
});

/* Back tab: remember each page's title so the tab can name the page it returns to.
   Same-site arrival -> "Back to <previous page>" via history; direct arrival -> "Up to <parent section>". */
(function(){
  const KEY='suntech-prev';
  let prev=null; try{prev=JSON.parse(sessionStorage.getItem(KEY)||'null');}catch(_){}
  const here={url:location.href.split('#')[0],title:(document.querySelector('h1')||{}).textContent||document.title.split('|')[0]};
  try{sessionStorage.setItem(KEY,JSON.stringify(here));}catch(_){}
  const tab=document.querySelector('[data-back]'); if(!tab) return;
  let same=false; try{same=!!document.referrer && new URL(document.referrer).origin===location.origin;}catch(_){}
  const ref=(document.referrer||'').split('#')[0];
  const canBack=same && history.length>1;
  const label=tab.querySelector('.backtab__txt');
  if(canBack && label){
    const name=(prev && prev.url===ref && prev.title.trim()) ? prev.title.trim() : 'previous page';
    label.innerHTML='<small>Back to</small><b></b>'; label.querySelector('b').textContent=name;
    tab.setAttribute('aria-label','Back to '+name);
  } else tab.setAttribute('aria-label','Up to '+tab.dataset.up);
  tab.addEventListener('click',e=>{ if(canBack){e.preventDefault();history.back();} });
})();

/* Track record: count the figures up once, the first time its slide is shown */
(()=>{const sh=document.querySelector('[data-shero]'); if(!sh) return;
 const slide=[...sh.querySelectorAll('.shero__slide')].find(x=>x.querySelector('[data-tr]')); if(!slide) return;
 const idx=+slide.dataset.i, nums=[...slide.querySelectorAll('[data-tr]')], RM=matchMedia('(prefers-reduced-motion: reduce)'); let done=false;
 const fmt=v=>Math.round(v).toLocaleString('en-US');
 sh.addEventListener('shero:slide',e=>{ if(done||e.detail!==idx) return; done=true; if(RM.matches) return;
   const t0=performance.now(), D=1200; nums.forEach(n=>n.textContent='0');
   const step=t=>{const k=Math.min(1,(t-t0)/D), q=1-Math.pow(1-k,3); nums.forEach(n=>n.textContent=fmt(+n.dataset.tr*q)); if(k<1) requestAnimationFrame(step);};
   requestAnimationFrame(step); });
})();
