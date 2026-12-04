(function(){document.querySelectorAll('.ex--evidence-pyramid').forEach(function(fig){
var t=['Lab and animal studies: cells in a dish or animals. Useful for working out how something might work, but often not repeated in people. At most an emerging grade here.',
'Case reports and expert opinion: what happened to one or a few people, or what experts think. Easily misleading. Rarely enough for more than emerging.',
'Observational study: researchers watch what people already do. Can show a link, but not prove cause and effect. Usually limited at best.',
'Randomised controlled trial: people are split at random between the treatment and a comparison, so the groups differ only by chance. Good trials of the same outcome can earn a moderate or strong grade here.',
'Systematic review and meta-analysis: every good trial on a question, found by a set method and combined. The strongest single kind of evidence.',
'Clinical guideline: experts weigh the systematic reviews and say what doctors should do. A guideline recommendation usually means a strong grade here.'];
var out=fig.querySelector('[data-ep-out]'),btns=fig.querySelectorAll('[data-ep]'),tiers=fig.querySelectorAll('.ep-tier');
function pick(i){btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.ep==i)});tiers.forEach(function(p){p.classList.toggle('is-on',p.dataset.i==i)});out.textContent=t[i]}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.ep)})});tiers.forEach(function(p){p.addEventListener('click',function(){pick(p.dataset.i)})});pick(3);
})})();
