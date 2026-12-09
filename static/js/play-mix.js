/* DermaProtocol Play: Mix or Not? (/play/mix-or-not/)
   Pairs, lights and reasons come only from data/mix_pairs.json, embedded at build time by
   layouts/partials/play/mix-data.html. Scores stay in localStorage "dp-play-v1"; nothing is sent anywhere. */
(function(){
  'use strict';
  var root=document.getElementById('plMix'),el=document.getElementById('plMixData');if(!root||!el)return;
  var D=JSON.parse(el.textContent),KEY='dp-play-v1';
  var LIGHT={green:{w:'Green',t:'fine together',i:'✓'},amber:{w:'Amber',t:'OK if you split them',i:'!'},red:{w:'Red',t:'avoid, or ask a professional',i:'✕'}};
  var KEYS={'1':'green','ArrowLeft':'green','2':'amber','ArrowUp':'amber','ArrowDown':'amber','3':'red','ArrowRight':'red'};
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function q(s){return root.querySelector(s)}
  function qa(s){return [].slice.call(root.querySelectorAll(s))}
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  var live=document.getElementById('plLive');
  function say(t){live.textContent='';setTimeout(function(){live.textContent=t},30)}

  /* ---- days and the daily round (same rule as partials/play/mix-round.html) ---- */
  var T0=Date.UTC(2026,11,1);
  function dayNum(){var d=Math.floor((Date.now()-T0)/864e5);return d<0?0:d}
  function dayISO(d){return new Date(T0+d*864e5).toISOString().slice(0,10)}
  function dayNice(d){return new Date(T0+d*864e5).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'})}
  function xs(seed){var x=(seed*2654435761%4294967296)>>>0||1;return function(){x^=x<<13;x>>>=0;x^=x>>>17;x^=x<<5;x>>>=0;return x/4294967296}}
  function shuffle(a,r){for(var i=a.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
  function dayRound(d){
    var nr=1+d%3,na=2+d%2,out=[];
    [['r',nr,2],['a',na,3],['g',10-nr-na,5]].forEach(function(s){var L=D[s[0]];for(var j=0;j<s[1];j++)out.push(L[(d*s[2]+j)%L.length])});
    return shuffle(out,xs(d+1));
  }
  function practiceRound(){
    var nr=1+Math.floor(Math.random()*3),na=2+Math.floor(Math.random()*2),out=[];
    [['r',nr],['a',na],['g',10-nr-na]].forEach(function(s){out=out.concat(shuffle(D[s[0]].slice(),Math.random).slice(0,s[1]))});
    return shuffle(out,Math.random);
  }

  /* ---- local scores ---- */
  function load(){try{var s=JSON.parse(localStorage.getItem(KEY));return s&&typeof s==='object'?s:{}}catch(e){return {}}}
  function save(S){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
  function mine(){var S=load();S.mix=S.mix||{};S.mix.days=S.mix.days||{};return S}
  function renderScores(){
    var M=(load().mix)||{},days=M.days||{},n=Object.keys(days).length,t=days[dayISO(dayNum())];
    var parts=['Today’s 10: '+(t==null?'not played yet':t+'/10')];
    if(n)parts.push('days played: '+n);
    if(M.best!=null)parts.push('best practice round: '+M.best+'/10');
    q('[data-scores-text]').textContent=(n||M.best!=null?'Saved in this browser only. ':'No scores saved yet. Scores stay in this browser only. ')+parts.join(' · ')+'.';
    q('[data-scores]').hidden=false;
    q('[data-daily-status]').textContent=t==null?'':'Done today: '+t+'/10. Play again for fun.';
  }

  /* ---- screens ---- */
  var mode,round,i,answers,done;
  function show(name){qa('.pl-screen').forEach(function(s){s.hidden=s.dataset.screen!==name})}
  function start(m){
    mode=m;round=m==='daily'?dayRound(dayNum()):practiceRound();i=0;answers=[];
    show('play');ask();
  }
  function pips(){
    q('[data-pips]').innerHTML=round.map(function(_,k){var a=answers[k];return '<li class="pl-pip'+(k===i?' is-on':'')+(a?(a.ok?' is-ok':' is-no'):'')+'"></li>'}).join('');
  }
  function ask(){
    var p=round[i];done=false;
    q('[data-count]').textContent='Pair '+(i+1)+' of '+round.length+(mode==='daily'?' · Today’s 10':' · Practice');
    q('[data-pair]').innerHTML='<span>'+esc(p.a)+'</span> <span class="pl-plus" aria-hidden="true">+</span><span class="sr-only"> and </span> <span>'+esc(p.b)+'</span>';
    var card=q('[data-card]');card.className='pl-card'+(reduce?'':' pl-in');card.style.transform='';
    qa('.pl-ans').forEach(function(b){b.disabled=false;b.classList.remove('is-picked','is-right')});
    var fb=q('[data-fb]');fb.hidden=true;fb.innerHTML='';
    pips();
    card.focus({preventScroll:true});
    say('Pair '+(i+1)+' of '+round.length+': '+p.a+' and '+p.b+'. Green, amber or red?');
  }
  function answer(v){
    if(done)return;done=true;
    var p=round[i],ok=v===p.v,L=LIGHT[p.v];
    answers.push({ok:ok,v:v});
    qa('.pl-ans').forEach(function(b){b.disabled=true;if(b.dataset.ans===v)b.classList.add('is-picked');if(b.dataset.ans===p.v)b.classList.add('is-right')});
    q('[data-card]').classList.add('pl-card--'+p.v);
    var last=i===round.length-1,isMix=p.u.indexOf('/mix/')===0;
    var fb=q('[data-fb]');
    fb.className='pl-fb pl-fb--'+p.v;
    fb.innerHTML='<p class="pl-fb__res '+(ok?'is-ok':'is-no')+'"><span aria-hidden="true">'+(ok?'✓':'✕')+'</span> '+(ok?'Right!':'Not quite. You said '+LIGHT[v].w+'.')+'</p>'+
      '<p class="pl-fb__light"><span class="pl-word pl-word--'+p.v+'">'+L.i+' '+L.w+'</span> '+esc(L.t)+'</p>'+
      '<p class="pl-fb__why">'+esc(p.w)+'</p>'+
      '<p class="pl-fb__more"><a href="'+esc(p.u)+'">'+(isMix?'Read the full answer: '+esc(p.a)+' + '+esc(p.b):'See this pair in the Can I mix? traffic light')+' <span aria-hidden="true">→</span></a></p>'+
      '<button type="button" class="sq-btn sq-btn--main pl-next" data-next>'+(last?'See my score':'Next pair')+' <span aria-hidden="true">→</span></button>';
    fb.hidden=false;pips();
    say((ok?'Right. ':'Not quite. ')+'The answer is '+L.w+', '+L.t+'. '+p.w);
    var nb=fb.querySelector('[data-next]');nb.addEventListener('click',next);nb.focus({preventScroll:true});
    if(nb.getBoundingClientRect().bottom>innerHeight)fb.scrollIntoView({block:'nearest',behavior:reduce?'auto':'smooth'});
  }
  function next(){if(!done)return;i++;if(i<round.length)ask();else end()}
  function grid(){return answers.map(function(a){return a.ok?'✅':'❌'}).join('')}
  function end(){
    var score=answers.filter(function(a){return a.ok}).length,d=dayNum(),S=mine(),first=false;
    if(mode==='daily'){if(S.mix.days[dayISO(d)]==null){S.mix.days[dayISO(d)]=score;first=true}}
    else{S.mix.best=Math.max(S.mix.best||0,score);S.mix.rounds=(S.mix.rounds||0)+1}
    save(S);renderScores();
    show('end');
    q('[data-end-h]').textContent='You got '+score+' out of 10';
    q('[data-grid]').textContent=grid();
    q('[data-end-msg]').textContent=mode==='daily'?
      'That’s today’s 10 done. '+(first?'':'Your first go today is the one saved. ')+'Come back tomorrow for a new round, or play a practice round now.':
      'Practice round done. Today’s 10 changes once a day, so come back tomorrow for a new one.';
    q('[data-review]').innerHTML=round.map(function(p,k){var a=answers[k],L=LIGHT[p.v];
      return '<li class="'+(a.ok?'is-ok':'is-no')+'"><b>'+esc(p.a)+' + '+esc(p.b)+'</b> <span class="pl-word pl-word--'+p.v+'">'+L.i+' '+L.w+'</span> <span class="pl-review__you">'+(a.ok?'<span aria-hidden="true">✓</span> you got it':'<span aria-hidden="true">✕</span> you said '+LIGHT[a.v].w)+'</span> <a href="'+esc(p.u)+'">Why?</a></li>'}).join('');
    q('[data-share-msg]').textContent='';
    var s=q('[data-screen="end"]');s.focus({preventScroll:true});s.scrollIntoView({block:'start',behavior:'auto'});
    say('Round over. You got '+score+' out of 10. Come back tomorrow for a new round.');
  }
  function share(){
    var canon=document.querySelector('link[rel="canonical"]'),url=canon?canon.href:location.origin+location.pathname;
    var n=answers.filter(function(a){return a.ok}).length;
    var text='Mix or Not? '+(mode==='daily'?dayNice(dayNum()):'practice round')+' · '+n+'/10\n'+grid()+'\n'+url;
    var msg=q('[data-share-msg]');
    function fallback(){msg.innerHTML='Copy this:<br><span class="pl-share-txt">'+esc(text).replace(/\n/g,'<br>')+'</span>'}
    if(navigator.share){navigator.share({text:text}).catch(function(){})}
    else if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(function(){msg.textContent='Copied. Paste it anywhere.'},fallback)}
    else fallback();
  }

  /* ---- input: buttons, keys, swipe ---- */
  qa('.pl-ans').forEach(function(b){b.addEventListener('click',function(){answer(b.dataset.ans)})});
  qa('.pl-mode').forEach(function(b){b.addEventListener('click',function(){start(b.dataset.mode)})});
  q('[data-again]').addEventListener('click',function(){start('practice')});
  q('[data-home]').addEventListener('click',function(){show('start');renderScores();q('.pl-mode').focus()});
  q('[data-share]').addEventListener('click',share);
  q('[data-clear]').addEventListener('click',function(){var S=load();delete S.mix;if(Object.keys(S).length)save(S);else{try{localStorage.removeItem(KEY)}catch(e){}}renderScores();say('Your Mix or Not? scores are cleared.')});
  document.addEventListener('keydown',function(e){
    if(e.altKey||e.ctrlKey||e.metaKey||q('[data-screen="play"]').hidden)return;
    var t=e.target.tagName;if(t==='INPUT'||t==='TEXTAREA'||t==='SELECT'||document.querySelector('.dk:not([hidden])'))return;
    if(!done&&KEYS[e.key]){e.preventDefault();answer(KEYS[e.key])}
    else if(done&&e.key==='Enter'&&t!=='BUTTON'&&t!=='A'){e.preventDefault();next()}
  });
  var card=q('[data-card]'),sx=0,sy=0,drag=false;
  card.addEventListener('pointerdown',function(e){if(done)return;drag=true;sx=e.clientX;sy=e.clientY;try{card.setPointerCapture(e.pointerId)}catch(_){}});
  card.addEventListener('pointermove',function(e){if(!drag||reduce)return;var dx=e.clientX-sx,dy=e.clientY-sy;card.style.transform='translate('+dx+'px,'+Math.min(dy,0)+'px) rotate('+dx/20+'deg)'});
  function up(e){if(!drag)return;drag=false;card.style.transform='';var dx=e.clientX-sx,dy=e.clientY-sy;
    if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy))answer(dx<0?'green':'red');else if(Math.abs(dy)>60)answer('amber')}
  card.addEventListener('pointerup',up);card.addEventListener('pointercancel',function(){drag=false;card.style.transform=''});

  root.classList.add('pl--on');show('start');renderScores();
})();
