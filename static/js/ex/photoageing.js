(function(){document.querySelectorAll('.ex--photoageing').forEach(function(fig){
var svg=fig.querySelector('svg[data-sun]'),rng=fig.querySelector('input[type=range]'),out=fig.querySelector('output'),play=fig.querySelector('[data-play]');
if(!svg||!rng)return;
var tog=fig.querySelectorAll('.pa-tog'),txt=fig.querySelectorAll('[data-t]'),on={sun:0,ret:0,ao:0},last='';
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function cl(v){return Math.max(0,Math.min(1,v))}
function draw(){
var y=+rng.value,t=y/30,s=on.sun?.3:1;
var d=t*s*(on.ao?.92:1)*(on.ret?.72:1);
var v={d:d,w:cl((d-.35)/.65),w2:cl((d-.12)/.65),el:cl((t*s-.2)/.8),
ros:y?s*(on.ao?.45:1):0,mmp:y?s*(on.ret?.45:1)*(on.ao?.85:1):0,pro:on.ret?1:1-.7*t*s};
for(var k in v)svg.style.setProperty('--'+k,v[k].toFixed(3));
['sun','ret','ao'].forEach(function(k){svg.setAttribute('data-'+k,on[k]?'1':'0')});
out.textContent=y;rng.setAttribute('aria-valuetext',y+' years');
var st=d<.01?'0':d<.34?'1':d<.62?'2':'3',key=st+on.sun+on.ret+on.ao;
if(key!==last){last=key;txt.forEach(function(p){var k=p.dataset.t;p.hidden=!(k===st||on[k])})}
}
rng.addEventListener('input',draw);
tog.forEach(function(b){b.addEventListener('click',function(){
var k=b.dataset.k;on[k]=on[k]?0:1;b.setAttribute('aria-pressed',on[k]?'true':'false');
svg.classList.remove('pa-run');draw();void svg.getBoundingClientRect();svg.classList.add('pa-run');})});
var raf=0;
if(play)play.addEventListener('click',function(){
cancelAnimationFrame(raf);
if(rm){rng.value=30;draw();return}
var t0=null;rng.value=0;draw();
function step(ts){if(t0===null)t0=ts;var p=Math.min(1,(ts-t0)/6000);var y=Math.round(p*30);if(+rng.value!==y){rng.value=y;draw()}if(p<1)raf=requestAnimationFrame(step)}
raf=requestAnimationFrame(step);
});
var pre=svg.getAttribute('data-pre');if(pre&&on[pre]===0){on[pre]=1;tog.forEach(function(b){if(b.dataset.k===pre)b.setAttribute('aria-pressed','true')})}
draw();
})})();
