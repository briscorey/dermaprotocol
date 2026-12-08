/* DermaProtocol — Can I mix these? (traffic light)
   Answers come only from data/mix_pairs.json, built by tools/build_mix_pairs.py from the /mix/ pages,
   the Interaction Matrix, the Stack Checker rules and ingredient combines_well/combines_poorly notes. */
(function(){
  var el=document.getElementById('cimData');if(!el)return;
  var D=JSON.parse(el.textContent),I=D.items,P=D.pairs;
  var app=document.getElementById('cimApp'),res=document.getElementById('cimResult'),q=document.getElementById('cimQ');
  var chips=[].slice.call(app.querySelectorAll('.cim-chip')),slots=[].slice.call(app.querySelectorAll('.cim-slot'));
  var pick=[];
  var LIGHT={
    green:{t:'Fine together',w:'GREEN',how:'Fine to use in the same routine.'},
    amber:{t:'OK if you split them',w:'AMBER',how:'Use them at different times: one in the morning and one at night, or on alternate nights.'},
    red:{t:'Avoid, or ask a professional',w:'RED',how:"Don't combine them unless a doctor, pharmacist or dermatologist says it's OK."},
    unclear:{t:'Not enough evidence to say',w:'NOT SURE'}
  };
  var SRC={mix:'Can I mix…? page',matrix:'Interaction Matrix',stack:'Stack Checker rule',profile:'Ingredient page'};
  var ORDER={mix:0,matrix:1,stack:2,profile:3};
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function key(a,b){return [a,b].sort().join('|')}
  function link(k){var it=I[k];return it.url?'<a href="'+esc(it.url)+'">'+esc(it.n)+'</a>':esc(it.n)}

  function preg(a,b){
    var A=I[a],B=I[b];
    if(A.k==='medicine'||B.k==='medicine'){return {c:'ask',t:'Pregnancy: this includes a prescription medicine. Ask your prescriber before using it in pregnancy or while breastfeeding.'}}
    var av=[a,b].filter(function(k){return I[k].preg==='avoid'}),ca=[a,b].filter(function(k){return I[k].preg==='caution'||!I[k].preg});
    if(av.length)return {c:'avoid',t:'Pregnancy: avoid '+av.map(function(k){return I[k].n}).join(' and ')+' while pregnant or trying to conceive.'+(ca.length?' Ask first about '+ca.map(function(k){return I[k].n}).join(' and ')+'.':'')};
    if(ca.length)return {c:'ask',t:'Pregnancy: ask your doctor, midwife or pharmacist first about '+ca.map(function(k){return I[k].n}).join(' and ')+'.'+(ca.length<2?' The other is usually fine.':'')};
    return {c:'ok',t:'Pregnancy: both are usually considered fine. Still mention them to your midwife or doctor.'};
  }

  function lamp(v){return '<div class="cim-light cim-light--'+v+'" aria-hidden="true"><span class="cim-light__r"></span><span class="cim-light__a"></span><span class="cim-light__g"></span></div>'}

  function sourcesHTML(p){
    var s=p.s.slice().sort(function(x,y){return ORDER[x.src]-ORDER[y.src]});
    return '<details class="cim-src"><summary>Where this answer comes from ('+s.length+')</summary><ul>'+s.map(function(x){
      return '<li class="cim-src__i cim-src__i--'+x.light+'"><b>'+esc(SRC[x.src])+':</b> <a href="'+esc(x.url)+'">'+esc(x.label)+'</a>'+(x.generic?' <i>(general note)</i>':'')+'<br>'+esc(x.text)+'</li>'}).join('')+'</ul></details>';
  }

  function eachHTML(a,b){
    return '<div class="cim-each">'+[a,b].map(function(k){var it=I[k];
      return '<div class="cim-each__c fam--'+esc(it.fam||'supplement')+'"><h4>'+link(k)+'</h4><p>'+esc(it.sum||(it.k==='medicine'?'A prescription medicine. Check every product and supplement with your prescriber or pharmacist.':'We don’t have a full page on this one yet.'))+'</p></div>'}).join('')+'</div>';
  }

  function show(a,b,instant){
    var p=P[key(a,b)],v=p?p.v:'unclear',L=LIGHT[v],h='';
    var mix=p&&p.s.filter(function(x){return x.src==='mix'})[0];
    var lead=p&&(mix||p.s.filter(function(x){return !x.generic}).sort(function(x,y){return ORDER[x.src]-ORDER[y.src]})[0]||p.s[0]);
    h+='<div class="cim-card cim-card--'+v+(instant?'':' cim-card--pop')+'">';
    h+=lamp(v);
    h+='<div class="cim-card__body"><p class="cim-card__pair">'+link(a)+' <span aria-hidden="true">+</span><span class="sr-only">and</span> '+link(b)+'</p>';
    h+='<p class="cim-card__v"><span class="cim-card__w">'+L.w+'</span> '+esc(mix&&v==='red'?mix.label:L.t)+'</p>';
    if(v!=='unclear'){
      h+='<p class="cim-card__why"><b>Why:</b> '+esc(lead.text)+'</p>';
      var how=mix&&mix.how&&mix.how.length?mix.how.slice(0,2).join(' · '):L.how;
      h+='<p class="cim-card__how"><b>How to use them together:</b> '+esc(how)+'</p>';
    }else{
      h+='<p class="cim-card__why">'+(p?(p.note?esc(p.note):'Our pages don’t agree on this pair yet.'):'None of our pages covers this pair yet.')+' So we won’t guess. Here’s what we know about each:</p>';
    }
    var pg=preg(a,b);
    h+='<p class="cim-preg cim-preg--'+pg.c+'">'+esc(pg.t)+' <a href="/pregnancy-safe-skincare/">Pregnancy list</a></p>';
    var links=[];if(mix)links.push('<a class="cim-btn cim-btn--main" href="'+esc(mix.url)+'">'+(v==='unclear'?'Read our page on this pair':'Read the full answer')+'</a>');
    [a,b].forEach(function(k){if(I[k].url)links.push('<a class="cim-btn" href="'+esc(I[k].url)+'">'+esc(I[k].n)+' guide</a>')});
    h+='<div class="cim-card__links">'+links.join('')+'</div>';
    h+='</div></div>';
    if(v==='unclear')h+=eachHTML(a,b);
    if(p)h+=sourcesHTML(p);
    res.innerHTML=h;
  }

  function sync(instant){
    chips.forEach(function(c){var on=pick.indexOf(c.dataset.k)>=0;c.setAttribute('aria-pressed',on?'true':'false');c.classList.toggle('is-on',on)});
    slots.forEach(function(s,i){var k=pick[i],t=s.querySelector('.cim-slot__t');
      s.classList.toggle('is-set',!!k);s.className=s.className.replace(/\bfam--\S+/g,'').trim();if(k)s.classList.add('fam--'+(I[k].fam||'supplement'));
      t.textContent=k?I[k].n:(i?'Pick another':'Pick one');s.setAttribute('aria-label',k?(i?'Second':'First')+' pick: '+I[k].n+' (tap to remove)':(i?'Second':'First')+' pick: empty');});
    if(pick.length===2){show(pick[0],pick[1],instant);
      try{history.replaceState(null,'','?a='+pick[0]+'&b='+pick[1])}catch(e){}
    }else{
      res.innerHTML='<div class="cim-result__idle">'+lamp('idle')+'<p>'+(pick.length?'Now pick one more.':'Pick two to see the light.')+'</p></div>';
    }
  }

  chips.forEach(function(c){c.addEventListener('click',function(){
    var k=c.dataset.k,i=pick.indexOf(k);
    if(i>=0)pick.splice(i,1);else{if(pick.length>=2)pick.shift();pick.push(k)}
    sync(false);
    if(pick.length===2&&window.innerWidth<760){res.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})}
  })});
  slots.forEach(function(s,i){s.addEventListener('click',function(){if(pick[i]){pick.splice(i,1);sync(false)}else{q.focus()}})});

  q.addEventListener('input',function(){
    var v=q.value.toLowerCase().trim(),any=false;
    chips.forEach(function(c){var m=!v||c.textContent.toLowerCase().indexOf(v)>=0||c.dataset.k.indexOf(v.replace(/\s+/g,'-'))>=0;c.hidden=!m;if(m)any=true});
    [].slice.call(app.querySelectorAll('.cim-group')).forEach(function(g){g.hidden=!g.querySelector('.cim-chip:not([hidden])')});
    document.getElementById('cimNone').hidden=any;
  });
  q.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();var f=app.querySelector('.cim-chip:not([hidden])');if(f){f.click();q.value='';q.dispatchEvent(new Event('input'))}}});

  /* Explore grid: filter + open a pair in the tool */
  var grid=document.getElementById('cimGrid'),fb=[].slice.call(document.querySelectorAll('.cim-filter__b'));
  fb.forEach(function(b){b.addEventListener('click',function(){var f=b.dataset.f;
    fb.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
    [].slice.call(grid.children).forEach(function(t){t.hidden=f!=='all'&&t.dataset.v!==f})})});
  grid.addEventListener('click',function(e){var t=e.target.closest('.cim-tile');if(!t||e.metaKey||e.ctrlKey||e.shiftKey)return;
    e.preventDefault();pick=[t.dataset.a,t.dataset.b];sync(false);
    app.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});});

  /* ?a=retinol&b=niacinamide, or ?add=retinol,niacinamide */
  try{var u=new URLSearchParams(location.search),pre=[u.get('a'),u.get('b')];
    if(u.get('add'))pre=u.get('add').split(',');
    pre=pre.filter(function(k){return k&&I[k.trim()]}).map(function(k){return k.trim()}).slice(0,2);
    if(pre.length){pick=pre;sync(true)}}catch(e){}
})();
