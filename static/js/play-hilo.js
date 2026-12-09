/* DermaProtocol Play: Higher or Lower: Evidence (/play/higher-or-lower/)
   Claims and grades are every `evidence:` entry on the ingredient and supplement pages, embedded at build time by
   layouts/partials/play/hilo-data.html. Scores stay in localStorage "dp-play-v1"; nothing is sent anywhere. */
(function(){
  'use strict';
  var root=document.getElementById('plHilo'),el=document.getElementById('plHiloData');if(!root||!el)return;
  var C=JSON.parse(el.textContent),N=C.length,KEY='dp-play-v1';
  var RANK={strong:5,moderate:4,limited:3,emerging:2,against:1};
  var LVL={strong:4,moderate:3,limited:2,emerging:1,against:4};
  var LABEL={strong:'Strong',moderate:'Moderate',limited:'Limited',emerging:'Emerging',against:'Evidence against'};
  var KEYS={'1':'L','ArrowLeft':'L','2':'S','ArrowDown':'S','ArrowUp':'S','3':'R','ArrowRight':'R'};
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function q(s){return root.querySelector(s)}
  function qa(s){return [].slice.call(root.querySelectorAll(s))}
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  var live=document.getElementById('plLive');
  function say(t){live.textContent='';setTimeout(function(){live.textContent=t},30)}

  /* ---- days and match-ups (daily rule shared with layouts/play/higher-or-lower.html) ---- */
  var T0=Date.UTC(2026,11,1);
  function dayNum(){var d=Math.floor((Date.now()-T0)/864e5);return d<0?0:d}
  function dayISO(d){return new Date(T0+d*864e5).toISOString().slice(0,10)}
  function dayNice(d){return new Date(T0+d*864e5).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'})}
  function bothLimited(a,b){return a.g==='limited'&&b.g==='limited'}
  function dailyPairs(d){
    var start=(d*7)%N,gap=1+d%(Math.floor(N/2)-1),out=[];
    for(var k=0;k<N;k++){var a=C[(start+k)%N],b=C[(start+k+gap)%N];if(!bothLimited(a,b))out.push([a,b])}
    return out;
  }
  function randomPair(){
    for(;;){var a=C[Math.floor(Math.random()*N)],b=C[Math.floor(Math.random()*N)];if(a!==b&&!bothLimited(a,b))return [a,b]}
  }
  function right(p){var ra=RANK[p[0].g],rb=RANK[p[1].g];return ra>rb?'L':ra<rb?'R':'S'}

  /* ---- local scores ---- */
  function load(){try{var s=JSON.parse(localStorage.getItem(KEY));return s&&typeof s==='object'?s:{}}catch(e){return {}}}
  function save(S){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
  function renderScores(){
    var H=(load().hilo)||{},days=H.days||{},n=Object.keys(days).length,t=days[dayISO(dayNum())];
    var parts=['Today’s run: '+(t==null?'not played yet':t)];
    if(H.best!=null)parts.push('best run: '+H.best);
    if(n)parts.push('days played: '+n);
    q('[data-scores-text]').textContent=(n||H.best!=null?'Saved in this browser only. ':'No scores saved yet. Scores stay in this browser only. ')+parts.join(' · ')+'.';
    q('[data-scores]').hidden=false;
    q('[data-daily-status]').textContent=t==null?'':'Done today: a run of '+t+'. Play again for fun.';
  }

  /* ---- game ---- */
  var mode,list,cur,i,hist,done;
  function show(name){qa('.pl-screen').forEach(function(s){s.hidden=s.dataset.screen!==name})}
  function start(m){mode=m;list=m==='daily'?dailyPairs(dayNum()):null;i=0;hist=[];show('play');ask()}
  function meter(g){var n=LVL[g],h='';for(var k=1;k<=4;k++)h+='<span class="ev-meter__seg'+(k<=n?' is-on':'')+'"></span>';
    return '<span class="ev-meter ev-meter--'+g+'"><span class="grade grade--'+g+'">'+LABEL[g]+'</span><span class="ev-meter__track" aria-hidden="true">'+h+'</span></span>'}
  function ask(){
    cur=list?list[i]:randomPair();done=false;
    q('[data-count]').textContent=(mode==='daily'?'Today’s run':'Practice')+' · score '+hist.length;
    ['L','R'].forEach(function(s,k){var c=cur[k];
      q('[data-item="'+s+'"]').textContent=c.i;q('[data-out="'+s+'"]').textContent=c.o;q('[data-g="'+s+'"]').innerHTML='';});
    qa('[data-ans]').forEach(function(b){b.disabled=false;b.classList.remove('is-picked','is-right');
      b.setAttribute('aria-label',b.dataset.ans==='S'?'Same grade':(b.dataset.ans==='L'?'Left: ':'Right: ')+cur[b.dataset.ans==='L'?0:1].i+', '+cur[b.dataset.ans==='L'?0:1].o)});
    var vs=q('.pl-vs');vs.classList.remove('pl-in');if(!reduce){void vs.offsetWidth;vs.classList.add('pl-in')}
    var fb=q('[data-fb]');fb.hidden=true;fb.innerHTML='';
    q('.pl-ask').focus({preventScroll:true});
    say('Which has stronger evidence? Left: '+cur[0].i+', '+cur[0].o+'. Right: '+cur[1].i+', '+cur[1].o+'. Or the same.');
  }
  function answer(v){
    if(done)return;done=true;
    var r=right(cur),ok=v===r,a=cur[0],b=cur[1];
    hist.push({p:cur,v:v,ok:ok});
    qa('[data-ans]').forEach(function(btn){btn.disabled=true;var s=btn.dataset.ans;if(s===v)btn.classList.add('is-picked');if(s===r)btn.classList.add('is-right')});
    q('[data-g="L"]').innerHTML=meter(a.g);q('[data-g="R"]').innerHTML=meter(b.g);
    var why=r==='S'?'Both are '+LABEL[a.g]+', so the answer is Same.':
      (r==='L'?a:b).i+' ('+LABEL[(r==='L'?a:b).g]+') beats '+(r==='L'?b:a).i+' ('+LABEL[(r==='L'?b:a).g]+').';
    var fb=q('[data-fb]');fb.className='pl-fb';
    function note(c){return '<li><b>'+esc(c.i)+' → '+esc(c.o)+':</b> '+meter(c.g)+(c.n?' <span class="pl-fb__note">'+esc(c.n)+'</span>':'')+' <a href="'+esc(c.u)+'#evidence-by-outcome">See the evidence <span aria-hidden="true">→</span></a></li>'}
    fb.innerHTML='<p class="pl-fb__res '+(ok?'is-ok':'is-no')+'"><span aria-hidden="true">'+(ok?'✓':'✕')+'</span> '+(ok?'Right!':'Not this time.')+' '+esc(why)+'</p>'+
      '<ul class="pl-fb__list">'+note(a)+note(b)+'</ul>'+
      '<button type="button" class="sq-btn sq-btn--main pl-next" data-next>'+(ok&&(!list||i<list.length-1)?'Next match-up':'See my score')+' <span aria-hidden="true">→</span></button>';
    fb.hidden=false;
    q('[data-count]').textContent=(mode==='daily'?'Today’s run':'Practice')+' · score '+hist.filter(function(h){return h.ok}).length;
    say((ok?'Right. ':'Not this time. ')+why);
    var nb=fb.querySelector('[data-next]');nb.addEventListener('click',next);nb.focus({preventScroll:true});
    if(nb.getBoundingClientRect().bottom>innerHeight)fb.scrollIntoView({block:'nearest',behavior:reduce?'auto':'smooth'});
  }
  function next(){if(!done)return;var h=hist[hist.length-1];i++;if(h.ok&&(!list||i<list.length))ask();else end()}
  function grid(){return hist.map(function(h){return h.ok?'✅':'❌'}).join('')}
  function end(){
    var score=hist.filter(function(h){return h.ok}).length,d=dayNum(),S=load(),first=false,cleared=list&&hist.length===list.length&&hist[hist.length-1].ok;
    S.hilo=S.hilo||{};S.hilo.days=S.hilo.days||{};
    if(mode==='daily'&&S.hilo.days[dayISO(d)]==null){S.hilo.days[dayISO(d)]=score;first=true}
    var best=S.hilo.best||0;S.hilo.best=Math.max(best,score);save(S);renderScores();
    show('end');
    q('[data-end-h]').textContent=cleared?'You cleared today’s whole run: '+score+'!':'A run of '+score;
    q('[data-grid]').textContent=grid();
    q('[data-end-msg]').textContent=(score>best&&best>0?'That’s your best run so far. ':'')+(mode==='daily'?
      (first?'':'Your first go today is the one saved. ')+'Come back tomorrow for a new run, or try endless practice now.':
      'Today’s run changes once a day, so come back tomorrow for a new one.');
    q('[data-review]').innerHTML=hist.map(function(h){var a=h.p[0],b=h.p[1];
      return '<li class="'+(h.ok?'is-ok':'is-no')+'"><span aria-hidden="true">'+(h.ok?'✓':'✕')+'</span> <a href="'+esc(a.u)+'#evidence-by-outcome">'+esc(a.i)+' → '+esc(a.o)+'</a> <span class="pl-gr pl-gr--'+a.g+'">'+LABEL[a.g]+'</span> vs <a href="'+esc(b.u)+'#evidence-by-outcome">'+esc(b.i)+' → '+esc(b.o)+'</a> <span class="pl-gr pl-gr--'+b.g+'">'+LABEL[b.g]+'</span></li>'}).join('');
    q('[data-share-msg]').textContent='';
    var s=q('[data-screen="end"]');s.focus({preventScroll:true});s.scrollIntoView({block:'start',behavior:'auto'});
    say('Run over: '+score+' in a row. Come back tomorrow for a new run.');
  }
  function share(){
    var canon=document.querySelector('link[rel="canonical"]'),url=canon?canon.href:location.origin+location.pathname;
    var n=hist.filter(function(h){return h.ok}).length;
    var text='Higher or Lower: Evidence · '+(mode==='daily'?dayNice(dayNum()):'practice')+' · run of '+n+'\n'+grid()+'\n'+url;
    var msg=q('[data-share-msg]');
    function fallback(){msg.innerHTML='Copy this:<br><span class="pl-share-txt">'+esc(text).replace(/\n/g,'<br>')+'</span>'}
    if(navigator.share){navigator.share({text:text}).catch(function(){})}
    else if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(function(){msg.textContent='Copied. Paste it anywhere.'},fallback)}
    else fallback();
  }

  qa('[data-ans]').forEach(function(b){b.addEventListener('click',function(){answer(b.dataset.ans)})});
  qa('.pl-mode').forEach(function(b){b.addEventListener('click',function(){start(b.dataset.mode)})});
  q('[data-again]').addEventListener('click',function(){start('practice')});
  q('[data-home]').addEventListener('click',function(){show('start');renderScores();q('.pl-mode').focus()});
  q('[data-share]').addEventListener('click',share);
  q('[data-clear]').addEventListener('click',function(){var S=load();delete S.hilo;if(Object.keys(S).length)save(S);else{try{localStorage.removeItem(KEY)}catch(e){}}renderScores();say('Your Higher or Lower scores are cleared.')});
  document.addEventListener('keydown',function(e){
    if(e.altKey||e.ctrlKey||e.metaKey||q('[data-screen="play"]').hidden)return;
    var t=e.target.tagName;if(t==='INPUT'||t==='TEXTAREA'||t==='SELECT'||document.querySelector('.dk:not([hidden])'))return;
    if(!done&&KEYS[e.key]){e.preventDefault();answer(KEYS[e.key])}
    else if(done&&e.key==='Enter'&&t!=='BUTTON'&&t!=='A'){e.preventDefault();next()}
  });

  root.classList.add('pl--on');show('start');renderScores();
})();
