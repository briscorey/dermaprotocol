(function(){
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.ex--claim-check').forEach(function(fig){
var svg=fig.querySelector('svg'),btns=fig.querySelectorAll('[data-cc]'),panels=fig.querySelectorAll('[data-cc-panel]'),bub=fig.querySelector('.cc-bub'),
nm=fig.querySelector('[data-cc-name]'),c1=fig.querySelector('[data-cc-c1]'),c2=fig.querySelector('[data-cc-c2]'),gv=fig.querySelector('[data-cc-gv]');
function pick(b){btns.forEach(function(o){o.setAttribute('aria-pressed',o===b)});
  panels.forEach(function(p){p.hidden=p.dataset.ccPanel!==b.dataset.cc});
  svg.setAttribute('data-g',b.dataset.g);svg.setAttribute('data-kind',b.dataset.kind);
  nm.textContent=b.dataset.b;c1.textContent=b.dataset.c1;c2.textContent=b.dataset.c2;gv.textContent=b.dataset.gv;
  if(!rm){bub.classList.remove('is-pop');bub.getBoundingClientRect();bub.classList.add('is-pop')}}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b)})});
/* the evidence needle starts on top of the claim needle and swings to the real grade once the figure is in view */
if(!rm&&'IntersectionObserver' in window){fig.classList.add('cc-arm');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.disconnect();setTimeout(function(){fig.classList.remove('cc-arm')},500)}})},{threshold:.5});io.observe(fig)}
});})();
