(function(){document.querySelectorAll('.ex--skin-barrier').forEach(function(fig){
var svg=fig.querySelector('svg[data-sb]'),btns=fig.querySelectorAll('[data-k]'),txt=fig.querySelectorAll('[data-t]');
if(!svg)return;
function pick(k){
btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')});
txt.forEach(function(s){s.hidden=s.dataset.t!==k});
svg.classList.remove('sb-run');svg.setAttribute('data-sb',k);
void svg.getBoundingClientRect();svg.classList.add('sb-run');
}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.k)})});
})})();
