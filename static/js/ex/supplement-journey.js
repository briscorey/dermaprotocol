(function(){document.querySelectorAll('.ex--supplement-journey').forEach(function(fig){
var btns=fig.querySelectorAll('[data-sj]'),svg=fig.querySelector('[data-sj-svg]'),out=fig.querySelector('[data-sj-out]'),
n1=fig.querySelector('[data-sj-n1]'),n2=fig.querySelector('[data-sj-n2]'),ar=fig.querySelector('[data-sj-arrow]'),cn=fig.querySelector('[data-sj-clocknote]');
function pick(b){var id=b.dataset.sj,clk=(id==='zinc'||id==='mg');
  btns.forEach(function(o){o.setAttribute('aria-pressed',o===b)});
  svg.setAttribute('data-kind',b.dataset.kind);svg.setAttribute('data-id',id);svg.setAttribute('data-clock',clk?1:0);svg.setAttribute('viewBox','0 0 600 '+(clk?770:470));
  n1.textContent=b.dataset.n1;n2.textContent=b.dataset.n2;ar.setAttribute('d',b.dataset.arrow);out.textContent=b.dataset.text;cn.hidden=!clk}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b)})});
});})();
