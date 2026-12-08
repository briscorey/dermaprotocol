(function(){
// m = what the treatment does at steps 1-4: 2 acts here, 1 some effect, 0 not targeted
var T={
none:{m:null,t:'1: the oil gland makes more oil (sebum). 2: cells shed by the pore lining stick together and plug it, making a blackhead or whitehead. 3: C. acnes bacteria, which live in oily pores, thrive in the blocked one. 4: the body reacts, and the pore becomes a red, swollen spot.'},
bpo:{m:[0,0,2,0],t:'Benzoyl peroxide releases oxygen that kills C. acnes (step 3). Bacteria do not become resistant to it, so guidelines say any antibiotic for acne should be paired with it. So: a 2.5–5% wash in the morning is a strong start for inflamed spots. It bleaches towels.'},
ada:{m:[0,2,0,1],t:'Adapalene, a retinoid, makes the pore lining shed normally, so plugs stop forming and existing ones loosen (step 2). It also calms inflammation (step 4). So: the main treatment for blackheads and whiteheads. Use at night, every other night at first. Not in pregnancy.'},
combo:{m:[0,2,2,1],t:'Together they cover three of the four steps: benzoyl peroxide for bacteria, adapalene for plugs and inflammation. Guidelines strongly recommend both, and in a large review of trials a retinoid plus benzoyl peroxide was the most effective cream or gel for mild to moderate acne. So: benzoyl peroxide in the morning, adapalene at night.'},
aza:{m:[0,1,2,2],t:'Azelaic acid slows the growth of C. acnes (step 3) and calms inflammation (step 4); it also loosens plugs a little (step 2) and fades dark marks left by spots. Guidelines recommend it, but less strongly than benzoyl peroxide or a retinoid. So: a gentler choice, and one often considered more suitable in pregnancy (ask your doctor or midwife first).'},
sal:{m:[0,2,0,1],t:'Salicylic acid dissolves in oil, so it gets into the oily pore and loosens the stuck cells that form the plug (step 2); it is mildly anti-inflammatory too. Evidence is moderate for blackheads and limited for inflamed spots. So: a cleanser 2–3 times a week for blackheads, on different nights from adapalene at first.'},
nia:{m:[1,0,0,1],t:'Niacinamide may reduce oil and calm inflammation, but evidence for acne itself is limited and guidelines do not list it as an acne treatment. So: a gentle extra for redness and dark marks, not a main treatment.'},
iso:{m:[2,2,2,2],t:'Isotretinoin tablets act on all four steps and shrink the oil glands, so they make much less oil. It is a prescription medicine for severe or scarring acne, or acne that has not cleared with other treatment. It causes birth defects, so it needs strict pregnancy prevention, plus checks for mood changes, under a doctor’s care.'}};
var W=['not targeted','some effect','acts here'],C=['is-none','is-some','is-main'];
var F={'benzoyl-peroxide':'bpo','adapalene':'ada','tretinoin':'ada','azelaic-acid':'aza','salicylic-acid':'sal','niacinamide':'nia','acne':'combo','adapalene-and-benzoyl-peroxide':'combo','azelaic-acid-vs-benzoyl-peroxide':'aza','isotretinoin-and-vitamin-a':'iso','blackheads':'ada','skincare-for-teens-parents-guide':'combo'};
document.querySelectorAll('.ex--acne-pathway').forEach(function(fig){
var st=fig.querySelector('.ap-stage'),out=fig.querySelector('[data-ap-out]'),btns=fig.querySelectorAll('[data-ap]'),steps=fig.querySelectorAll('.ap-step');
var def=[].map.call(steps,function(g){return g.querySelector('.ap-st').textContent});
function pick(k){var o=T[k]||T.none;st.dataset.t=k==='none'?'':k;st.classList.remove('ap-run');void st.getBoundingClientRect();st.classList.add('ap-run');
btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.ap===k)});
steps.forEach(function(g,i){var s=g.querySelector('.ap-st');g.classList.remove('is-none','is-some','is-main');
if(o.m){var v=o.m[i];g.classList.add(C[v]);s.textContent=W[v];st.dataset['m'+(i+1)]=v===2?'main':v===1?'some':''}else{s.textContent=def[i];st.dataset['m'+(i+1)]=''}});
out.textContent=o.t}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.ap)})});
var svg=st.querySelector('svg'),mq=window.matchMedia&&matchMedia('(max-width:560px)');
function fit(){var n=!!(mq&&mq.matches);svg.setAttribute('viewBox',n?'0 0 340 536':'0 0 600 400');svg.classList.toggle('ap-narrow',n)}
if(mq){fit();mq.addEventListener?mq.addEventListener('change',fit):mq.addListener(fit)}
pick(F[fig.dataset.focus]||'none');
})})();
