/* v8 prototype: one big screen that plays the flow once by itself, with real taps on the live prototype, the states listed beside it.
   The run is about the actions, not the values: wallet, token and network, confirm, outcome, whatever is selected. A mouse over the
   screen holds the run (On hold); leave without a click and it plays on, click and the visitor drives (Resume picks up from where
   they left it, with their selections). At the end it returns to the first screen, where a ripple waits on the first wallet (Replay).
   Built over the lifted prototype (proto/), which stays as lifted. */
(function(){
  var pr=document.querySelector('.cf-proto .pr.stp'); if(!pr) return;
  var stage=pr.querySelector('.stage'), strip=pr.querySelector('.steps'); if(!stage||!strip) return;
  var jumps=[].slice.call(strip.querySelectorAll('.st'));
  var ROWS=[  /* [title, line, the prototype's screen numbers it covers, the screen a click opens] */
    ['Select wallet','The buyer connects the wallet they pay from.',[1],1],
    ['Pick token and network','Only what the wallet holds, sorted by balance. Refresh if a top-up hasn’t shown yet.',[2,3],2],
    ['Preview and confirm','A calm beat to check, then commit. Trust, before speed.',[4],4],
    ['Confirming, then paid','The wallet signs, and the buyer goes back to the merchant.',[5,6],5],
    ['Failed','Try again loads the same selection, and retries it.',[7],7],
    ['Support','Tap Email. AI bought me the time to make it fly.',[8],8]
  ];
  var box=document.createElement('div'); box.className='cf-pl';
  var list=document.createElement('div'); list.className='cf-pl-list'; box.appendChild(list);
  var rows=[], hT=0, hl=document.createElement('i'); hl.className='cf-pl-hl'; list.appendChild(hl);
  function n(){ var on=strip.querySelector('.st.on'); return on?jumps.indexOf(on)+1:1; }
  function go(r){ if(r[2].indexOf(n())<0){ var j=jumps[r[3]-1]; if(j) j.click(); } }
  ROWS.forEach(function(r){
    var b=document.createElement('button'); b.type='button'; b.className='cf-pl-row'+(r[2][0]>=7?' br':'');
    b.innerHTML='<span class="cf-pl-t">'+r[0]+'</span><span class="cf-pl-b">'+r[1]+'</span>';
    b.addEventListener('click',function(){ drive(); go(r); });
    /* a mouse over a state holds the run there: the screen moves to it, the highlight comes to it; off the list, the run plays on */
    b.addEventListener('pointerenter',function(e){ if(e.pointerType!=='mouse') return; hold(); clearTimeout(hT); hT=setTimeout(function(){ go(r); },140); });
    list.appendChild(b); rows.push([b,r[2]]);
  });
  var sb=document.createElement('button'); sb.type='button'; sb.className='cf-pl-sb';
  var PH=matchMedia('(max-width:760px)'), pbox=pr.closest('.protobox')||pr.parentNode;
  function place(){   /* desktop: the states beside the screen, the button top right; phone: both under the screen, before Try it */
    var to=PH.matches?pbox:pr; if(box.parentNode!==to) to.appendChild(box);
    if(PH.matches){ if(sb.parentNode!==box) box.insertBefore(sb,box.firstChild); } else if(sb.parentNode!==pr) pr.appendChild(sb); }
  place(); PH.addEventListener('change',function(){ place(); if(mode==='playing'){ clear(); step(); } });

  function light(){ var k=n(), cur=null;
    rows.forEach(function(x){ var o=x[1].indexOf(k)>=0; x[0].classList.toggle('on',o); if(o) cur=x[0]; });
    if(cur){ hl.style.top=cur.offsetTop+'px'; hl.style.height=cur.offsetHeight+'px'; hl.style.opacity='1'; } else hl.style.opacity='0'; }
  window.addEventListener('resize',function(){ light(); });
  new MutationObserver(light).observe(strip,{subtree:true,attributes:true,attributeFilter:['class']}); light();

  /* ---------- the run: taps on the live screen ---------- */
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var mode='wait', T=[], dot=null, refreshed=false, inView=false, started=false, onStage=false;   /* wait, playing, hold, away, driving, done */
  function app(){ var h=stage.querySelector('.ph.live .scr'); return h&&h.shadowRoot; }
  function later(f,ms){ T.push(setTimeout(f,ms)); }
  function clear(){ T.forEach(clearTimeout); T=[]; }
  /* the ghost of a thumb: it fades in on its way, from the side of the lower right third where the thumb rests, always the
     same short distance at the same speed, so the eye has a beat to catch it before it lands; then the tap's pulse */
  var GLIDE=620, DIST=78;
  function at(px,py,k){ return 'translate('+px+'px,'+py+'px) scale('+k+')'; }
  function ghostOff(){ if(dot&&dot.getAnimations) dot.getAnimations().forEach(function(a){ a.cancel(); }); }
  function finger(el){
    var r=el.getBoundingClientRect(), s=stage.getBoundingClientRect();
    if(!dot){ dot=document.createElement('i'); dot.className='cf-tap'; stage.appendChild(dot); }
    var x=r.left+r.width/2-s.left, y=r.top+r.height/2-s.top, rx=s.width*0.72, ry=s.height*0.8, dx=x-rx, dy=y-ry, d=Math.hypot(dx,dy);
    if(d<1){ dx=-0.6; dy=-0.8; d=1; }
    var x0=x-dx/d*DIST, y0=y-dy/d*DIST; ghostOff();
    dot.animate([{transform:at(x0,y0,.8),opacity:0},{opacity:.7,offset:.55},{transform:at(x,y,.85),opacity:.85}],
      {duration:GLIDE,easing:'cubic-bezier(.25,.1,.25,1)',fill:'forwards'})
      .onfinish=function(){ if(mode!=='playing') return; dot.animate([{transform:at(x,y,.85),opacity:.85},{transform:at(x,y,1),opacity:1,offset:.2},{transform:at(x,y,1.35),opacity:0}],
        {duration:750,easing:'cubic-bezier(.2,.7,.2,1)',fill:'forwards'}); };
  }
  function shown(k){ var b=k.getBoundingClientRect(); return b.width>0&&b.height>0&&getComputedStyle(k).visibility!=='hidden'; }
  function find(sel,last,ok){ var R=app(); if(!R) return null;
    var all=[].slice.call(R.querySelectorAll(sel)).filter(function(k){ return shown(k)&&(!ok||ok(k)); }); return (last?all[all.length-1]:all[0])||null; }
  var tries=0;
  function tap(el,wait,then){   /* show the ghost, then tap; a mouse arriving in between cancels the tap with the rest */
    if(!el){ if(++tries>20){ finish(); return; } later(step,400); return; } tries=0;
    finger(el); later(function(){ if(mode!=='playing') return; el.click(); later(then||step,wait); },GLIDE+60);
  }
  var payable=function(k){ return !k.classList.contains('dimhd')&&!k.classList.contains('c151v'); };   /* a token whose balance can pay */
  function step(){   /* one action from wherever the flow stands, with whatever is selected; then the next */
    clear(); if(mode!=='playing') return; var k=n();
    if(PH.matches){   /* on a phone's page the screens are pictures: the run steps through them */
      if(k===6){ later(function(){ var j=jumps[0]; if(j) j.click(); finish(); },2600); return; }
      var nx={1:2,2:3,3:4,4:5,5:6,7:5,8:1}[k]; later(function(){ if(mode!=='playing') return; var j=jumps[nx-1]; if(j) j.click(); step(); },k===1?3200:2600); return; }
    if(k===1) tap(find('[data-act^="wallet:"]'),1900);
    else if(k===2){ if(!refreshed){ refreshed=true; tap(find('[data-act="refresh"]'),1700); } else tap(find('[data-act^="tok:"]',false,payable),1500); }
    else if(k===3){ var nt=find('[data-act^="net:"]'); tap(nt||find('[data-act^="tok:"]',false,payable),nt?2600:1500); }   /* a token that can't pay has no network to pick: open one that can */
    else if(k===4) tap(find('[data-act="confirm"]'),400);
    else if(k===5) later(step,300);   /* signing moves on by itself */
    else if(k===6) later(function(){ tap(find('[data-act="reset"]',true),1400,finish); },2600);   /* Return at the bottom, not in the header */
    else if(k===7) tap(find('[data-act="retry"]'),600);
    else if(k===8) tap(find('[data-act="back"]'),1200);
  }
  function play(fresh){ idleOff(); mode='playing'; refreshed=!fresh; label(); clear(); step(); }
  function hold(){ if(mode!=='playing') return; mode='hold'; clear(); ghostOff(); label(); }
  function unhold(){ if(mode!=='hold') return; mode='playing'; label(); later(step,500); }
  function drive(){ if(mode==='done'||mode==='driving') return; mode='driving'; clear(); ghostOff(); label(); }
  function finish(){ mode='done'; clear(); label(); idleOn(); }
  list.addEventListener('pointerleave',function(e){ if(e.pointerType!=='mouse') return; clearTimeout(hT); if(!onStage) unhold(); });
  stage.addEventListener('pointerenter',function(e){ if(e.pointerType!=='mouse') return; onStage=true; hold(); });
  stage.addEventListener('pointerleave',function(e){ if(e.pointerType!=='mouse') return; onStage=false; unhold(); });
  /* a real tap on the screen hands it over (the run's own taps are clicks, not pointer presses) */
  stage.addEventListener('pointerdown',function(e){ if(!e.isTrusted) return; idleOff(); if(mode==='wait'){ started=true; } if(mode!=='done') { mode='playing'; drive(); } },true);
  new IntersectionObserver(function(es){ inView=es[0].isIntersecting;
    if(inView&&!started){ started=true; if(!reduce) setTimeout(function(){ if(mode==='wait') play(true); },900); else { mode='driving'; label(); } }
    else if(inView&&mode==='away'){ mode='playing'; label(); later(step,400); }
    else if(!inView&&mode==='playing'){ mode='away'; clear(); ghostOff(); } },{threshold:0.5}).observe(stage);

  /* ---------- the button: Playing, On hold, Resume, Replay ---------- */
  var ICO={
    playing:'<i class="cf-sb-dot"></i>',
    hold:'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><rect x="2.2" y="1.5" width="2.6" height="9" rx="1"/><rect x="7.2" y="1.5" width="2.6" height="9" rx="1"/></svg>',
    driving:'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 1.6v8.8a.7.7 0 0 0 1.05.6l7.3-4.4a.7.7 0 0 0 0-1.2L3.55 1A.7.7 0 0 0 2.5 1.6z"/></svg>',
    done:'<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.2 6a3.8 3.8 0 1 0 1.2-2.8"/><path d="M2.2 1.6v2.2h2.2"/></svg>'};
  var LBL={wait:'Playing',playing:'Playing',away:'Playing',hold:'On hold',driving:'Resume',done:'Replay'};
  function label(){ var m=mode==='wait'||mode==='away'?'playing':mode; sb.innerHTML=ICO[m]+'<span>'+LBL[mode]+'</span>'; sb.dataset.m=m; }
  sb.addEventListener('click',function(){
    if(mode==='playing'||mode==='hold'||mode==='wait'||mode==='away'){ started=true; mode='playing'; drive(); }
    else if(mode==='driving') play(false);   /* from where they left it, with their selections */
    else if(mode==='done'){ var j=jumps[0]; if(n()!==1&&j) j.click(); idleOff(); mode='playing'; refreshed=false; label(); clear(); later(step,900); } });
  label();
  /* one size for every label, the widest, so the tag never moves */
  function fit(){ sb.style.width=''; var w=0, keep=sb.innerHTML;
    ['playing','hold','driving','done'].forEach(function(m){ sb.innerHTML=ICO[m]+'<span>'+LBL[{playing:'playing',hold:'hold',driving:'driving',done:'done'}[m]]+'</span>'; w=Math.max(w,sb.getBoundingClientRect().width); });
    sb.innerHTML=keep; if(w) sb.style.width=Math.ceil(w)+'px'; }
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(fit); else fit(); window.addEventListener('resize',fit);

  /* ---------- after the run: a ripple waits on the first wallet until the first tap ---------- */
  var idle=null, idleT=0;
  function idleOn(t){ clearTimeout(idleT); if(mode!=='done') return;
    var el=find('[data-act^="wallet:"]'), b=el&&el.getBoundingClientRect();
    if(n()!==1||!b){ if((t||0)<40) idleT=setTimeout(function(){ idleOn((t||0)+1); },150); return; }
    var s=stage.getBoundingClientRect(); if(!idle){ idle=document.createElement('i'); idle.className='cf-idle'; stage.appendChild(idle); }
    idle.style.left=(b.left+b.width/2-s.left)+'px'; idle.style.top=(b.top+b.height/2-s.top)+'px'; idle.classList.add('on'); }
  function idleOff(){ clearTimeout(idleT); if(idle) idle.classList.remove('on'); }
  new MutationObserver(function(){ if(idle&&idle.classList.contains('on')&&n()!==1) idleOff(); }).observe(strip,{subtree:true,attributes:true,attributeFilter:['class']});
  window.addEventListener('resize',function(){ if(idle&&idle.classList.contains('on')) idleOn(); });

  /* ---------- over the screen, the mouse is the purple circle ---------- */
  var cur=document.createElement('i'); cur.className='cf-cur'; stage.appendChild(cur); var curCss=false;
  function noCursor(){ if(curCss) return; var R=app(); if(!R) return; var st=document.createElement('style'); st.textContent='*,*::before,*::after{cursor:none!important}'; R.appendChild(st); curCss=true; }
  stage.addEventListener('pointermove',function(e){ if(e.pointerType!=='mouse') return; noCursor(); var s=stage.getBoundingClientRect();
    cur.style.transform='translate('+(e.clientX-s.left)+'px,'+(e.clientY-s.top)+'px)'; cur.classList.add('on'); });
  stage.addEventListener('pointerleave',function(){ cur.classList.remove('on'); });
  stage.addEventListener('pointerdown',function(e){ if(e.pointerType!=='mouse') return; cur.classList.remove('press'); void cur.offsetWidth; cur.classList.add('press'); });
})();
