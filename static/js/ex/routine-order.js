(function(){
var T={
am:['Morning: cleanser, then a thin water-based serum if you use one, then moisturiser, then sunscreen. Thinnest to thickest, and sunscreen always last.',
'1 Cleanse. A gentle, fragrance-free cleanser washes off oil and sweat from the night. If your skin is not oily in the morning, water alone is fine. Why first: everything else goes on clean skin.',
'2 Treat (optional). A thin, water-based serum such as vitamin C or niacinamide. Why here: products go on from thinnest to thickest, so the watery serum comes before any cream. Add one active at a time, and only for a specific goal.',
'3 Moisturise. A moisturiser supports the skin barrier and cuts the water lost through the skin: lightweight for oily skin, richer for dry. Why here: it is thicker than a serum, so it goes on top of it.',
'4 Protect. Broad-spectrum SPF 30+ every morning, the step with the strongest evidence. Why last: it goes on top of everything, before makeup, as an even film. Put plenty on: most people apply far less than the amount used to test the SPF.'],
pm:['Night: cleanser, then a treatment if you use one, then moisturiser. No sunscreen needed at night.',
'1 Cleanse. Wash off the day. If you wore sunscreen, double cleanse: an oil-based cleanser first to dissolve it, then a water-based one.',
'2 Treat (optional). Night is for treatment actives: a retinoid, azelaic acid or an AHA or BHA, on clean skin. One at a time, and 2 weeks between new products. Do not use retinoids if you are pregnant or trying to conceive.',
'3 Moisturise. The same moisturiser as the morning, or a slightly richer one for overnight. Why here: it goes on over the thinner treatment.',
'4 Seal (optional). For barrier repair, a thin layer of an occlusive such as petrolatum on top holds water in overnight, especially in dry weather.']};
var B={am:'Basics: three steps are enough for most people: a gentle cleanser, a moisturiser and SPF 30+ every morning. Add an active only if you have a specific goal, one at a time.',
pm:'Basics at night: cleanser, then moisturiser. Double cleanse if you wore sunscreen. That is the whole foundation.'};
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.ex--routine-order').forEach(function(fig){
var st=fig.querySelector('.ro-stage'),out=fig.querySelector('[data-ro-out]'),tb=fig.querySelectorAll('[data-ro-time]'),
sb=fig.querySelectorAll('[data-ro-step]'),bb=fig.querySelector('[data-ro-basic]'),pb=fig.querySelector('[data-ro-play]'),s4=fig.querySelector('[data-ro-s4]'),timer=null;
function opt(n){return n==2||(n==4&&st.dataset.time=='pm')}
function basic(){return st.dataset.basic=='1'}
function sync(){var b=basic(),s=+st.dataset.step;
  sb.forEach(function(x){var n=+x.dataset.roStep;x.hidden=b&&opt(n);x.setAttribute('aria-pressed',n==s);x.classList.toggle('ro-optb',opt(n))});
  if(b&&st.dataset.time=='pm'&&s==4){st.dataset.step=3}
  s4.textContent=st.dataset.time=='pm'?'Seal':'Protect';
  tb.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.roTime==st.dataset.time)});
  bb.setAttribute('aria-pressed',b)}
function say(n){out.textContent=(n===0&&basic())?B[st.dataset.time]:T[st.dataset.time][n]}
function apply(n,anim){var prev=+st.dataset.step;st.dataset.step=n;st.dataset.pour=n;sync();say(n);
  fig.querySelectorAll('.ro-layer').forEach(function(l){l.classList.remove('is-new')});
  st.classList.remove('is-pouring','is-cleaning');
  if(anim&&!rm){st.getBoundingClientRect();
    if(n==1)st.classList.add('is-cleaning');
    else if(n>1&&n>prev||anim==='play'){var l=fig.querySelector('.ro-l'+(n-1));if(l){st.classList.add('is-pouring');l.classList.add('is-new')}}}}
function stop(){if(timer){clearTimeout(timer);timer=null}}
function play(){stop();var seq=[1,2,3,4].filter(function(n){return !(basic()&&opt(n))});
  if(rm){apply(seq[seq.length-1]);say(0);return}
  st.dataset.step=0;sync();say(0);var i=0;
  (function next(){if(i>=seq.length){timer=null;return}apply(seq[i++],'play');timer=setTimeout(next,1300)})()}
tb.forEach(function(x){x.addEventListener('click',function(){stop();st.dataset.time=x.dataset.roTime;var n=+st.dataset.step;sync();say(n===4||n===3&&basic()?0:+st.dataset.step)})});
sb.forEach(function(x){x.addEventListener('click',function(){stop();apply(+x.dataset.roStep,true)})});
bb.addEventListener('click',function(){stop();st.dataset.basic=basic()?'0':'1';sync();say(0)});
pb.addEventListener('click',play);
sync();
if('IntersectionObserver' in window&&!rm){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.disconnect();play()}})},{threshold:.5});io.observe(fig)}
});})();
