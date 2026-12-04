(function(){
var XY={0:[262,45],1:[262,141],2:[262,237],3:[262,343],5:[562,45],r:[417,293]};
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.ex--retinoid-pathway').forEach(function(fig){
var svg=fig.querySelector('[data-rp-svg]');if(!svg)return;var P=JSON.parse(svg.dataset.rp);svg.classList.add('js');
var out=fig.querySelector('[data-rp-out]'),btns=fig.querySelectorAll('[data-rp]'),dot=svg.querySelector('.rp-dot'),timers=[];
function q(s){return svg.querySelector(s)}
function mv(p){dot.style.transform='translate('+p[0]+'px,'+p[1]+'px)'}
function meter(k,v,m){var el=fig.querySelector('[data-rp-m="'+k+'"]');el.dataset.v=v;el.querySelectorAll('i').forEach(function(i,j){i.classList.toggle('is-maybe',!!m&&j==m-1)})}
function pick(id){var d=P[id];timers.forEach(clearTimeout);timers=[];
 btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.rp==id)});
 svg.dataset.sel=id;svg.querySelectorAll('.is-lit').forEach(function(e){e.classList.remove('is-lit')});
 out.textContent=d.t;fig.querySelector('[data-rp-steps]').textContent=d.steps;
 fig.querySelector('[data-rp-sw]').textContent=d.sw;fig.querySelector('[data-rp-iw]').textContent=d.iw;fig.querySelector('[data-rp-rx]').textContent=d.rx;
 meter('s',d.sv,d.sm);meter('i',d.iv,d.im);
 var seq=[];d.n.forEach(function(n,i){seq.push(function(){q('[data-n="'+n+'"]').classList.add('is-lit');mv(XY[n])});if(d.s[i])seq.push(function(){q('[data-s="'+d.s[i]+'"]').classList.add('is-lit')})});
 seq.push(function(){mv(XY.r);q('.rp-nuc').classList.add('is-lit')});
 seq.push(function(){svg.querySelectorAll('.rp-out').forEach(function(o){o.classList.add('is-lit')})});
 if(still){dot.style.transition='none';seq.forEach(function(f){f()});return}
 dot.style.transition='none';mv(XY[d.n[0]]);dot.getBoundingClientRect();dot.style.transition='';
 seq.forEach(function(f,i){timers.push(setTimeout(f,i*550))})}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.rp)})});
var first=svg.dataset.sel||'rol';
if('IntersectionObserver'in window&&!still){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();pick(first)}},{threshold:.3});io.observe(svg);
 /* show the full route until it scrolls into view */
 P[first].n.forEach(function(n){q('[data-n="'+n+'"]').classList.add('is-lit')});P[first].s.forEach(function(s){q('[data-s="'+s+'"]').classList.add('is-lit')});q('.rp-nuc').classList.add('is-lit');svg.querySelectorAll('.rp-out').forEach(function(o){o.classList.add('is-lit')});mv(XY.r)}
else pick(first);
})})();
