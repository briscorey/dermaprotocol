(function(){
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.ex--results-timeline').forEach(function(fig){
var svg=fig.querySelector('[data-tl-svg]');if(!svg)return;
var D={};JSON.parse(svg.dataset.tl).forEach(function(it){D[it.id]=it});
svg.classList.add('js');fig.classList.add('tl-js');
var sel=fig.querySelector('[data-tl-sel]'),rng=fig.querySelector('[data-tl-range]'),wk=fig.querySelector('[data-tl-wk]'),
 out=fig.querySelector('[data-tl-out]'),doc=fig.querySelector('[data-tl-doc]'),play=fig.querySelector('[data-tl-play]'),
 mk=fig.querySelector('[data-tl-mk]'),mkl=mk.querySelector('path'),mkt=mk.querySelector('text'),cur=D[svg.dataset.sel]||D.retinol,timer=null,sum=fig.querySelector('[data-tl-sum]'),
 cell=fig.querySelector('[data-tl-cell]'),csq=cell&&cell.firstElementChild,cwk=fig.querySelector('[data-tl-cyc]'),axg=fig.querySelector('[data-tl-ax]');
function txt(n){var it=cur,h=[],next=null;
 it.rows.forEach(function(r){var e=Math.max(r.b,r.c||0);if(r.a<n&&n<=e)h.push(r.r);else if(r.a>=n&&(!next||r.a<next.a))next=r});
 var s='Week '+n+(n>=13?' (about month '+Math.round(n/4.35)+')':'')+': ';
 if(it.grid&&n<=12)s+=(it.grid[n-1]?it.grid[n-1]+' retinol nights this week. ':'');
 if(h.length)return s+h.join(' ');
 if(next)return s+'nothing new is expected yet; that is normal. Next: '+next.l.toLowerCase()+', from about week '+(Math.floor(next.a)+1)+'.';
 return s+'the page describes no further stage here. Keep going if it suits you.'}
/* a skin cell's trip from the base to the surface: roughly 8 weeks, then a new one starts */
function renew(n){if(!cell)return;var k=(n-1)%8+1,p=k/8;
 cell.style.transform='translate(0,'+(-88*p).toFixed(1)+'px)';csq.style.transform='scale('+(1+.35*p).toFixed(2)+','+(1-.55*p).toFixed(2)+')';
 cwk.textContent=k+(k==1?' week':' weeks')}
function at(n,quiet){n=+n;rng.value=n;wk.textContent=n;var x=40+n*20;
 mk.style.transform='translate('+x+'px,0)';mkt.textContent='Week '+n;
 mkt.setAttribute('text-anchor',x<80?'start':x>520?'end':'middle');mkt.setAttribute('x',x<80?-6:x>520?6:0);
 out.textContent=txt(n);renew(n)}
function show(id){cur=D[id];svg.dataset.sel=id;svg.setAttribute('viewBox','0 0 600 '+cur.h);
 svg.querySelectorAll('.tl-item').forEach(function(g){g.classList.remove('is-on')});
 var g=svg.querySelector('.tl-item[data-id="'+id+'"]');g.getBoundingClientRect();g.classList.add('is-on');
 mkl.setAttribute('d','M0 34V'+cur.ax);if(axg)axg.setAttribute('transform','translate(0 '+cur.ax+')');doc.textContent=cur.doc;sum.hidden=false;sum.textContent='From the '+cur.src+': '+cur.sum;at(rng.value)}
function stop(){clearInterval(timer);timer=null;out.setAttribute('aria-live','polite');play.setAttribute('aria-pressed','false');play.textContent='Play weeks'}
function run(){if(timer){stop();return}var n=+rng.value>=26?1:+rng.value;out.setAttribute('aria-live','off');play.setAttribute('aria-pressed','true');play.textContent='Pause';at(n,1);
 timer=setInterval(function(){n++;if(n>26){stop();at(26);return}at(n)},still?400:260)}
sel.addEventListener('change',function(){stop();show(sel.value)});
rng.addEventListener('input',function(){stop();at(rng.value)});
play.addEventListener('click',run);
show(cur.id);
if(!still&&'IntersectionObserver'in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();rng.value=1;run()}},{threshold:.4});io.observe(svg)}
})})();
