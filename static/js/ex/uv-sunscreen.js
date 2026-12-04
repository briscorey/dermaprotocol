(function(){
var SPF=[0,15,30,50],VIS={0:1,15:.3,30:.2,50:.13};/* VIS: how strongly the in-skin rays are drawn (a picture, not a measurement) */
document.querySelectorAll('.ex--uv-sunscreen').forEach(function(fig){
var sl=fig.querySelector('[data-uv-spf]'),bs=fig.querySelector('[data-uv-bs]'),th=fig.querySelector('[data-uv-thin]'),out=fig.querySelector('[data-uv-out]'),
val=fig.querySelector('[data-uv-val]'),bar=fig.querySelector('[data-uv-bar]'),btx=fig.querySelector('[data-uv-bartxt]'),met=fig.querySelector('.uv-meter'),broad=true,thin=false;
function q(s){return fig.querySelectorAll(s)}
function fmt(x){return (Math.round(x*10)/10).toString()}
function draw(){
var n=SPF[+sl.value]||0,on=n>0,pct=on?100/n:100,t,tb=VIS[n];
if(on&&thin)tb=Math.min(1,tb*3);
var ta=(on&&broad)?tb:1;
fig.classList.toggle('uv-on',on);fig.classList.toggle('uv-thin',thin);
fig.style.setProperty('--uv-tb',tb);fig.style.setProperty('--uv-ta',ta);
q('text[data-uv-eff="b"]').forEach(function(e){e.classList.toggle('is-dim',on)});
q('text[data-uv-eff="a"]').forEach(function(e){e.classList.toggle('is-dim',on&&broad)});
val.textContent=on?'SPF '+n:'none';
sl.setAttribute('aria-valuetext',on?'SPF '+n:'No sunscreen');
bs.setAttribute('aria-pressed',broad);bs.textContent='Broad-spectrum (UVA): '+(broad?'on':'off');
th.setAttribute('aria-pressed',thin);th.textContent='Thin layer, like real life: '+(thin?'on':'off');
met.classList.toggle('is-thin',on&&thin);
bar.style.width=(on&&thin?Math.min(100,pct*3):pct)+'%';
btx.textContent='Sunburn UV getting in: '+(on&&thin?'more than '+fmt(pct)+'% (thin layer)':fmt(pct)+'%');
if(!on){t='No sunscreen: all the sunburn-causing UV that reaches your skin gets in. UVB is mostly stopped in the epidermis, where it burns; UVA reaches the dermis and drives photoageing. Drag the slider to add sunscreen.'}
else{t='SPF '+n+': about 1 in '+n+' of the sunburn-causing rays get through (1 ÷ '+n+' ≈ '+fmt(pct)+'%), so about '+Math.round(100-pct)+'% are blocked. That is at the test amount of 2 mg/cm²; most people put on far less, so real protection is lower. ';
if(thin)t+='Applied thinly, as most people do (about 0.4–1 mg/cm²), the film is thin and patchy, with missed spots, so much more UV gets in than the label suggests. A second coat soon after the first helps make up for it. ';
t+=broad?'Broad-spectrum filters also cut UVA, the rays that age skin.':'SPF only rates sunburn protection: without broad-spectrum (UVA) filters, UVA still reaches the dermis.'}
out.textContent=t}
var svg=fig.querySelector('[data-uv-svg]'),mq=window.matchMedia('(max-width:560px)');
function fit(){svg.setAttribute('viewBox',mq.matches?'0 0 450 452':'0 0 640 478')}
if(mq.addEventListener)mq.addEventListener('change',fit);fit();
sl.addEventListener('input',draw);
bs.addEventListener('click',function(){broad=!broad;draw()});
th.addEventListener('click',function(){thin=!thin;draw()});
draw();
});
})();
