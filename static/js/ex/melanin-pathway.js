(function(){
var D={
how:[[],'','A trigger (UV light, inflammation after a spot, or hormones in melasma) switches on melanocytes at the base of the skin. Inside, the enzyme tyrosinase turns tyrosine into melanin, packed into melanosomes that the cell\'s branches pass to the skin cells around it. Those cells rise and show as a dark patch until they shed, which is why fading takes 8–12 weeks or more.'],
sun:[[1],'sun','Step 1. Sunscreen cuts down the UV that switches melanocytes on. Without it, UV keeps restarting the process and brighteners cannot keep up. So: daily broad-spectrum sunscreen comes first, before any brightener.'],
vitc:[[2],'tyr','Step 2. Vitamin C binds the copper at the heart of tyrosinase and slows the enzyme, so less melanin is made. Trials are small, and lightening may take long-term use. So: apply it in the morning, under sunscreen.'],
arb:[[2],'tyr','Step 2. Alpha arbutin (hydroquinone joined to a sugar) slows tyrosinase, so less melanin is made. Human evidence is mostly small trials, often of products with several brighteners. So: a gentle option, but only alongside daily sunscreen.'],
aza:[[2],'tyr','Step 2. Azelaic acid slows tyrosinase and also calms inflammation, so it suits dark marks left by spots as well as melasma. So: a good evening choice; some people feel mild tingling at first.'],
nia:[[3],'tra','Step 3. Niacinamide does not slow tyrosinase. In lab studies it cut the hand-over of melanosomes to skin cells, and in a small trial a 5% cream lightened dark spots more than a plain cream within weeks. So: it pairs well with a step 2 brightener, because it acts on a different step.'],
txa:[[1],'sig','Between steps 1 and 2. Tranexamic acid stops plasmin forming; plasmin is part of the signalling that switches melanocytes on. The best evidence is for tablets in melasma, which are prescription-only and not safe for everyone because of clot risk; creams have weaker evidence. So: tablets are a decision for a doctor.'],
ret:[[4],'shed','Step 4. Retinoids speed up the turnover of skin cells, so pigmented cells reach the surface and shed sooner; they may also reduce melanosome hand-over. They can irritate, and irritation can darken marks, so build up slowly. Not for use in pregnancy.'],
aha:[[4],'shed','Step 4. AHAs such as glycolic acid loosen the outermost cells so they peel away faster, taking some pigment with them. Peels have mixed results in melasma trials, and irritation can make marks worse. So: go gently and keep using sunscreen.']};
var F=[['acne-marks','aza'],['vitamin-c','vitc'],['alpha-arbutin','arb'],['azelaic-acid','aza'],['niacinamide','nia'],['tranexamic-acid','txa'],['sunscreen','sun'],['retin','ret'],['tretinoin','ret'],['adapalene','ret'],['glycolic','aha'],['lactic','aha'],['mandelic','aha']];
document.querySelectorAll('.ex--melanin-pathway').forEach(function(fig){
var out=fig.querySelector('[data-mp-out]'),btns=fig.querySelectorAll('[data-mp]'),svg=fig.querySelector('svg');
function pick(k){var d=D[k]||D.how;
btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.mp==k)});
fig.querySelectorAll('.mp-zone,.mp-step').forEach(function(z){z.classList.toggle('is-on',d[0].indexOf(+z.dataset.s)>-1)});
fig.querySelectorAll('.mp-block').forEach(function(g){g.classList.toggle('is-on',g.dataset.b==d[1])});
svg.setAttribute('data-b',d[1]);out.textContent=d[2]}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.mp)})});
var f=fig.dataset.focus||'',k='how',best=1e9;
F.forEach(function(p){var i=f.indexOf(p[0]);if(i>-1&&i<best){best=i;k=p[1]}});
pick(k);
var mq=window.matchMedia&&matchMedia('(max-width:560px)');
function fit(){var n=!!(mq&&mq.matches);svg.setAttribute('viewBox',n?'0 0 430 610':'0 0 600 520');svg.classList.toggle('mp-narrow',n)}
if(mq){fit();mq.addEventListener?mq.addEventListener('change',fit):mq.addListener(fit)}
});
})();
