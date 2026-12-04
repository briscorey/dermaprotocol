(function(){
/* Six molecules travel the chosen product's route. At each conversion step some drop out (only part is converted),
   so products that need more steps deliver fewer molecules to the receptor, later: gentler and slower. Illustrative, not measured. */
var XY={0:[306,113],1:[306,207],2:[306,301],3:[358,401],5:[566,113],r:[436,277]};
var OFF=[[0,0],[11,-7],[-11,-7],[11,8],[-11,8],[0,-15]],LEFT=[6,4,3,2];
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.ex--retinoid-pathway').forEach(function(fig){
var svg=fig.querySelector('[data-rp-svg]');if(!svg)return;var P=JSON.parse(svg.dataset.rp);svg.classList.add('js');
var out=fig.querySelector('[data-rp-out]'),btns=fig.querySelectorAll('button[data-rp]'),dots=svg.querySelectorAll('.rp-dot'),timers=[];
function q(s){return svg.querySelector(s)}
function put(p,n,small){dots.forEach(function(d,i){var o=OFF[i],k=small?.55:1;
 if(i<n){d.classList.remove('is-lost');d.style.transform='translate('+(p[0]+o[0]*k)+'px,'+(p[1]+o[1]*k)+'px)'}
 else if(!d.classList.contains('is-lost')){d.classList.add('is-lost');d.style.transform='translate('+(p[0]+o[0]+14)+'px,'+(p[1]+o[1]+18)+'px)'}})}
function meter(k,v,m){var el=fig.querySelector('[data-rp-m="'+k+'"]');el.dataset.v=v;el.querySelectorAll('i').forEach(function(i,j){i.classList.toggle('is-maybe',!!m&&j==m-1)})}
function pick(id){var d=P[id];timers.forEach(clearTimeout);timers=[];
 btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.rp==id)});
 svg.dataset.sel=id;svg.querySelectorAll('.is-lit').forEach(function(e){e.classList.remove('is-lit')});
 out.textContent=d.t;fig.querySelector('[data-rp-steps]').textContent=d.steps;
 fig.querySelector('[data-rp-sw]').textContent=d.sw;fig.querySelector('[data-rp-iw]').textContent=d.iw;fig.querySelector('[data-rp-rx]').textContent=d.rx;
 meter('s',d.sv,d.sm);meter('i',d.iv,d.im);
 var conv=d.n[0]===5?0:1,left=6,seq=[];
 d.n.forEach(function(n,i){var c=conv?LEFT[i]:6;
  seq.push(function(){q('[data-n="'+n+'"]').classList.add('is-lit');put(XY[n],c);left=c});
  if(d.s[i])seq.push(function(){q('[data-s="'+d.s[i]+'"]').classList.add('is-lit')})});
 seq.push(function(){put(XY.r,left,1);q('.rp-nuc').classList.add('is-lit')});
 seq.push(function(){svg.querySelectorAll('.rp-out').forEach(function(o){o.classList.add('is-lit')})});
 dots.forEach(function(x){x.style.transition='none';x.classList.remove('is-lost')});put(XY[d.n[0]],6);svg.getBoundingClientRect();
 if(still){seq.forEach(function(f){f()});return}
 dots.forEach(function(x){x.style.transition=''});
 seq.forEach(function(f,i){timers.push(setTimeout(f,i*700))})}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.rp)})});
var first=svg.dataset.sel||'rol';
if('IntersectionObserver'in window&&!still){
 /* show the full route until it scrolls into view, then play it */
 pick(first);timers.forEach(clearTimeout);timers=[];
 var d0=P[first];d0.n.forEach(function(n){q('[data-n="'+n+'"]').classList.add('is-lit')});d0.s.forEach(function(s){q('[data-s="'+s+'"]').classList.add('is-lit')});
 q('.rp-nuc').classList.add('is-lit');svg.querySelectorAll('.rp-out').forEach(function(o){o.classList.add('is-lit')});
 dots.forEach(function(x){x.style.transition='none'});put(XY.r,d0.n[0]===5?6:LEFT[d0.n.length-1],1);
 var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();pick(first)}},{threshold:.3});io.observe(svg)}
else pick(first);
})})();
