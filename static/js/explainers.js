/* Shared runtime for science explainers: start animations when a figure scrolls into view. */
(function(){var f=document.querySelectorAll('.ex');if(!f.length)return;if(!('IntersectionObserver' in window)){f.forEach(function(e){e.classList.add('ex--live')});return}
var o=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('ex--live',e.isIntersecting)})},{threshold:.25});f.forEach(function(e){o.observe(e)})})();
