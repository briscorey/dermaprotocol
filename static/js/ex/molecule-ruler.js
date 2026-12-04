(function(){document.querySelectorAll('.ex--molecule-ruler').forEach(function(fig){
var svg=fig.querySelector('[data-mr-svg]'),btns=fig.querySelectorAll('[data-mr-k]'),txt=fig.querySelectorAll('[data-mr-t]');
if(!svg)return;
function pick(k){
btns.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-mr-k')===k?'true':'false')});
txt.forEach(function(s){s.hidden=s.getAttribute('data-mr-t')!==k});
svg.classList.remove('mr-run');svg.setAttribute('data-m',k);
void svg.getBoundingClientRect();svg.classList.add('mr-run');
}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.getAttribute('data-mr-k'))})});
/* mouse shortcut: clicking a dot on the ruler picks it too (the buttons remain the accessible control) */
svg.querySelectorAll('.mr-pt[data-d]').forEach(function(g){g.style.cursor='pointer';g.addEventListener('click',function(){pick(g.getAttribute('data-d'))})});
})})();
