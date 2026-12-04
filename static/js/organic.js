/* Organic layer runtime: adds .is-in to [data-reveal] and .swipe elements when they scroll into view. */
(function(){var els=document.querySelectorAll('[data-reveal],.swipe');if(!els.length)return;
if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){els.forEach(function(e){e.classList.add('is-in')});return}
var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');o.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px',threshold:.2});
els.forEach(function(e){o.observe(e)})})();
