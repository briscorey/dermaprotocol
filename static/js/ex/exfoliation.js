(function(){
var A={
both:'AHAs dissolve in water and work at the surface: they loosen the rivets between old cells so the cells shed. Salicylic acid (a BHA) dissolves in oil, so it also gets into the oily pore and loosens the plug. So: an AHA for rough, dull skin; salicylic acid for blackheads.',
gly:'Glycolic acid is the smallest AHA (molecular weight 76), so it gets in most easily: the strongest surface exfoliant, and the most irritating. It works on the surface, not inside the oily pore. So: start at a low strength 2–3 times a week, and wear SPF daily.',
lac:'Lactic acid (molecular weight 90) is a little larger, so it gets in more slowly and is usually gentler; it was less irritating than glycolic acid in a comparison, and it is part of the skin’s own moisturising factor. So: a good first AHA for dry or sensitive skin. SPF daily.',
man:'Mandelic acid is the largest common AHA (molecular weight 152), so it gets in slowest and is the gentlest, useful for sensitive skin and skin prone to dark marks. Gentle still exfoliates. So: SPF daily all the same.',
sal:'Salicylic acid dissolves in oil, so it mixes with the oil in the pore and loosens the stuck cells that form the plug. It also helps surface cells shed by loosening the rivets that hold them together, and is mildly anti-inflammatory. So: the exfoliant for blackheads and oily skin, usually at 0.5–2%.'};
var L=[['once a week','Light use: old cells shed a little faster and the barrier stays intact.'],
['2–3 times a week','How to start any new acid: 2–3 times a week at a low strength, building up only if your skin copes.'],
['every day','Some skin copes with daily use once it is used to it. Strength, pH and how long it stays on all add to the effect. Back off if you notice stinging, redness, tightness or unusual dryness.'],
['daily, plus a second acid or retinoid','Over-exfoliation: layering a second acid or a retinoid strips too many layers, the barrier is damaged and products start to sting, skin feels tight and looks red or shiny. So: stop the acids for a week, use a plain moisturiser, then restart less often.']];
var F={'glycolic-acid':'gly','lactic-acid':'lac','mandelic-acid':'man','salicylic-acid':'sal','retinol-and-glycolic-acid':'gly','retinol-and-salicylic-acid':'sal','niacinamide-and-salicylic-acid':'sal','azelaic-acid-and-salicylic-acid':'sal','blackheads':'sal','oily-skin':'sal'};
var LAYER=['glycolic-acid-and-salicylic-acid','retinol-and-glycolic-acid','retinol-and-salicylic-acid'];
document.querySelectorAll('.ex--exfoliation').forEach(function(fig){
var st=fig.querySelector('.ex-stage'),out=fig.querySelector('[data-ex-out]'),btns=fig.querySelectorAll('[data-exa]'),rng=fig.querySelector('[data-exl]'),nm=fig.querySelector('[data-exl-name]');
function acid(k){st.dataset.acid=k;btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.exa===k)});out.textContent=A[k]}
function level(v){st.dataset.level=v;nm.textContent=L[v][0];rng.setAttribute('aria-valuetext',L[v][0]);out.textContent=L[v][1]}
btns.forEach(function(b){b.addEventListener('click',function(){acid(st.dataset.acid===b.dataset.exa?'both':b.dataset.exa)})});
rng.addEventListener('input',function(){level(+rng.value)});
var f=fig.dataset.focus||'';acid(F[f]||'both');
if(LAYER.indexOf(f)>-1){rng.value=3;level(3)}
})})();
