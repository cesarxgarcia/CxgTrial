/* Confirmo Subscriptions, the prototype on the case page (section 7). A fresh component, written for this page:
   one phone, the flow's states beside it, a Playing / Replay control, and a run that plays the flow once by itself with
   real taps on the screen. The page holds only what is shown: the eight screens live in screens.js as strings and are parsed
   into detached templates; a screen's body is built when it comes on stage and removed when it leaves (two exist only while
   one slides over the other). Pieces that stay put while a body slides (the bottom button, its dock, the stablecoins block,
   the terms line) live in the body and are held in place by an equal and opposite move.
   Rates settled 2026-10-11 (1 USDC = 0.892363 EUR, ...). Price: 29 EUR a month. */
(function(){
  'use strict';
  var box=document.querySelector('.cfp'), SRC=window.CFP_SCREENS; if(!box||!SRC) return;
  var stage=box.querySelector('.cfp-stage'), host=box.querySelector('.cfp-scr'); if(!stage||!host||host.shadowRoot) return;

  /* ---------- the screens, as detached templates ---------- */
  var T={};
  Object.keys(SRC.s).forEach(function(k){ var t=document.createElement('template'); t.innerHTML=SRC.s[k]; T[k]=t.content; });
  function el(tag,cls){ var e=document.createElement(tag); if(cls) e.className=cls; return e; }
  function q(r,s){ return r.querySelector(s); }
  function qa(r,s){ return [].slice.call(r.querySelectorAll(s)); }

  /* ---------- data ---------- */
  var EUR=29, TODAY='7 May 2026', NEXT='7 Jun 2026';   /* one USDC-on-Solana payment across the page (his call 2026-12-06): €29 at 1 EUR ~ 1.155900 USDC, the checkout's rates */
  var TOK={USDC:{name:'USD Coin',need:33.52,dp:2,ndp:2,bump:1.25,top:40},USDT:{name:'Tether',need:33.53,dp:2,ndp:2,bump:1.25,top:40},USDG:{name:'Global Dollar',need:33.52,dp:2,ndp:2,bump:1.25,top:40},
           ETH:{name:'Ether',need:0.009889,dp:4,ndp:6,bump:0.0021,top:0.02},SOL:{name:'Solana',need:0.1975,dp:4,ndp:4,bump:0.0500,top:0.5}};
  var WAL={
    'MetaMask':{addr:'B5mJ…6zpm',tx:'z8U7…dER',txe:'0xa1…9e',tokens:[['USDC',{Solana:48.20,Arc:36.40,Ethereum:24.08,Polygon:0}],['USDT',{Ethereum:120.00,Polygon:41.75,Arc:12.10,Solana:0}],['USDG',{Ethereum:8.00,Solana:2.50}],['ETH',{Ethereum:0.0841,Polygon:0.0102}]]},
    'Phantom':{addr:'7xKp…3mNq',tx:'5hG2…kQ9',tokens:[['USDC',{Solana:212.40,Ethereum:35.00,Polygon:9.80}],['USDT',{Solana:60.25,Ethereum:0}],['USDG',{Solana:40.00}],['SOL',{Solana:1.8420}]]},
    'Binance Web3 Wallet':{addr:'0x9c…e41b',tx:'0x3d…b7',tokens:[['USDT',{Ethereum:305.10,Polygon:88.00,Arc:33.00,Solana:5.00}],['USDC',{Ethereum:64.00,Polygon:20.00}],['USDG',{Ethereum:0}],['ETH',{Ethereum:0.2210,Polygon:0.0510}]]}
  };
  var WORKING=['MetaMask','Phantom','Binance Web3 Wallet'];

  /* ---------- assets, read off the screens ---------- */
  var IMG={w:{},t:{},n:{}}, src=function(r,s){ return q(r,s).getAttribute('src'); };
  qa(T['01'],'.c137v').forEach(function(r){ IMG.w[q(r,'.c28h').textContent]=src(r,'.c27h img'); });
  qa(T['02'],'.c150v,.c151v').forEach(function(r){ IMG.t[q(r,'.c28h').textContent]=src(r,'.c57h img'); });
  qa(T['03'],'.c157v,.c159v').forEach(function(r){ IMG.n[q(r,'.c42h').textContent]=src(r,'img'); });
  IMG.t.ETH=IMG.n.Ethereum; IMG.t.SOL=IMG.n.Solana;
  var PAIR0=src(T['04'],'.c90h img'), HELP_OFF=src(T['01'],'.c133h img'), HELP_ON=src(T['08'],'.c190h img');
  var FOOT={terms:q(T['01'],'.c143v'),manage:q(T['06'],'.c182v')}, REC=q(T['02'],'.c58h'), DOT=q(T['03'],'.c144h');
  function pic(b,s,px){ b.innerHTML=''; var i=el('img','ic'); i.alt=''; i.src=s; i.style.cssText='left:0;top:0;width:'+px+'px;height:'+px+'px'; b.appendChild(i); return i; }
  function fmt(v,dp){ return v.toFixed(dp); }

  /* ---------- the phone: status bar, header and one card under it ---------- */
  var STD='cubic-bezier(.2,.7,.2,1)', REV='cubic-bezier(.8,0,.8,.3)';   /* REV: STD run backwards in time */
  var APP=':host{display:block;width:402px;height:874px;overflow:hidden;white-space:normal;letter-spacing:normal;word-spacing:normal;text-transform:none;text-indent:0;text-align:start;font-style:normal;font-variant:normal;line-height:normal;font-weight:400}'+
    ':host(.nocur) *{cursor:none!important}'+
    '.iph-hi{background:transparent!important}.iph-lay,.frame,.c49ar{overflow:visible!important}.iph-sb{position:relative;z-index:6}.c135v{z-index:5}'+
    '.c135v,.iph-sb,.iph-hi{will-change:transform;transform:translateZ(0);backface-visibility:hidden}'+   /* their own layers from the start: a slide never re-rasterises the header's type */
    '.cardbox{position:relative;flex:1 1 0;min-height:0;align-self:stretch;perspective:1600px}'+
    '.card{position:absolute;left:0;top:0;width:100%;height:100%;background:#fff;backface-visibility:hidden;-webkit-backface-visibility:hidden}.card.turning{transition:transform .52s cubic-bezier(.45,0,.2,1)}'+
    '.vp{position:absolute;inset:0;background:#fff;clip-path:inset(0 0 -48px 0)}'+   /* clipped at the sides for the slides, open below for a button's shadow */
    '.view{position:absolute;left:0;top:0;width:100%;height:100%;display:flex;flex-direction:column;align-items:flex-start}.view.nofoot{padding-bottom:39px}'+
    '.view .c48v,.view .c71v{background:transparent}.view .c48v,.view .c74v{padding-bottom:0}'+
    '.view .c48v,.view .c71v,.view .c74v,.view .c119v,.view .c189v{overflow:visible!important}'+
    '.foot{position:relative;flex:none;align-self:stretch;display:flex;padding:10px 22px 16px}.foot>*{flex:1 1 auto}'+
    '.w01 .c48v{gap:12px}.w01 .c142v{padding:2px 0;transform:translateY(8px)}'+
    '.c71v > .c34v{flex:0 1 auto;min-height:0;overflow-y:auto;scrollbar-width:none;padding-bottom:10px}.c71v > .c34v::-webkit-scrollbar{display:none}.c71v > .c34v > *{flex:none}'+
    '.nwrap{align-self:stretch;overflow:hidden;flex:none}.nwrap.anim{transition:height .32s '+STD+'}.nwrap.anim > .c88v{transition:transform .32s '+STD+'}.nwrap.shut > .c88v{transform:translateY(-100%)}'+
    '.nclose{margin-top:-8px;border-radius:0 0 12px 12px}'+
    '.wipe{display:inline-flex;overflow:hidden;white-space:nowrap;flex:none;position:relative;z-index:0;transition:clip-path .32s '+STD+',opacity .32s '+STD+'}.c155v .c144h{position:relative;z-index:1}'+
    '.fade{transition:opacity .32s '+STD+'}'+
    '.c156v .c57h,.c156v .c28h,.c156v .c54v{transition:opacity .32s '+STD+'}.c156v.dimhd .c57h,.c156v.dimhd .c28h,.c156v.dimhd .c54v{opacity:.55}'+
    '.c84h.skl > p{opacity:.001}.skel{position:absolute;left:0;top:50%;height:10px;margin-top:-5px;border-radius:5px;background:linear-gradient(90deg,#e6e6ea 25%,#f3f3f5 50%,#e6e6ea 75%);background-size:200% 100%;animation:skm 1.1s linear infinite}@keyframes skm{from{background-position:200% 0}to{background-position:-200% 0}}'+
    '.c145h{transition:opacity .7s cubic-bezier(.4,0,.2,1)}.c145h.busy{opacity:.45;transition-duration:.2s;pointer-events:none}.c145h.rfin{opacity:0;transition:none}'+
    '.c27h img,.c51h img,img.wl{border-radius:22%}'+
    '[data-act]{cursor:pointer}[data-act].off{cursor:default;opacity:.35}.c137v.dis{opacity:.4}.c131h{transition:opacity .36s '+STD+'}'+
    '.spin{animation:spin .9s linear infinite;transform-origin:50% 50%}@keyframes spin{to{transform:rotate(360deg)}}'+
    '.cf{position:relative;display:inline-block}.cf .dots{position:absolute;left:100%;top:0}'+
    '.pairimg{position:relative}.pairimg .nb{position:absolute;right:-2px;bottom:-2px;width:14px;height:14px;border-radius:50%;box-shadow:0 0 0 1.5px #fff;background:#fff;overflow:hidden}'+
    '.cpy{flex:none;width:22px;height:22px;display:grid;place-items:center;border-radius:6px;color:#a0a0aa;cursor:pointer;transition:color .2s ease,background .2s ease}.cpy:hover{color:#3d3b45;background:rgba(10,10,15,.05)}.cpy.done{color:#0a0a0f}'+
    /* the paper plane's loop, as on the live cxd page (lvbee, 2s) */
    '.fly{overflow:visible!important}.fly .c129h{animation:lvbee 2s linear forwards;will-change:transform}'+
      '@keyframes lvbee{0%{transform:translate(-0.00px,-0.00px) rotate(0.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}0.5%{transform:translate(-0.01px,-0.00px) rotate(0.26deg) rotate(-45deg) scale(0.987,1) rotate(45deg);opacity:1.00}1%{transform:translate(-0.05px,-0.00px) rotate(1.03deg) rotate(-45deg) scale(0.975,1) rotate(45deg);opacity:1.00}1.5%{transform:translate(-0.11px,-0.01px) rotate(2.25deg) rotate(-45deg) scale(0.963,1) rotate(45deg);opacity:1.00}2%{transform:translate(-0.19px,-0.01px) rotate(3.90deg) rotate(-45deg) scale(0.952,1) rotate(45deg);opacity:1.00}2.5%{transform:translate(-0.29px,-0.01px) rotate(5.93deg) rotate(-45deg) scale(0.941,1) rotate(45deg);opacity:1.00}3%{transform:translate(-0.41px,-0.02px) rotate(8.29deg) rotate(-45deg) scale(0.932,1) rotate(45deg);opacity:1.00}3.5%{transform:translate(-0.54px,-0.03px) rotate(10.93deg) rotate(-45deg) scale(0.923,1) rotate(45deg);opacity:1.00}4%{transform:translate(-0.70px,-0.04px) rotate(13.82deg) rotate(-45deg) scale(0.916,1) rotate(45deg);opacity:1.00}4.5%{transform:translate(-0.86px,-0.05px) rotate(16.90deg) rotate(-45deg) scale(0.910,1) rotate(45deg);opacity:1.00}5%{transform:translate(-1.04px,-0.05px) rotate(20.13deg) rotate(-45deg) scale(0.905,1) rotate(45deg);opacity:1.00}5.5%{transform:translate(-1.22px,-0.06px) rotate(23.46deg) rotate(-45deg) scale(0.902,1) rotate(45deg);opacity:1.00}6%{transform:translate(-1.40px,-0.07px) rotate(26.84deg) rotate(-45deg) scale(0.900,1) rotate(45deg);opacity:1.00}6.5%{transform:translate(-1.59px,-0.08px) rotate(30.22deg) rotate(-45deg) scale(0.900,1) rotate(45deg);opacity:1.00}7%{transform:translate(-1.78px,-0.09px) rotate(33.55deg) rotate(-45deg) scale(0.902,1) rotate(45deg);opacity:1.00}7.5%{transform:translate(-1.96px,-0.10px) rotate(36.79deg) rotate(-45deg) scale(0.905,1) rotate(45deg);opacity:1.00}8%{transform:translate(-2.14px,-0.11px) rotate(39.88deg) rotate(-45deg) scale(0.910,1) rotate(45deg);opacity:1.00}8.5%{transform:translate(-2.30px,-0.12px) rotate(42.79deg) rotate(-45deg) scale(0.916,1) rotate(45deg);opacity:1.00}9%{transform:translate(-2.45px,-0.13px) rotate(45.47deg) rotate(-45deg) scale(0.923,1) rotate(45deg);opacity:1.00}9.5%{transform:translate(-2.59px,-0.14px) rotate(47.88deg) rotate(-45deg) scale(0.932,1) rotate(45deg);opacity:1.00}10%{transform:translate(-2.71px,-0.14px) rotate(49.97deg) rotate(-45deg) scale(0.941,1) rotate(45deg);opacity:1.00}10.5%{transform:translate(-2.81px,-0.15px) rotate(51.71deg) rotate(-45deg) scale(0.952,1) rotate(45deg);opacity:1.00}11%{transform:translate(-2.89px,-0.15px) rotate(53.05deg) rotate(-45deg) scale(0.963,1) rotate(45deg);opacity:1.00}11.5%{transform:translate(-2.95px,-0.15px) rotate(53.97deg) rotate(-45deg) scale(0.975,1) rotate(45deg);opacity:1.00}12%{transform:translate(-2.98px,-0.16px) rotate(54.43deg) rotate(-45deg) scale(0.987,1) rotate(45deg);opacity:1.00}12.5%{transform:translate(-3.00px,-0.16px) rotate(54.39deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}13%{transform:translate(-2.99px,-0.16px) rotate(54.07deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}13.5%{transform:translate(-2.97px,-0.16px) rotate(53.68deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}14%{transform:translate(-2.93px,-0.15px) rotate(53.25deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}14.5%{transform:translate(-2.88px,-0.15px) rotate(52.78deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}15%{transform:translate(-2.80px,-0.15px) rotate(52.28deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}15.5%{transform:translate(-2.71px,-0.14px) rotate(51.76deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}16%{transform:translate(-2.60px,-0.14px) rotate(51.24deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}16.5%{transform:translate(-2.46px,-0.13px) rotate(50.72deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}17%{transform:translate(-2.31px,-0.12px) rotate(50.22deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}17.5%{transform:translate(-2.13px,-0.11px) rotate(49.75deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}18%{transform:translate(-1.93px,-0.10px) rotate(49.32deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}18.5%{transform:translate(-1.70px,-0.09px) rotate(48.93deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}19%{transform:translate(-1.46px,-0.08px) rotate(48.61deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}19.5%{transform:translate(-1.19px,-0.06px) rotate(48.35deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}20%{transform:translate(-0.89px,-0.05px) rotate(48.16deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}20.5%{transform:translate(-0.58px,-0.03px) rotate(48.04deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}21%{transform:translate(-0.24px,-0.01px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}21.5%{transform:translate(0.13px,0.01px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}22%{transform:translate(0.52px,0.03px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}22.5%{transform:translate(0.94px,0.05px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}23%{transform:translate(1.38px,0.07px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}23.5%{transform:translate(1.84px,0.10px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}24%{transform:translate(2.34px,0.12px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}24.5%{transform:translate(2.86px,0.15px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}25%{transform:translate(3.40px,0.18px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}25.5%{transform:translate(3.97px,0.21px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}26%{transform:translate(4.57px,0.24px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}26.5%{transform:translate(5.19px,0.27px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}27%{transform:translate(5.84px,0.31px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}27.5%{transform:translate(6.52px,0.34px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}28%{transform:translate(7.22px,0.38px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}28.5%{transform:translate(7.96px,0.42px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}29%{transform:translate(8.71px,0.46px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}29.5%{transform:translate(9.50px,0.50px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}30%{transform:translate(10.32px,0.54px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}30.5%{transform:translate(11.16px,0.58px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}31%{transform:translate(12.03px,0.63px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}31.5%{transform:translate(12.93px,0.68px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}32%{transform:translate(13.86px,0.73px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}32.5%{transform:translate(14.81px,0.78px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}33%{transform:translate(15.80px,0.83px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}33.5%{transform:translate(16.81px,0.88px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}34%{transform:translate(17.85px,0.94px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}34.5%{transform:translate(18.92px,0.99px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}35%{transform:translate(20.02px,1.05px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}35.5%{transform:translate(21.15px,1.11px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}36%{transform:translate(22.31px,1.17px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}36.5%{transform:translate(23.50px,1.23px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}37%{transform:translate(24.72px,1.30px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}37.5%{transform:translate(25.96px,1.36px) rotate(48.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}38%{transform:translate(27.23px,1.35px) rotate(41.42deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}38.5%{transform:translate(28.48px,1.20px) rotate(34.85deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}39%{transform:translate(29.70px,0.91px) rotate(28.30deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}39.5%{transform:translate(30.87px,0.49px) rotate(21.79deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}40%{transform:translate(31.99px,-0.07px) rotate(15.32deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}40.5%{transform:translate(33.02px,-0.73px) rotate(8.91deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}41%{transform:translate(33.96px,-1.51px) rotate(2.57deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}41.5%{transform:translate(34.80px,-2.36px) rotate(-3.70deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}42%{transform:translate(35.54px,-3.30px) rotate(-9.88deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}42.5%{transform:translate(36.16px,-4.29px) rotate(-15.97deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}43%{transform:translate(36.66px,-5.32px) rotate(-21.96deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}43.5%{transform:translate(37.05px,-6.38px) rotate(-27.84deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}44%{transform:translate(37.32px,-7.45px) rotate(-33.61deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}44.5%{transform:translate(37.48px,-8.52px) rotate(-39.26deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}45%{transform:translate(37.54px,-9.58px) rotate(-44.78deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}45.5%{transform:translate(37.50px,-10.62px) rotate(-50.18deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}46%{transform:translate(37.36px,-11.62px) rotate(-55.46deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}46.5%{transform:translate(37.13px,-12.58px) rotate(-60.60deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}47%{transform:translate(36.84px,-13.50px) rotate(-65.61deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}47.5%{transform:translate(36.47px,-14.36px) rotate(-70.50deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}48%{transform:translate(36.04px,-15.17px) rotate(-75.26deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}48.5%{transform:translate(35.56px,-15.92px) rotate(-79.89deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}49%{transform:translate(35.04px,-16.61px) rotate(-84.41deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}49.5%{transform:translate(34.48px,-17.24px) rotate(-88.82deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}50%{transform:translate(33.88px,-17.81px) rotate(-93.11deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}50.5%{transform:translate(33.27px,-18.33px) rotate(-97.31deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}51%{transform:translate(32.63px,-18.79px) rotate(-101.41deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}51.5%{transform:translate(31.97px,-19.19px) rotate(-105.43deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}52%{transform:translate(31.30px,-19.54px) rotate(-109.37deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}52.5%{transform:translate(30.62px,-19.84px) rotate(-113.25deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}53%{transform:translate(29.93px,-20.09px) rotate(-117.07deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}53.5%{transform:translate(29.23px,-20.29px) rotate(-120.84deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}54%{transform:translate(28.53px,-20.44px) rotate(-124.58deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}54.5%{transform:translate(27.82px,-20.55px) rotate(-128.30deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}55%{transform:translate(27.12px,-20.61px) rotate(-132.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}55.5%{transform:translate(26.40px,-20.62px) rotate(-135.70deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}56%{transform:translate(25.69px,-20.59px) rotate(-139.42deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}56.5%{transform:translate(24.98px,-20.51px) rotate(-143.16deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}57%{transform:translate(24.27px,-20.39px) rotate(-146.93deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}57.5%{transform:translate(23.55px,-20.21px) rotate(-150.75deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}58%{transform:translate(22.84px,-19.98px) rotate(-154.63deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}58.5%{transform:translate(22.14px,-19.71px) rotate(-158.57deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}59%{transform:translate(21.45px,-19.37px) rotate(-162.59deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}59.5%{transform:translate(20.76px,-18.98px) rotate(-166.69deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}60%{transform:translate(20.09px,-18.54px) rotate(-170.89deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}60.5%{transform:translate(19.44px,-18.03px) rotate(-175.18deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}61%{transform:translate(18.82px,-17.46px) rotate(-179.59deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}61.5%{transform:translate(18.23px,-16.83px) rotate(-184.11deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}62%{transform:translate(17.67px,-16.13px) rotate(-188.74deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}62.5%{transform:translate(17.16px,-15.37px) rotate(-193.50deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}63%{transform:translate(16.71px,-14.55px) rotate(-198.39deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}63.5%{transform:translate(16.31px,-13.67px) rotate(-203.40deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}64%{transform:translate(15.99px,-12.74px) rotate(-208.54deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}64.5%{transform:translate(15.75px,-11.76px) rotate(-213.82deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}65%{transform:translate(15.60px,-10.73px) rotate(-219.22deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}65.5%{transform:translate(15.54px,-9.67px) rotate(-224.74deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}66%{transform:translate(15.59px,-8.59px) rotate(-230.39deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}66.5%{transform:translate(15.75px,-7.50px) rotate(-236.16deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}67%{transform:translate(16.02px,-6.40px) rotate(-242.04deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}67.5%{transform:translate(16.42px,-5.32px) rotate(-248.03deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}68%{transform:translate(16.93px,-4.27px) rotate(-254.12deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}68.5%{transform:translate(17.56px,-3.27px) rotate(-260.30deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}69%{transform:translate(18.31px,-2.33px) rotate(-266.57deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}69.5%{transform:translate(19.17px,-1.46px) rotate(-272.91deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}70%{transform:translate(20.13px,-0.69px) rotate(-279.32deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}70.5%{transform:translate(21.17px,-0.02px) rotate(-285.79deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}71%{transform:translate(22.30px,0.52px) rotate(-292.30deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}71.5%{transform:translate(23.48px,0.94px) rotate(-298.85deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}72%{transform:translate(24.71px,1.22px) rotate(-305.42deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}72.5%{transform:translate(25.96px,1.36px) rotate(-312.00deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}73%{transform:translate(27.23px,1.42px) rotate(-312.83deg) rotate(-45deg) scale(1.000,1) rotate(45deg);opacity:1.00}73.5%{transform:translate(28.50px,1.46px) rotate(-313.64deg) rotate(-45deg) scale(1.001,1) rotate(45deg);opacity:1.00}74%{transform:translate(29.77px,1.48px) rotate(-314.44deg) rotate(-45deg) scale(1.002,1) rotate(45deg);opacity:1.00}74.5%{transform:translate(31.07px,1.48px) rotate(-315.22deg) rotate(-45deg) scale(1.003,1) rotate(45deg);opacity:1.00}75%{transform:translate(32.38px,1.47px) rotate(-315.99deg) rotate(-45deg) scale(1.004,1) rotate(45deg);opacity:1.00}75.5%{transform:translate(33.71px,1.44px) rotate(-316.75deg) rotate(-45deg) scale(1.006,1) rotate(45deg);opacity:1.00}76%{transform:translate(35.07px,1.39px) rotate(-317.51deg) rotate(-45deg) scale(1.008,1) rotate(45deg);opacity:1.00}76.5%{transform:translate(36.46px,1.32px) rotate(-318.26deg) rotate(-45deg) scale(1.011,1) rotate(45deg);opacity:1.00}77%{transform:translate(37.89px,1.22px) rotate(-319.00deg) rotate(-45deg) scale(1.014,1) rotate(45deg);opacity:1.00}77.5%{transform:translate(39.35px,1.11px) rotate(-319.75deg) rotate(-45deg) scale(1.017,1) rotate(45deg);opacity:1.00}78%{transform:translate(40.86px,0.98px) rotate(-320.49deg) rotate(-45deg) scale(1.021,1) rotate(45deg);opacity:1.00}78.5%{transform:translate(42.42px,0.82px) rotate(-321.24deg) rotate(-45deg) scale(1.025,1) rotate(45deg);opacity:1.00}79%{transform:translate(44.03px,0.63px) rotate(-321.98deg) rotate(-45deg) scale(1.029,1) rotate(45deg);opacity:1.00}79.5%{transform:translate(45.70px,0.42px) rotate(-322.73deg) rotate(-45deg) scale(1.034,1) rotate(45deg);opacity:1.00}80%{transform:translate(47.43px,0.17px) rotate(-323.47deg) rotate(-45deg) scale(1.039,1) rotate(45deg);opacity:1.00}80.5%{transform:translate(49.22px,-0.11px) rotate(-324.22deg) rotate(-45deg) scale(1.044,1) rotate(45deg);opacity:1.00}81%{transform:translate(51.08px,-0.42px) rotate(-324.97deg) rotate(-45deg) scale(1.050,1) rotate(45deg);opacity:1.00}81.5%{transform:translate(53.01px,-0.78px) rotate(-325.72deg) rotate(-45deg) scale(1.056,1) rotate(45deg);opacity:1.00}82%{transform:translate(55.02px,-1.17px) rotate(-326.47deg) rotate(-45deg) scale(1.062,1) rotate(45deg);opacity:1.00}82.5%{transform:translate(57.11px,-1.61px) rotate(-327.22deg) rotate(-45deg) scale(1.069,1) rotate(45deg);opacity:1.00}83%{transform:translate(59.28px,-2.10px) rotate(-327.97deg) rotate(-45deg) scale(1.076,1) rotate(45deg);opacity:1.00}83.5%{transform:translate(61.54px,-2.63px) rotate(-328.73deg) rotate(-45deg) scale(1.084,1) rotate(45deg);opacity:1.00}84%{transform:translate(63.89px,-3.22px) rotate(-329.48deg) rotate(-45deg) scale(1.091,1) rotate(45deg);opacity:1.00}84.5%{transform:translate(66.34px,-3.87px) rotate(-330.22deg) rotate(-45deg) scale(1.100,1) rotate(45deg);opacity:1.00}85%{transform:translate(68.88px,-4.58px) rotate(-330.97deg) rotate(-45deg) scale(1.108,1) rotate(45deg);opacity:1.00}85.5%{transform:translate(71.52px,-5.35px) rotate(-331.71deg) rotate(-45deg) scale(1.117,1) rotate(45deg);opacity:1.00}86%{transform:translate(74.26px,-6.20px) rotate(-332.45deg) rotate(-45deg) scale(1.126,1) rotate(45deg);opacity:1.00}86.5%{transform:translate(77.12px,-7.11px) rotate(-333.18deg) rotate(-45deg) scale(1.136,1) rotate(45deg);opacity:1.00}87%{transform:translate(80.08px,-8.11px) rotate(-333.90deg) rotate(-45deg) scale(1.145,1) rotate(45deg);opacity:1.00}87.5%{transform:translate(83.15px,-9.18px) rotate(-334.62deg) rotate(-45deg) scale(1.156,1) rotate(45deg);opacity:1.00}88%{transform:translate(86.34px,-10.34px) rotate(-335.33deg) rotate(-45deg) scale(1.166,1) rotate(45deg);opacity:1.00}88.5%{transform:translate(89.65px,-11.59px) rotate(-336.04deg) rotate(-45deg) scale(1.177,1) rotate(45deg);opacity:1.00}89%{transform:translate(93.08px,-12.93px) rotate(-336.73deg) rotate(-45deg) scale(1.188,1) rotate(45deg);opacity:1.00}89.5%{transform:translate(96.63px,-14.37px) rotate(-337.41deg) rotate(-45deg) scale(1.200,1) rotate(45deg);opacity:1.00}90%{transform:translate(100.31px,-15.92px) rotate(-338.09deg) rotate(-45deg) scale(1.212,1) rotate(45deg);opacity:1.00}90.5%{transform:translate(104.11px,-17.56px) rotate(-338.75deg) rotate(-45deg) scale(1.224,1) rotate(45deg);opacity:1.00}91%{transform:translate(108.05px,-19.32px) rotate(-339.40deg) rotate(-45deg) scale(1.237,1) rotate(45deg);opacity:1.00}91.5%{transform:translate(112.12px,-21.20px) rotate(-340.04deg) rotate(-45deg) scale(1.250,1) rotate(45deg);opacity:1.00}92%{transform:translate(116.33px,-23.19px) rotate(-340.67deg) rotate(-45deg) scale(1.263,1) rotate(45deg);opacity:0.99}92.5%{transform:translate(120.68px,-25.30px) rotate(-340.91deg) rotate(-45deg) scale(1.277,1) rotate(45deg);opacity:0.75}93%{transform:translate(125.20px,-27.50px) rotate(-340.91deg) rotate(-45deg) scale(1.291,1) rotate(45deg);opacity:0.50}93.5%{transform:translate(129.88px,-29.77px) rotate(-340.91deg) rotate(-45deg) scale(1.305,1) rotate(45deg);opacity:0.24}94%{transform:translate(134.74px,-32.13px) rotate(-340.91deg) rotate(-45deg) scale(1.320,1) rotate(45deg);opacity:0.00}94.5%{transform:translate(139.77px,-34.58px) rotate(-340.91deg) rotate(-45deg) scale(1.335,1) rotate(45deg);opacity:0.00}95%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}95.5%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}96%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}96.5%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}97%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}97.5%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}98%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}98.5%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}99%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}99.5%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}100%{transform:translate(144.98px,-37.11px) rotate(-340.91deg) rotate(-45deg) scale(1.350,1) rotate(45deg);opacity:0.00}}'+
    '.lbl{transition:opacity .3s}.lbl.out{opacity:0}'+
    '.wash{position:absolute;inset:0;z-index:30;background:#fff;opacity:0;pointer-events:none;transition:opacity .48s cubic-bezier(.4,0,.2,1)}.wash.on{opacity:1;pointer-events:auto}.wash.out{transition-duration:.56s}';
  var root=host.attachShadow({mode:'open'});
  if('adoptedStyleSheets' in root&&window.CSSStyleSheet&&'replaceSync' in CSSStyleSheet.prototype){ var sh=new CSSStyleSheet(); sh.replaceSync(SRC.css+'\n'+APP); root.adoptedStyleSheets=[sh]; }
  else { var st=el('style'); st.textContent=SRC.css+APP; root.appendChild(st); }
  var shell=q(T['01'],'.iph').cloneNode(true); root.appendChild(shell);
  var iph=shell, ar=q(shell,'.c49ar'), hd=q(ar,'.c135v');
  [].slice.call(ar.children).forEach(function(k){ if(k!==hd) k.remove(); });
  var cardbox=el('div','cardbox'), card=el('div','card'), vp=el('div','vp'); ar.appendChild(cardbox); cardbox.appendChild(card); card.appendChild(vp);
  var backBtn=q(hd,'.c131h'), backLbl=q(backBtn,'.c1h'), helpBtn=q(hd,'.c133h');

  /* ---------- state ---------- */
  var S, hist=[], timers=[], prevScr=null, prevOpen=null, onHelp=false, moveEnd=null, listeners=[];
  function fresh(){ return {scr:'wallets',wallet:null,token:null,open:false,net:null,bump:false}; }
  function snap(){ return JSON.parse(JSON.stringify(S)); }
  function later(f,ms){ timers.push(setTimeout(f,ms)); }
  function clearT(){ timers.forEach(function(t){ clearTimeout(t); clearInterval(t); }); timers=[]; }
  function go(patch,fx,keep){ if(!keep) hist.push(snap()); for(var k in patch) S[k]=patch[k]; render(fx||'none'); }
  function back(){
    if(!hist.length) return; var from=S.scr;
    if(from==='tokens'){ var k=snap(); k.scr='wallets'; hist=[]; S=k; render('pop'); return; }   /* the wallet stays connected, the selection stays */
    var w=S.wallet, bp=S.bump; S=hist.pop(); if(from==='failed'&&S.scr==='signing'&&hist.length) S=hist.pop();   /* Back from Failed passes over Confirming */
    if(S.wallet===w) S.bump=bp;   /* Back never undoes a refresh */
    render(from==='ready'&&S.scr==='tokens'?'composeb':'pop');
  }
  function reset(){ var was=S; hist=[]; S=fresh(); render(was&&was.scr!=='wallets'?'pop':'none'); }
  function num(){ return {wallets:1,tokens:S.open?3:2,ready:4,signing:5,done:6,failed:7,help:8}[S.scr]; }
  function toks(){ return WAL[S.wallet].tokens; }
  function bals(sym){ var t=toks().filter(function(x){ return x[0]===sym; })[0][1], out=Object.keys(t).map(function(n){ return [n,t[n]]; }); out.sort(function(a,b){ return b[1]-a[1]; });
    if(S.bump){   /* after Refresh: a token that could pay holds a little more on its lead network; one that could not was topped up on its smallest */
      if(out[0][1]>=TOK[sym].need) out[0]=[out[0][0],out[0][1]+TOK[sym].bump];
      else { var lo=out[out.length-1]; out[out.length-1]=[lo[0],lo[1]+TOK[sym].top]; out.sort(function(a,b){ return b[1]-a[1]; }); } }
    return out; }
  function bal(){ return bals(S.token).filter(function(x){ return x[0]===S.net; })[0][1]; }
  function needTxt(sym){ return fmt(TOK[sym].need,TOK[sym].ndp); }

  /* ---------- the header, changed in place ---------- */
  var H={};
  function head(){
    var off=S.scr==='wallets'||S.scr==='signing', lbl=S.scr==='done'?'Return':'Back', act=S.scr==='done'?'reset':'back', on=S.scr==='help';
    if(H.off!==off){ H.off=off; backBtn.classList.toggle('off',off); }
    if(H.lbl!==lbl){ H.lbl=lbl; backLbl.textContent=lbl; }
    backBtn.setAttribute('data-act',act);
    if(H.help!==on){ H.help=on; helpBtn.className=on?'c190h':'c133h'; q(helpBtn,'img').src=on?HELP_ON:HELP_OFF; helpBtn.setAttribute('data-act',on?'back':'help'); }
  }

  /* ---------- bodies ---------- */
  function bodyOf(n,cls){ var v=el('div','view'+(cls?' '+cls:''));
    [].slice.call(q(T[n],'.c49ar').children).forEach(function(k){ if(!k.classList.contains('c135v')) v.appendChild(k.cloneNode(true)); });
    qa(v,'.c143v,.c182v').forEach(function(k){ k.remove(); }); return v; }
  function done(v,foot){   /* the screens' flexible spacers become auto margins; the terms or manage line closes the body, or its room stays */
    qa(v,'.c40v').forEach(function(s){ var nx=s.nextElementSibling, pv=s.previousElementSibling;
      if(!s.parentNode.classList.contains('c71v')){ if(nx) nx.style.marginTop='auto'; else if(pv) pv.style.marginBottom='auto'; } s.remove(); });
    if(foot){ var f=el('div','foot'); f.setAttribute('data-fx','foot'); f.appendChild(FOOT[foot].cloneNode(true)); v.appendChild(f); } else v.classList.add('nofoot');
    return v; }
  function recap(v){
    var r=q(v,'.c147v'); pic(q(r,'.c51h'),IMG.w[S.wallet],26);
    q(r,'.c42h').textContent=S.wallet; q(r,'.c54v').textContent=WAL[S.wallet].addr; q(r,'.c146h').setAttribute('data-act','clearWallet'); return r; }
  function specs(v){
    qa(v,'.c161h,.c163h,.c164h').forEach(function(c){
      var k=q(c,'.c25v').textContent, val=q(c,'.c95h,.c95v,.c98v'), ic=q(c,'.c94h');
      if(k==='WALLET'){ val.textContent=S.wallet; pic(ic,IMG.w[S.wallet],18).classList.add('wl'); }
      if(k==='TOKEN'){ val.textContent=S.token; pic(ic,IMG.t[S.token],18); }
      if(k==='NETWORK'){ val.textContent=S.net; pic(ic,IMG.n[S.net],18); }
      if(k==='BALANCE') val.textContent=fmt(bal(),TOK[S.token].dp)+' '+S.token;
      if(k==='STARTED') val.textContent=TODAY;
      if(k==='NEXT CHARGE'||(k==='NEXT PAYMENT'&&S.scr!=='ready')) val.textContent=NEXT;
    }); }
  function stack(b,sym){
    var bl=bals(sym), n=bl.length, show=n>3?2:n; b.innerHTML='';
    for(var i=0;i<show;i++){ var d=el('div','c80h'+(i?' ngh600':'')); pic(d,IMG.n[bl[i][0]],22); b.appendChild(d); }
    if(n>3){ var p=q(T['02'],'.c149h').cloneNode(true); q(p,'.c65h').textContent='+'+(n-2); b.appendChild(p); } }

  function vWallets(){
    var v=bodyOf('01','w01'); q(v,'.c142v').setAttribute('data-fx','stables');
    qa(v,'.c137v').forEach(function(r){ var nm=q(r,'.c28h').textContent;
      if(WORKING.indexOf(nm)>=0) r.setAttribute('data-act','wallet:'+nm); else r.classList.add('dis');   /* the rows that do nothing here are dimmed */
      if(S.wallet===nm){ var d=DOT.cloneNode(true); d.style.marginLeft='2px'; q(r,'.c28h').parentNode.appendChild(d); } });   /* still connected after Back: it keeps the dot */
    return done(v,'terms'); }
  var rfAt=0;
  function vTokens(){
    var v=bodyOf('03'), rc=recap(v), rf=q(rc,'.c145h'), dock=q(v,'.c74v');
    dock.setAttribute('data-fx','dock'); dock.replaceChild(q(T['02'],'.c152v').cloneNode(true),q(dock,'.c152v')); q(dock,'.c152v').setAttribute('data-fx','cta');
    rf.setAttribute('data-act','refresh');   /* it dissolves in once the screen has arrived; back from Confirm details it is part of that move */
    if(prevScr!=='tokens') rfAt=prevScr==='ready'?0:Date.now()+520;
    var wait=rfAt-Date.now(); if(wait>0){ rf.classList.add('rfin'); later(function(){ rf.classList.remove('rfin'); },wait); }
    var ref=S.token||toks()[0][0]; q(qa(v,'.c136v')[1],'.c54h').textContent='need '+needTxt(ref)+(TOK[ref].dp>2?' '+ref:'')+' ≈ €'+EUR;
    var list=q(v,'.c71v > .c34v'), tExp=q(T['03'],'.c89v'), tCol=q(T['02'],'.c150v'); list.innerHTML='';
    toks().forEach(function(tk,i){
      var sym=tk[0], b=bals(sym), ok=b[0][1]>=TOK[sym].need, row;
      if(S.open&&S.token===sym){
        row=tExp.cloneNode(true); row.dataset.sym=sym; var h2=q(row,'.c156v'); h2.setAttribute('data-act','tok:'+sym); if(!ok) h2.classList.add('dimhd');
        pic(q(h2,'.c57h'),IMG.t[sym],32); q(h2,'.c28h').textContent=sym; q(h2,'.c155v').style.width='auto'; q(h2,'.c54v').textContent=TOK[sym].name;
        var nb=q(row,'.c88v'), on=q(nb,'.c157v'), off=q(nb,'.c159v'), hair=q(nb,'.c158v'), wrap=el('div','nwrap'); nb.parentNode.insertBefore(wrap,nb); wrap.appendChild(nb);
        qa(nb,'.c157v,.c159v,.c158v').forEach(function(x){ x.remove(); });
        b.forEach(function(x,j){
          var can=x[1]>=TOK[sym].need, r=(can?on:off).cloneNode(true); if(j) nb.appendChild(hair.cloneNode(true));
          pic(q(r,'.c80h'),IMG.n[x[0]],22); q(r,'.c42h').textContent=x[0];
          var rec=q(r,'.c58h'); if(j===0&&can){ if(!rec) q(r,'.c81v').appendChild(q(on,'.c58h').cloneNode(true)); } else if(rec) rec.remove();
          q(r,'.c82h').textContent=fmt(x[1],TOK[sym].dp); q(r,'.c83h').textContent=sym;
          if(S.net===x[0]){ var d=DOT.cloneNode(true); d.style.alignSelf='center'; q(r,'.c81v').appendChild(d); }
          if(can) r.setAttribute('data-act','net:'+x[0]);
          nb.appendChild(r); });
      } else {
        row=tCol.cloneNode(true); row.dataset.sym=sym; if(!ok) row.className='c151v';
        pic(q(row,'.c57h'),IMG.t[sym],32); q(row,'.c28h').textContent=sym; q(row,'.c54v').textContent=TOK[sym].name;
        var r2=q(row,'.c58h'); if((i!==0||!ok||S.token!==null)&&r2) r2.remove();   /* RECOMMENDED only while nothing is selected */
        stack(q(row,'.c67h'),sym); row.setAttribute('data-act','tok:'+sym);
      }
      list.appendChild(row); });
    return done(v); }
  function vReady(){
    var v=bodyOf('04'); recap(v);
    var p=q(v,'.c160v'), b=q(p,'.c90h');
    if(S.token==='USDC'&&S.net==='Ethereum') pic(b,PAIR0,30.5);
    else { b.classList.add('pairimg'); pic(b,IMG.t[S.token],28); var nb=el('div','nb'); pic(nb,IMG.n[S.net],14); b.appendChild(nb); }
    q(p,'.c42h').textContent=S.token+' on '+S.net; q(p,'.c91h').textContent=needTxt(S.token)+' '+S.token; q(p,'.c92h').textContent='≈ €'+EUR;
    q(p,'.c146h').setAttribute('data-act','clearPair'); specs(v);
    var c=q(v,'.c166v'); c.setAttribute('data-act','confirm'); c.setAttribute('data-fx','cta'); pic(q(c,'.c80h'),IMG.w[S.wallet],22).classList.add('wl'); q(c,'.c104h').textContent='Confirm in '+S.wallet;
    return done(v); }
  function vSigning(){
    var v=bodyOf('05'); specs(v);
    q(v,'.c112v').textContent='Approving '+needTxt(S.token)+' '+S.token+' on '+S.net;
    q(v,'.c110h img').classList.add('spin'); q(v,'.c173h').setAttribute('data-act','cancel');
    var c=q(v,'.c175v'); c.setAttribute('data-fx','cta'); c.style.justifyContent='center'; q(c,'.c72h').innerHTML='<span class="cf">Confirming<span class="dots"></span></span>';
    var n=0, dots=q(c,'.dots'); timers.push(setInterval(function(){ n=(n+1)%4; dots.textContent=['','.','..','...'][n]; },420));
    later(function(){ go({scr:'done'},'push'); },2500);   /* 2.5s (his call 2026-12-05; was 6s) */
    return done(v); }
  function vDone(){
    var v=bodyOf('06'); specs(v);
    q(v,'.c178v').textContent='Charged '+needTxt(S.token)+' '+S.token+' on '+S.net; q(v,'.c179v').textContent=(S.net!=='Solana'&&WAL[S.wallet].txe||WAL[S.wallet].tx)+' ↗ · just now';
    var rb=q(v,'.c181v'), ck=q(rb,'.c94h'); ck.style.cssText='position:absolute;left:100%;top:50%;margin:-9px 0 0 10px'; q(rb,'.c104h').appendChild(ck);   /* the label is centred; the tick hangs off it */
    rb.setAttribute('data-act','reset'); rb.setAttribute('data-fx','cta'); return done(v,'manage'); }
  function vFailed(){
    var v=bodyOf('07'); specs(v);
    q(v,'.c178v').textContent='You rejected the signature in '+S.wallet;
    var c=q(v,'.c186v'); c.setAttribute('data-act','retry'); c.setAttribute('data-fx','cta'); return done(v); }
  var ICO_COPY='<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><path d="M8 4V3a1.5 1.5 0 0 0-1.5-1.5H3A1.5 1.5 0 0 0 1.5 3v3.5A1.5 1.5 0 0 0 3 8h1"/></svg>',
      ICO_TICK='<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 6.4l2.4 2.4 4.6-5.4"/></svg>';
  function vHelp(){
    var v=bodyOf('08'); q(v,'.c197v').setAttribute('data-act','email');
    var ref=q(v,'.c164h .c98v'), b=ref.parentNode; b.style.cssText+=';flex-direction:row;align-items:center;justify-content:flex-start;gap:4px;overflow:visible';
    var cp=el('div','cpy'); cp.setAttribute('data-act','copyref'); cp.setAttribute('role','button'); cp.setAttribute('aria-label','Copy payment reference'); cp.innerHTML=ICO_COPY; b.appendChild(cp);
    return done(v); }
  var VIEWS={wallets:vWallets,tokens:vTokens,ready:vReady,signing:vSigning,done:vDone,failed:vFailed,help:vHelp};

  /* ---------- moves ---------- */
  function fxs(v){ var o={}; qa(v,'[data-fx]').forEach(function(e){ o[e.getAttribute('data-fx')]=e; }); return o; }
  function tr(e,css){ e.style.transition=css; }
  function clean(list){ list.forEach(function(e){ if(!e) return; ['transition','transform','translate','opacity','zIndex','boxShadow'].forEach(function(p){ e.style[p]=''; }); }); }
  function decoded(v,f){ var done1=false, go1=function(){ if(!done1){ done1=true; f(); } };
    Promise.all(qa(v,'img').map(function(i){ return i.decode?i.decode().catch(function(){}):0; })).then(go1); setTimeout(go1,120); }
  function fadeShadow(e,c){ var s=getComputedStyle(e).boxShadow; if(s&&s!=='none'){ tr(e,(e.style.transition?e.style.transition+',':'')+'box-shadow .36s '+c); e.style.boxShadow=s.replace(/rgba?\(([^,]+),([^,]+),([^,)]+)[^)]*\)/g,'rgba($1,$2,$3,0)'); } }
  /* a body pushed in from the right (dir 1) or the left (-1); what stays put is held by an equal and opposite move */
  function slide(O,N,dir){
    var W=vp.offsetWidth, a=fxs(O), b=fxs(N), DROP=function(d){ return 'translateY('+(d.offsetHeight+79)+'px)'; }, moved=[];
    N.style.transform='translateX('+(dir*W)+'px)'; vp.appendChild(N);
    Object.keys(b).forEach(function(k){ if(k==='cta'&&b.dock) return; b[k].style.translate=(-dir*W)+'px 0'; moved.push(b[k]); });
    if(b.dock&&!a.dock) b.dock.style.transform=DROP(b.dock);
    if(b.cta&&!b.dock) b.cta.style.opacity='0';   /* the bottom button: its new styling dissolves in over the old one, which stays put */
    ['stables','foot'].forEach(function(k){ if(b[k]&&!a[k]) b[k].style.opacity='0'; });
    var end=function(){ moveEnd=null; O.remove(); clean([N].concat(moved)); };
    moveEnd=end;
    later(end,700);   /* whatever happens to the frames, the move ends */
    decoded(N,function(){ if(moveEnd!==end) return; void N.offsetWidth; setTimeout(function(){ if(moveEnd!==end) return;
      var M='.36s '+STD;
      tr(O,'transform '+M); tr(N,'transform '+M); O.style.transform='translateX('+(-dir*W)+'px)'; N.style.transform='none';
      Object.keys(a).forEach(function(k){ if(k==='cta'&&a.dock) return; var e=a[k]; tr(e,'translate '+M+',opacity '+M); e.style.translate=(dir*W)+'px 0'; if((k==='stables'||k==='foot')&&!b[k]) e.style.opacity='0'; });
      moved.forEach(function(e){ tr(e,'translate '+M+',opacity '+M+',transform '+M); e.style.translate='0px 0'; e.style.opacity=''; });
      if(b.dock&&!a.dock) b.dock.style.transform='none';
      if(a.dock&&!b.dock){ a.dock.style.transition='translate '+M+',transform .24s cubic-bezier(.4,0,.8,.6)'; a.dock.style.transform=DROP(a.dock); }
      if(b.cta&&!b.dock){ tr(b.cta,'translate '+M+',opacity '+M); b.cta.style.opacity='1'; }
      if(a.cta&&!a.dock){ if(b.cta) fadeShadow(a.cta,STD); else a.cta.style.opacity='0'; }
      later(end,400); },20); });
  }
  /* Select network <-> Confirm details: the wallet line stays; the list is pushed out and the details pushed in; the dock drops
     out through the bottom while its button dissolves into Confirm; the signature line rises from below, behind the dock */
  function compose(O,N,fwd){
    var tokV=fwd?O:N, rdyV=fwd?N:O, W=vp.offsetWidth, c=fwd?STD:REV, M='.36s '+c;
    var tokParts=qa(tokV,'.c71v > *').filter(function(k){ return !k.classList.contains('c147v')&&k!==q(tokV,'.c71v > .c136v'); });
    var rdyParts=qa(rdyV,'.c48v > *').filter(function(k){ return !k.classList.contains('c147v')&&k!==q(rdyV,'.c48v > .c136v')&&!k.classList.contains('c165v')&&!k.classList.contains('c166v'); });
    var sig=q(rdyV,'.c165v'), rf=q(tokV,'.c145h'), dock=q(tokV,'.c74v'), tcta=q(dock,'.c152v'), rcta=q(rdyV,'.c166v'), D=dock.offsetHeight+79||143;
    var hold=[q(N,'.c136v'),q(N,'.c147v')]; hold.forEach(function(k){ k.style.opacity='0'; });   /* the new wallet line waits under the old one */
    dock.style.zIndex='3'; sig.style.zIndex='1'; rcta.style.zIndex='4';   /* the Confirm button stays over the dock either way */
    var set=function(e,t,o){ e.style.transform=t; if(o!=null) e.style.opacity=o; };
    if(fwd){ rdyParts.forEach(function(k){ set(k,'translateX('+W+'px)'); }); set(sig,'translateY(110px)',0); rcta.style.opacity='0'; }
    else { tokParts.forEach(function(k){ set(k,'translateX(-'+W+'px)'); }); rf.classList.remove('rfin'); rf.style.transition='none'; rf.style.opacity='0'; set(dock,'translateY('+D+'px)'); set(tcta,'translateY(-'+D+'px)',0); }
    vp.appendChild(N);
    var all=tokParts.concat(rdyParts,[sig,dock,tcta,rcta,rf]);
    var end=function(){ moveEnd=null; O.remove(); clean(all.concat(hold)); };
    moveEnd=end; void N.offsetWidth;
    later(function(){
      tokParts.concat(rdyParts,[sig]).forEach(function(k){ tr(k,'transform '+M+',opacity '+M); });
      if(fwd){ tokParts.forEach(function(k){ set(k,'translateX(-'+W+'px)'); }); rdyParts.forEach(function(k){ set(k,'none'); }); set(sig,'none',1);
        tr(rcta,'opacity '+M); rcta.style.opacity='1';
        var dk='transform .24s cubic-bezier(.4,0,.8,.6)'; tr(dock,dk); tr(tcta,dk); set(dock,'translateY('+D+'px)'); set(tcta,'translateY(-'+D+'px)');
        tr(rf,'opacity .36s '+c); rf.style.opacity='0'; }
      else { rdyParts.forEach(function(k){ set(k,'translateX('+W+'px)'); }); tokParts.forEach(function(k){ set(k,'none'); }); set(sig,'translateY(110px)',0);
        tr(rcta,'opacity '+M); rcta.style.opacity='0'; tr(rf,'opacity .36s cubic-bezier(.8,0,.6,1)'); rf.style.opacity='1';
        var du='transform .24s cubic-bezier(.2,.4,.6,1) .12s'; tr(dock,du); tr(tcta,du+',opacity '+M); set(dock,'none'); set(tcta,'none',1); }   /* its drop, backwards: last to move, slowing into place */
    },20);
    later(end,440);
  }
  /* Support is printed on the back of the card: it turns over, and back */
  function flip(v,toHelp){
    var nc=el('div','card'), nv=el('div','vp'), oc=card; nc.appendChild(nv); nv.appendChild(v);
    nc.style.transform='rotateY('+(toHelp?-180:180)+'deg)'; cardbox.appendChild(nc); card=nc; vp=nv;
    var end=function(){ moveEnd=null; oc.remove(); nc.classList.remove('turning'); nc.style.transform=''; };
    moveEnd=end; void nc.offsetWidth;
    later(function(){ oc.classList.add('turning'); nc.classList.add('turning'); oc.style.transform='rotateY('+(toHelp?180:-180)+'deg)'; nc.style.transform='rotateY(0deg)'; },20);
    later(end,600);
  }
  function unfold(w){ var h=w.offsetHeight; w.style.height='0px'; w.classList.add('shut'); void w.offsetWidth; w.classList.add('anim'); w.style.height=h+'px'; w.classList.remove('shut');
    later(function(){ w.classList.remove('anim'); w.style.height=''; },340); }
  function fold(nb,afterRow){ var w=el('div','nwrap nclose'); w.appendChild(nb); afterRow.parentNode.insertBefore(w,afterRow.nextSibling);
    w.style.height=w.offsetHeight+'px'; void w.offsetWidth; w.classList.add('anim'); w.style.height='0px'; w.classList.add('shut'); later(function(){ w.remove(); },340); }
  function fadeOut(e,parent,before){ e.classList.add('fade'); parent.insertBefore(e,before||null); void e.offsetWidth; e.style.opacity='0'; later(function(){ e.remove(); },340); }
  function fadeIn(e){ e.classList.add('fade'); e.style.opacity='0'; void e.offsetWidth; e.style.opacity=''; later(function(){ e.classList.remove('fade'); },340); }
  function openFx(h2,sym,isRec){   /* RECOMMENDED is wiped away from the dot outwards; the row's network logos dissolve */
    if(isRec){ var w=el('span','wipe'); w.appendChild(REC.cloneNode(true)); var dt=q(h2,'.c144h'); dt.parentNode.insertBefore(w,dt.nextSibling);
      w.style.marginLeft='-14px'; w.style.clipPath='inset(0 0 0 0)'; void w.offsetWidth; w.style.clipPath='inset(0 0 0 100%)'; w.style.opacity='0'; later(function(){ w.remove(); },340); }
    var s=el('div','c67h'); stack(s,sym); fadeOut(s,h2,q(h2,'.c6h'));
  }
  function foldFx(row){
    var rec=q(row,'.c58h'); if(rec){ var w=el('span','wipe'); rec.parentNode.insertBefore(w,rec); w.appendChild(rec);
      w.style.clipPath='inset(0 0 0 100%)'; w.style.opacity='0'; void w.offsetWidth; w.style.clipPath='inset(0 0 0 0)'; w.style.opacity='1'; later(function(){ w.parentNode.insertBefore(rec,w); w.remove(); },340); }
    var s=q(row,'.c67h'); if(s) fadeIn(s);
  }
  function refreshFx(){   /* one button for the whole wallet: it loads (900ms), then every balance switches to the wallet's other set */
    var v=q(vp,'.view'); if(!v||v.dataset.busy) return; v.dataset.busy='1';
    var rf=q(v,'.c145h'); if(rf) rf.classList.add('busy');
    qa(v,'.c89v .c84h').forEach(function(c){ var sk=el('span','skel'); sk.style.width=c.offsetWidth+'px'; c.classList.add('skl'); c.appendChild(sk); });
    later(function(){
      var name=function(r){ return q(r,'.c42h').textContent; }, rowsOf=function(b){ return b?qa(b,'.c157v,.c159v'):[]; }, list=function(){ return qa(vp,'.view .c71v > .c34v > [data-sym]'); };
      var pos={}, off={}, dim={}, h0=q(vp,'.view .c89v .c156v'), wasDim=h0?h0.classList.contains('dimhd'):null;
      rowsOf(q(vp,'.view .c89v .c88v')).forEach(function(r){ pos[name(r)]=r.offsetTop; off[name(r)]=r.classList.contains('c159v'); });
      list().forEach(function(r){ dim[r.dataset.sym]=r.classList.contains('c151v'); });
      var patch={bump:!S.bump};
      if(S.net&&S.token){ S.bump=!S.bump; var bn=bals(S.token).filter(function(x){ return x[0]===S.net; })[0]; S.bump=!S.bump; if(!bn||bn[1]<TOK[S.token].need) patch.net=null; }
      go(patch,'none',true);
      var EZ=STD;
      qa(vp,'.view .c89v .c84h').forEach(fadeIn);
      list().forEach(function(r){ var k=r.dataset.sym, d=r.classList.contains('c151v'); if(r.classList.contains('c89v')||!(k in dim)||dim[k]===d) return;   /* closed rows that changed sides dissolve */
        r.style.opacity=dim[k]?'.55':'1'; void r.offsetWidth; r.style.transition='opacity .4s cubic-bezier(.4,0,.2,1)'; r.style.opacity=d?'.55':'1'; later(function(){ r.style.transition=''; r.style.opacity=''; },460); });
      var nb=q(vp,'.view .c89v .c88v'), rows=rowsOf(nb), hdr=q(vp,'.view .c89v .c156v'), rec=nb?q(nb,'.c58h'):null, moved=false;
      var nowDim=hdr?hdr.classList.contains('dimhd'):null, flp=hdr&&wasDim!==null&&wasDim!==nowDim;
      rows.forEach(function(r){ var k=name(r), dy=(pos[k]!=null?pos[k]:r.offsetTop)-r.offsetTop, o=r.classList.contains('c159v');
        if(k in off&&off[k]!==o){ r.style.opacity=off[k]?'.45':'1'; void r.offsetWidth; r.style.transition='opacity .32s '+EZ; r.style.opacity=o?'.45':'1'; }
        if(dy){ moved=true; r.style.transform='translateY('+dy+'px)'; r.style.background='#fdfcfb'; r.style.zIndex=dy>0?'2':'1'; } });
      if(flp) hdr.classList.toggle('dimhd',wasDim);
      if(moved&&rec){ rec.classList.add('fade'); rec.style.opacity='0'; }
      if(nb) void nb.offsetWidth;
      if(!moved&&!flp){ later(function(){ rows.forEach(function(r){ r.style.transition=''; r.style.opacity=''; }); },360); return; }
      later(function(){ rows.forEach(function(r){ r.style.opacity=''; r.style.transition=r.style.transform?'transform .46s '+EZ:''; if(r.style.transform) r.style.transform='translateY(0)'; }); if(flp) hdr.classList.toggle('dimhd',nowDim); },420);
      later(function(){ if(rec) rec.style.opacity='1'; },720);
      later(function(){ rows.forEach(function(r){ r.style.transition=''; r.style.transform=''; r.style.zIndex=''; r.style.background=''; }); if(rec){ rec.classList.remove('fade'); rec.style.opacity=''; } },1240);
    },900);
  }
  function resetWhite(){   /* from Success: the whole screen dissolves to white, and Select wallet dissolves back out of it */
    if(q(iph,'.wash')) return; var w=el('div','wash'); iph.appendChild(w); void w.offsetWidth; w.classList.add('on');
    setTimeout(function(){
      hist=[]; S=fresh(); render('none');
      setTimeout(function(){ w.classList.add('out'); w.classList.remove('on'); setTimeout(function(){ w.remove(); },580); },140);
    },500);
  }
  function render(fx){
    if(moveEnd) moveEnd();
    var old=q(vp,'.view'), oldBox=(prevScr==='tokens'&&old)?q(old,'.c89v .c88v'):null;
    clearT(); head(); var v=VIEWS[S.scr]();
    if(S.scr==='help'&&!onHelp){ onHelp=true; flip(v,true); }
    else if(onHelp&&S.scr!=='help'){ onHelp=false; flip(v,false); }
    else if(!old||fx==='none'){ vp.innerHTML=''; vp.appendChild(v); }
    else if(fx==='compose'||fx==='composeb') compose(old,v,fx==='compose');
    else slide(old,v,fx==='pop'?-1:1);
    if(fx==='none'&&prevScr==='tokens'&&S.scr==='tokens'){   /* a token opened, folded or switched: the lists move, the screen does not */
      var now=S.open?S.token:null, recSym=toks()[0][0], rr=q(v,'.c71v > .c34v > .c150v[data-sym="'+recSym+'"]');
      if(now&&now!==prevOpen){ var w=q(v,'.c89v .nwrap'); if(w) unfold(w); var h2=q(v,'.c89v .c156v'); if(h2) openFx(h2,now,prevOpen===null&&now===recSym); }
      if(rr&&prevOpen===null&&now&&now!==recSym) fadeOut(REC.cloneNode(true),q(rr,'.c59v'));   /* another token chosen: RECOMMENDED dissolves out */
      if(rr&&prevOpen&&prevOpen!==recSym&&now===null){ var l2=q(rr,'.c58h'); if(l2) fadeIn(l2); }   /* deselected: it dissolves back in */
      if(prevOpen&&prevOpen!==now&&oldBox){ var row=q(v,'.c71v > .c34v > [data-sym="'+prevOpen+'"]'); if(row){ fold(oldBox,row); foldFx(row); } }
    }
    prevScr=S.scr; prevOpen=S.open?S.token:null;
    var ex=q(v,'.c71v > .c34v > .c89v'); if(ex){ var l=ex.parentNode, over=ex.offsetTop+ex.offsetHeight-l.offsetTop-l.clientHeight+10; if(over>0) l.scrollTop=over; }
    listeners.forEach(function(f){ f(num()); });
  }

  /* ---------- taps inside the phone ---------- */
  root.addEventListener('click',function(e){
    var t=e.target.closest?e.target.closest('[data-act]'):null; if(!t||t.classList.contains('off')) return;
    var a=t.getAttribute('data-act'), i=a.indexOf(':'), k=i<0?a:a.slice(0,i), val=i<0?'':a.slice(i+1);
    if(k==='back') back();
    else if(k==='reset'){ if(S.scr==='done') resetWhite(); else reset(); }
    else if(k==='help') go({scr:'help'});
    else if(k==='wallet'){ if(val===S.wallet) go({scr:'tokens'},'push'); else go({scr:'tokens',wallet:val,token:null,open:false,net:null,bump:false},'push'); }
    else if(k==='clearWallet') reset();
    else if(k==='tok'){ if(S.token===val) go({token:null,open:false,net:null}); else go({token:val,open:true,net:null}); }
    else if(k==='refresh') refreshFx();
    else if(k==='net'){ S.net=val; go({scr:'ready',open:false},'compose'); }
    else if(k==='clearPair') go({scr:'tokens',token:null,net:null,open:false},'composeb');
    else if(k==='confirm') go({scr:'signing'},'push');
    else if(k==='cancel') go({scr:'failed'},'push');
    else if(k==='retry'){ if(hist.length&&hist[hist.length-1].scr==='signing') S=hist.pop(); else S.scr='signing'; render('pop'); }
    else if(k==='email') email(t);
    else if(k==='copyref'){ try{ if(navigator.clipboard) navigator.clipboard.writeText(q(t.parentNode,'.c98v').textContent).catch(function(){}); }catch(err){}
      if(!t.classList.contains('done')){ t.classList.add('done'); t.innerHTML=ICO_TICK; later(function(){ t.classList.remove('done'); t.innerHTML=ICO_COPY; },1400); } }
  });
  function email(b){
    if(b.classList.contains('busy')) return; b.classList.add('busy','fly');
    var lab=q(b,'.c104h'), plane=q(b,'.c129h'); lab.classList.add('lbl');
    later(function(){ plane.remove(); lab.textContent='Emailed'; },2000);   /* the loop ends; the plane's slot goes with it, so the word sits dead centre (live cxd timings) */
    later(function(){ if(S.scr==='help') back(); },2700);
  }
  /* a jump from the list: the happy path up to that state, selection reset; it slides the way the flow goes */
  function preset(n){
    var s=fresh(); if(n===1) return s; s.wallet='MetaMask'; s.scr='tokens'; if(n===2) return s;
    s.token='USDC'; s.open=true; if(n===3) return s;
    s.open=false; s.net='Solana'; s.scr={4:'ready',5:'signing',6:'done',7:'failed'}[n]; return s;
  }
  function jump(n){
    if(n===8){ if(S.scr!=='help') go({scr:'help'}); return; }
    var cur=num(), upto=n===7?5:n-1; hist=[]; for(var i=1;i<=upto;i++) hist.push(preset(i));
    S=preset(n); render(onHelp||n===cur?'none':((cur===3&&n===4)?'compose':((cur===4&&n===3)?'composeb':(n>cur?'push':'pop'))));
  }
  S=fresh(); render('none');

  /* ---------- the screen's size: 367 wide on the page, less where the column is narrower ---------- */
  function size(){ var w=stage.clientWidth; if(w) stage.style.setProperty('--k',(w/402).toFixed(5)); }
  size(); if(window.ResizeObserver) new ResizeObserver(size).observe(stage); else window.addEventListener('resize',size);

  /* =================== beside the screen: the states, the control, and the run =================== */
  var list=box.querySelector('.cfp-list'), sb=box.querySelector('.cfp-sb');
  var rows=qa(list,'.cfp-row').map(function(b){ return [b,b.getAttribute('data-s').split(' ').map(Number),+b.getAttribute('data-go')]; });
  var hl=el('i','cfp-hl'); list.insertBefore(hl,list.firstChild);
  var hT=0, mode='wait', LT=[], dot=null, refreshed=false, started=false, onStage=false, tries=0;   /* wait, playing, hold, away, driving, done */
  function goRow(r){ if(r[1].indexOf(num())<0) jump(r[2]); }
  rows.forEach(function(r){
    r[0].addEventListener('click',function(){ drive(); goRow(r); });
    /* a mouse over a state holds the run there: the screen moves to it; off the list, the run plays on */
    r[0].addEventListener('pointerenter',function(e){ if(e.pointerType!=='mouse') return; hold(); clearTimeout(hT); hT=setTimeout(function(){ goRow(r); },140); });
  });
  function light(){ var k=num(), cur=null;
    rows.forEach(function(x){ var o=x[1].indexOf(k)>=0; x[0].classList.toggle('on',o); if(o) cur=x[0]; });
    if(cur){ hl.style.transform='translateY('+cur.offsetTop+'px)'; hl.style.height=cur.offsetHeight+'px'; } }
  listeners.push(light); light(); window.addEventListener('resize',light);
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(light);

  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function lt(f,ms){ LT.push(setTimeout(f,ms)); }
  function lclear(){ LT.forEach(clearTimeout); LT=[]; }
  /* the ghost of a thumb: it fades in on its way from the lower right, always the same short distance at the same speed, then the tap's pulse */
  var GLIDE=620, DIST=78;
  function at(x,y,k){ return 'translate('+x+'px,'+y+'px) scale('+k+')'; }
  function ghostOff(){ if(dot){ dot.getAnimations().forEach(function(a){ a.cancel(); }); dot.remove(); dot=null; } }
  function finger(t){
    ghostOff(); var r=t.getBoundingClientRect(), s=stage.getBoundingClientRect();
    var x=r.left+r.width/2-s.left, y=r.top+r.height/2-s.top, dx=x-s.width*0.72, dy=y-s.height*0.8, d=Math.hypot(dx,dy);
    if(d<1){ dx=-0.6; dy=-0.8; d=1; }
    var x0=x-dx/d*DIST, y0=y-dy/d*DIST, g=dot=el('i','cfp-tap'); stage.appendChild(g);
    if(t.closest&&t.closest('[data-act="confirm"]')) g.classList.add('lt');   /* light on the dark Confirm button, as on the v4 proto (his call) */
    g.animate([{transform:at(x0,y0,.8),opacity:0},{opacity:.7,offset:.55},{transform:at(x,y,.85),opacity:.85}],{duration:GLIDE,easing:'cubic-bezier(.25,.1,.25,1)',fill:'forwards'})
      .onfinish=function(){ if(dot!==g) return; if(mode!=='playing'){ ghostOff(); return; }
        g.animate([{transform:at(x,y,.85),opacity:.85},{transform:at(x,y,1),opacity:1,offset:.2},{transform:at(x,y,1.35),opacity:0}],{duration:750,easing:'cubic-bezier(.2,.7,.2,1)',fill:'forwards'})
          .onfinish=function(){ if(dot===g) ghostOff(); }; };
  }
  function shown(k){ var b=k.getBoundingClientRect(); return b.width>0&&b.height>0; }
  function find(sel,last,ok){ var all=qa(root,'.view '+sel+', .c135v '+sel).filter(function(k){ return shown(k)&&(!ok||ok(k)); }); return (last?all[all.length-1]:all[0])||null; }
  function tap(t,wait,then){   /* show the ghost, then tap; a mouse arriving in between cancels the tap with the rest */
    if(!t){ if(++tries>20){ finish(); return; } lt(step,400); return; } tries=0;
    finger(t); lt(function(){ if(mode!=='playing') return; t.click(); lt(then||step,wait); },GLIDE+60);
  }
  var payable=function(k){ return !k.classList.contains('dimhd')&&!k.classList.contains('c151v'); };
  function step(){   /* one action from wherever the flow stands, with whatever is selected; then the next */
    lclear(); if(mode!=='playing') return; var k=num();
    if(k===1) tap(find('[data-act^="wallet:"]'),1900);
    else if(k===2){ if(!refreshed){ refreshed=true; tap(find('[data-act="refresh"]'),1700); } else tap(find('[data-act^="tok:"]',false,payable),1500); }
    else if(k===3){ var nt=find('[data-act^="net:"]'); tap(nt||find('[data-act^="tok:"]',false,payable),nt?2600:1500); }
    else if(k===4) tap(find('[data-act="confirm"]'),400);
    else if(k===5) lt(step,300);   /* signing moves on by itself */
    else if(k===6) lt(function(){ tap(find('[data-act="reset"]',true),1400,finish); },2600);   /* Return at the bottom, not in the header */
    else if(k===7) tap(find('[data-act="retry"]'),600);
    else if(k===8) tap(find('[data-act="back"]'),1200);
  }
  function play(fresh1){ idleOff(); mode='playing'; refreshed=!fresh1; label(); lclear(); step(); }
  function hold(){ if(mode!=='playing') return; mode='hold'; lclear(); ghostOff(); label(); }
  function unhold(){ if(mode!=='hold') return; mode='playing'; label(); lt(step,500); }
  function drive(){ if(mode==='done'||mode==='driving') return; mode='driving'; lclear(); ghostOff(); label(); }
  function finish(){ mode='done'; lclear(); label(); idleOn(); }
  list.addEventListener('pointerleave',function(e){ if(e.pointerType!=='mouse') return; clearTimeout(hT); if(!onStage) unhold(); });
  stage.addEventListener('pointerenter',function(e){ if(e.pointerType!=='mouse') return; onStage=true; hold(); });
  stage.addEventListener('pointerleave',function(e){ if(e.pointerType!=='mouse') return; onStage=false; unhold(); });
  /* a real tap on the screen hands it over (the run's own taps are clicks, not presses) */
  stage.addEventListener('pointerdown',function(e){ if(!e.isTrusted) return; idleOff(); if(mode==='wait') started=true; if(mode!=='done'){ mode='playing'; drive(); } },true);
  new IntersectionObserver(function(es){ var inView=es[0].isIntersecting;
    if(inView&&!started){ started=true; if(!reduce) setTimeout(function(){ if(mode==='wait') play(true); },900); else { mode='driving'; label(); } }
    else if(inView&&mode==='away'){ mode='playing'; label(); lt(step,400); }
    else if(!inView&&mode==='playing'){ mode='away'; lclear(); ghostOff(); } },{threshold:0.5}).observe(stage);

  /* ---------- the control: Playing, On hold, Resume, Replay ---------- */
  var ICO={
    playing:'<i class="cfp-dot"></i>',
    hold:'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><rect x="2.2" y="1.5" width="2.6" height="9" rx="1"/><rect x="7.2" y="1.5" width="2.6" height="9" rx="1"/></svg>',
    driving:'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 1.6v8.8a.7.7 0 0 0 1.05.6l7.3-4.4a.7.7 0 0 0 0-1.2L3.55 1A.7.7 0 0 0 2.5 1.6z"/></svg>',
    done:'<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.2 6a3.8 3.8 0 1 0 1.2-2.8"/><path d="M2.2 1.6v2.2h2.2"/></svg>'};
  var LBL={playing:'Playing',hold:'On hold',driving:'Resume',done:'Replay'};
  function label(){ var m=mode==='wait'||mode==='away'?'playing':mode; sb.innerHTML=ICO[m]+'<span>'+LBL[m]+'</span>'; sb.dataset.m=m; }
  sb.addEventListener('click',function(){
    if(mode==='playing'||mode==='hold'||mode==='wait'||mode==='away'){ started=true; mode='playing'; drive(); }
    else if(mode==='driving') play(false);   /* from where they left it, with their selections */
    else if(mode==='done'){ if(num()!==1) jump(1); idleOff(); mode='playing'; refreshed=false; label(); lclear(); lt(step,900); } });
  label();
  function fit(){   /* one width for every label, the widest, so the control never changes size */
    sb.style.width=''; var w=0, keep=sb.innerHTML;
    Object.keys(LBL).forEach(function(m){ sb.innerHTML=ICO[m]+'<span>'+LBL[m]+'</span>'; w=Math.max(w,sb.getBoundingClientRect().width); });
    sb.innerHTML=keep; if(w) sb.style.width=Math.ceil(w)+'px'; }
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(fit); else fit(); window.addEventListener('resize',fit);

  /* ---------- after the run: a ripple waits on the first wallet until the first tap ---------- */
  var idle=null, idleT=0;
  function idleOn(t){ clearTimeout(idleT); if(mode!=='done') return;
    var w=find('[data-act^="wallet:"]'), b=w&&w.getBoundingClientRect();
    if(num()!==1||!b||q(iph,'.wash')){ if((t||0)<40) idleT=setTimeout(function(){ idleOn((t||0)+1); },150); return; }
    var s=stage.getBoundingClientRect(); if(!idle){ idle=el('i','cfp-idle'); stage.appendChild(idle); }
    idle.style.left=(b.left+b.width/2-s.left)+'px'; idle.style.top=(b.top+b.height/2-s.top)+'px'; }
  function idleOff(){ clearTimeout(idleT); if(idle){ idle.remove(); idle=null; } }
  listeners.push(function(n){ if(idle&&n!==1) idleOff(); });
  window.addEventListener('resize',function(){ if(idle) idleOn(); });

  /* ---------- over the screen, the mouse is a purple circle ---------- */
  var cur=null;
  stage.addEventListener('pointermove',function(e){ if(e.pointerType!=='mouse') return; host.classList.add('nocur');
    if(!cur){ cur=el('i','cfp-cur'); stage.appendChild(cur); }
    var s=stage.getBoundingClientRect(); cur.style.transform='translate('+(e.clientX-s.left)+'px,'+(e.clientY-s.top)+'px)';
    var cf=qa(root,'.view [data-act="confirm"]').filter(shown)[0], b=cf&&cf.getBoundingClientRect();
    cur.classList.toggle('lt',!!b&&e.clientX>=b.left&&e.clientX<=b.right&&e.clientY>=b.top&&e.clientY<=b.bottom); });   /* light over the dark Confirm button */
  stage.addEventListener('pointerleave',function(){ if(cur){ cur.remove(); cur=null; } });
  stage.addEventListener('pointerdown',function(e){ if(e.pointerType!=='mouse'||!cur) return; cur.classList.remove('press'); void cur.offsetWidth; cur.classList.add('press'); });
})();
