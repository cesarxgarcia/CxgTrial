/* v13 word review (his call 2026-12-06): numbered post-its on every copy block, to be removed after the review.
   Section n (hero = 1). n.1 title · n.2 body (n.2.1, n.2.2 per paragraph) · n.3.k captions · n.4.k other copy
   (cards, tags, list rows, chart labels, prototype rows). */
(function(){
  function run(){
    if (document.querySelector('.pi')) return;
    var secs=[document.querySelector('header.cs-top')].concat([].slice.call(document.querySelectorAll('main section')));
    secs.forEach(function(s,i){ if(!s) return; var n=i+1;
      function tag(e,label){ if(!e) return; var b=document.createElement('span'); b.className='pi'; b.textContent=label; e.insertBefore(b,e.firstChild); }
      tag(s.querySelector('h1,h2'), n+'.1');
      var body = i===0 ? [s.querySelector('.cs-lede')] : [].slice.call(s.querySelectorAll('.cs-text p'));
      body = body.filter(Boolean);
      body.forEach(function(p,k){ tag(p, body.length>1 ? n+'.2.'+(k+1) : n+'.2'); });
      [].slice.call(s.querySelectorAll('figcaption')).forEach(function(c,k){ tag(c, n+'.3.'+(k+1)); });
      var other=[]; 
      if(i===0){ other.push(s.querySelector('.cs-facts')); var ld=[].slice.call(document.querySelectorAll('a')).find(function(a){return /Live demo/.test(a.textContent)}); other.push(ld); }
      [].push.apply(other, [].slice.call(s.querySelectorAll('.pf-trio .cs-panel, .cfb-row, .cf-growth .g > p, .cf-key, .cfp-row, .cfp-try')));
      other.filter(Boolean).forEach(function(e,k){ tag(e, n+'.4.'+(k+1)); });
    });
  }
  if(document.readyState!=='loading') run(); else document.addEventListener('DOMContentLoaded',run);
  window.addEventListener('load',run);
})();
