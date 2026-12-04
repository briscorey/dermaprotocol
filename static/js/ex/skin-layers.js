(function(){document.querySelectorAll('.ex--skin-layers').forEach(function(fig){
var svg=fig.querySelector('svg[data-sl]'),btns=fig.querySelectorAll('[data-k]'),txt=fig.querySelectorAll('[data-t]');
if(!svg)return;
function pick(k){
btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')});
txt.forEach(function(s){s.hidden=s.dataset.t!==k});
svg.classList.remove('sl-run');svg.setAttribute('data-sl',k);
void svg.getBoundingClientRect();svg.classList.add('sl-run');
}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.k)})});
})})();
