(function(){document.querySelectorAll('.ex--itch-scratch').forEach(function(fig){
var svg=fig.querySelector('svg[data-step]');if(!svg)return;
var steps=fig.querySelectorAll('.is-steps [data-k]'),fixes=fig.querySelectorAll('[data-fix]:not(svg)'),txt=fig.querySelectorAll('[data-t]');
function show(step,fix){
svg.classList.remove('is-run');svg.setAttribute('data-step',step);svg.setAttribute('data-fix',fix||'');
steps.forEach(function(b){b.setAttribute('aria-pressed',(!fix&&b.dataset.k===step)?'true':'false');b.classList.toggle('is-cut',!!fix&&b.dataset.k===step)});
fixes.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.fix===fix?'true':'false')});
txt.forEach(function(s){s.hidden=s.dataset.t!==(fix||step)});
void svg.getBoundingClientRect();svg.classList.add('is-run');
}
steps.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.k,'')})});
var nx=fig.querySelector('[data-next]');if(nx)nx.addEventListener('click',function(){show(String(svg.getAttribute('data-step')%4+1),'')});
fixes.forEach(function(b){b.addEventListener('click',function(){
if(b.getAttribute('aria-pressed')==='true')show(b.dataset.s,'');else show(b.dataset.s,b.dataset.fix)})});
})})();
