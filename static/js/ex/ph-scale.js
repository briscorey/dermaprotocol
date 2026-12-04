(function(){
var zones=[
[3.5,'Very acidic. Most of an acid is in its free, uncharged form here: that form crosses the skin\'s surface more easily, and it is also what stings.'],
[4.5,'Acidic. Less of the acid is free than at pH 3, so the product is usually gentler but may work less strongly.'],
[5.5,'Close to skin\'s own surface, which averages about pH 4.7. An acid here does little exfoliating.'],
[7.5,'Near neutral. Gentle on skin, and fine for ingredients such as niacinamide that do not need acidity to work.'],
[99,'Alkaline, like most bar soap (pH 9 to 10 in one survey) and tap water (about pH 8 in Europe). Washing with them raises skin pH for hours; skin below pH 5 was in better condition in one large study.']];
document.querySelectorAll('.ex--ph-scale').forEach(function(fig){
var btns=fig.querySelectorAll('[data-ph]'),range=fig.querySelector('[data-ph-range]'),out=fig.querySelector('[data-ph-out]'),
read=fig.querySelector('[data-ph-read]'),mark=fig.querySelector('[data-ph-mark]'),val=fig.querySelector('[data-ph-val]'),
mtxt=fig.querySelector('[data-ph-mtxt]'),mols=fig.querySelector('[data-ph-mols]'),ctx=null;
btns.forEach(function(b){if(b.getAttribute('aria-pressed')==='true')ctx=b});
function free(ph,pka){return Math.round(100/(1+Math.pow(10,ph-pka)))}
function draw(ph){
  var x=48+36*ph;mark.style.transform='translateX('+x+'px)';mark.style.setProperty('--dc','var(--ph'+Math.round(ph)+')');
  val.textContent='pH '+ph;val.setAttribute('x',ph>9?-16:16);val.setAttribute('text-anchor',ph>9?'end':'start');
  out.textContent=ph;range.value=ph;
  var pka=ctx?parseFloat(ctx.dataset.pka):0,f=pka?free(ph,pka):0;
  mtxt.textContent=pka?'Free (uncharged) '+ctx.dataset.acid+': about '+f+'%':(ctx?ctx.dataset.mnote:'');
  if(mols){var n=Math.round(f/10);mols.classList.toggle('is-off',!pka);
    Array.prototype.forEach.call(mols.children,function(m,i){m.classList.toggle('is-ion',i>=n)})}
  return f}
function pick(b){btns.forEach(function(o){o.setAttribute('aria-pressed',o===b)});ctx=b;draw(parseFloat(b.dataset.ph));read.textContent=b.dataset.text}
btns.forEach(function(b){b.addEventListener('click',function(){pick(b)})});
range.addEventListener('input',function(){
  var ph=parseFloat(range.value),f=draw(ph),t='';
  btns.forEach(function(o){o.setAttribute('aria-pressed',o===ctx&&parseFloat(o.dataset.ph)===ph)});
  for(var i=0;i<zones.length;i++){if(ph<zones[i][0]){t=zones[i][1];break}}
  if(ctx&&ctx.dataset.acid)t+=' At pH '+ph+', about '+f+'% of '+ctx.dataset.acid+' is in its free form.';
  read.textContent=t});
if(ctx)draw(parseFloat(ctx.dataset.ph));
});})();
