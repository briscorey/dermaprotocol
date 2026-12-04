(function(){document.querySelectorAll('.ex--antioxidant-relay').forEach(function(fig){
var btns=fig.querySelectorAll('[data-ar]'),out=fig.querySelector('[data-ar-out]'),groups=fig.querySelectorAll('.ar-g');
function pick(n){fig.setAttribute('data-step',n);
  btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.ar==n);if(b.dataset.ar==n)out.textContent=b.dataset.text});
  groups.forEach(function(g){g.classList.toggle('is-hi',(' '+g.dataset.on+' ').indexOf(' '+n+' ')>-1)})}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.ar)})});
var on=fig.querySelector('[data-ar][aria-pressed="true"]');pick(on?on.dataset.ar:3);
});})();
