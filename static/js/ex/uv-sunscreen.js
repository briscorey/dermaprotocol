(function(){
var SPF=[0,15,30,50];
document.querySelectorAll('.ex--uv-sunscreen').forEach(function(fig){
var sl=fig.querySelector('[data-uv-spf]'),bs=fig.querySelector('[data-uv-bs]'),out=fig.querySelector('[data-uv-out]'),
val=fig.querySelector('[data-uv-val]'),bar=fig.querySelector('[data-uv-bar]'),btx=fig.querySelector('[data-uv-bartxt]'),broad=true;
function q(s){return fig.querySelectorAll(s)}
function fmt(x){return (Math.round(x*10)/10).toString()}
function draw(){
var n=SPF[+sl.value]||0,on=n>0,pct=on?100/n:100,t;
fig.classList.toggle('uv-on',on);
q('[data-uv-in="b"],[data-uv-eff="b"]').forEach(function(e){e.classList.toggle('is-dim',on)});
q('[data-uv-in="a"],[data-uv-eff="a"]').forEach(function(e){e.classList.toggle('is-dim',on&&broad)});
val.textContent=on?'SPF '+n:'none';
sl.setAttribute('aria-valuetext',on?'SPF '+n:'No sunscreen');
bs.setAttribute('aria-pressed',broad);bs.textContent='Broad-spectrum (UVA): '+(broad?'on':'off');
bar.style.width=pct+'%';btx.textContent='Sunburn UV getting in: '+fmt(pct)+'%';
if(!on){t='No sunscreen: all the sunburn-causing UV that reaches your skin gets in. UVB is mostly stopped in the epidermis, where it burns; UVA reaches the dermis and drives photoageing. Drag the slider to add sunscreen.'}
else{t='SPF '+n+': about 1 in '+n+' of the sunburn-causing rays get through (1 ÷ '+n+' ≈ '+fmt(pct)+'%), so about '+Math.round(100-pct)+'% are blocked. That is at the test amount of 2 mg/cm²; most people put on far less, so real protection is lower. ';
t+=broad?'Broad-spectrum filters also cut UVA, the rays that age skin.':'SPF only rates sunburn protection: without broad-spectrum (UVA) filters, UVA still reaches the dermis.'}
out.textContent=t}
sl.addEventListener('input',draw);
bs.addEventListener('click',function(){broad=!broad;draw()});
draw();
});
})();
