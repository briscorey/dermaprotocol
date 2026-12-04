/* Organic layer runtime: adds .is-in to [data-reveal], .swipe and hand-underlined headings when they scroll into view, and switches on the handwriting font (.dp-hand) after first paint. */
(function(){addEventListener('load',function(){requestAnimationFrame(function(){setTimeout(function(){document.documentElement.classList.add('dp-hand')},60)})});var els=document.querySelectorAll('[data-reveal],.swipe,.nb-h2,.detail-section__title,.prose>h2');if(!els.length)return;
if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){els.forEach(function(e){e.classList.add('is-in')});return}
var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');o.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px',threshold:.2});
els.forEach(function(e){o.observe(e)})})();
