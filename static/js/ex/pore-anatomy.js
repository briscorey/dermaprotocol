(function(){document.querySelectorAll('.ex--pore-anatomy').forEach(function(fig){
var st=fig.querySelector('.pa-stage'),out=fig.querySelector('[data-pa-out]'),btns=fig.querySelectorAll('[data-pa-k]'),why=fig.querySelectorAll('.pa-w');
function pick(k){st.setAttribute('data-pa',k);
  btns.forEach(function(b){var on=b.dataset.paK===k;b.setAttribute('aria-pressed',on);if(on)out.textContent=b.dataset.text});
  why.forEach(function(w){w.classList.toggle('is-on',(' '+w.dataset.on+' ').indexOf(' '+k+' ')>-1)})}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.paK)})});
pick(st.getAttribute('data-pa')||'healthy');
});})();
