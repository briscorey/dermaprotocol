(function(){
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.ex--cell-journey').forEach(function(fig){
var svg=fig.querySelector('[data-cj-svg]');if(!svg)return;
var D=JSON.parse(svg.getAttribute('data-cj')),Y=D.y,L=420,
 cell=svg.querySelector('[data-cj-cell]'),rot=svg.querySelector('[data-cj-rot]'),mk=svg.querySelector('[data-cj-mk]'),
 bands=svg.querySelectorAll('[data-cj-band]'),dayT=svg.querySelector('[data-cj-daytxt]'),modeT=svg.querySelector('[data-cj-modetxt]'),
 rng=fig.querySelector('[data-cj-range]'),dayB=fig.querySelector('[data-cj-day]'),play=fig.querySelector('[data-cj-play]'),
 out=fig.querySelector('[data-cj-out]'),txt=fig.querySelectorAll('[data-cj-t]'),notes=fig.querySelectorAll('[data-cj-n]'),
 mbtn=fig.querySelectorAll('[data-cj-mode]'),mode=svg.getAttribute('data-mode')||'young',timer=null;
var names={born:'a new cell is born',rise:'rising and making keratin',gran:'packing the barrier kit',die:'it dies on purpose',brick:'a brick in the outer layer',shed:'flaking off',gone:'long gone'};
function lerp(a,b,t){return a+(b-a)*Math.max(0,Math.min(1,t))}
function stage(d,b){return d<b[0]?'born':d<b[1]?'rise':d<b[2]?'gran':d<b[2]+1.5?'die':d<b[3]?'brick':d<b[4]?'shed':'gone'}
function at(d){d=+d;var b=D.modes[mode],s=stage(d,b),x=L,y,r=0,o=1;
 if(s==='born'){var t=d/b[0];x=lerp(L-5,L,t);y=lerp(Y.basal,Y.basal-6,t)}
 else if(s==='rise')y=lerp(Y.sp0,Y.sp1,(d-b[0])/(b[1]-b[0]));
 else if(s==='gran')y=lerp(Y.gr0,Y.gr1,(d-b[1])/(b[2]-b[1]));
 else if(s==='die'||s==='brick')y=lerp(Y.sc0,Y.sc1,(d-b[2])/(b[3]-b[2]));
 else{var u=(d-b[3])/(b[4]-b[3]);y=lerp(Y.sc1,Y.out,u);x=lerp(L,L+28,u);r=lerp(0,-14,u);o=lerp(1,.35,u)}
 if(s==='gone'){y=Y.out;x=L+28;r=-14}
 cell.style.transform='translate('+x+'px,'+y+'px)';
 rot.style.transform='rotate('+r+'deg)';rot.style.opacity=s==='gone'?'':o;
 svg.setAttribute('data-stage',s);
 mk.style.transform='translateX('+(40+d*12.5)+'px)';
 dayT.textContent='Day '+d;dayB.textContent=d;rng.value=d;
 rng.setAttribute('aria-valuetext','Day '+d+': '+names[s]);
 txt.forEach(function(e){e.hidden=e.getAttribute('data-cj-t')!==s})}
function setMode(m){mode=m;svg.setAttribute('data-mode',m);var b=D.modes[m],e=[0].concat(b);
 bands.forEach(function(r,i){r.setAttribute('x',40+e[i]*12.5);r.setAttribute('width',(e[i+1]-e[i])*12.5)});
 modeT.textContent=D.notes[m];
 mbtn.forEach(function(x){x.setAttribute('aria-pressed',x.getAttribute('data-cj-mode')===m?'true':'false')});
 notes.forEach(function(n){n.hidden=n.getAttribute('data-cj-n')!==m});at(rng.value)}
function stop(){clearInterval(timer);timer=null;out.setAttribute('aria-live','polite');play.setAttribute('aria-pressed','false');play.textContent='Play'}
function end(){return Math.ceil(D.modes[mode][4])-1}
function run(from){if(timer){stop();return}var d=from!=null?from:(+rng.value>=end()?0:+rng.value);
 out.setAttribute('aria-live','off');play.setAttribute('aria-pressed','true');play.textContent='Pause';at(d);
 timer=setInterval(function(){d++;if(d>end()){stop();return}at(d)},still?450:330)}
mbtn.forEach(function(x){x.addEventListener('click',function(){stop();setMode(x.getAttribute('data-cj-mode'))})});
rng.addEventListener('input',function(){stop();at(rng.value)});
play.addEventListener('click',function(){run()});
setMode(mode);
if(!still&&'IntersectionObserver'in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();run(0)}},{threshold:.45});io.observe(svg)}
})})();
