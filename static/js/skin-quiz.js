/* DermaProtocol: Skin Quiz.
   Four tap-card questions -> a morning and evening routine.
   Every step below is copied (shortened only) from the routine table of the protocol named in `src`,
   or from the pregnancy-friendly routines on /pregnancy-safe-skincare/. Summaries, pregnancy notes and
   "see a doctor" lines come from the pages' own front matter (embedded as #sqData by the layout).
   Nothing is stored or sent anywhere. */
(function () {
  'use strict';
  var root = document.getElementById('sq');
  var dataEl = document.getElementById('sqData');
  if (!root || !dataEl) return;
  var D;
  try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var AVOID = D.avoid || [];   /* ingredients flagged preg: avoid in data/meta.yaml */
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- step building blocks (k = ingredient key, for pregnancy checks; x = extra, dropped in the 2-3 step version) ---- */
  function S(n, why, href, ico, col, k, x) { return { n: n, why: why, href: href, i: ico, c: col, k: k || '', x: !!x }; }
  var ING = '/ingredients/';

  /* Routines, by goal. Source of each in `src`. */
  var R = {
    spots: { src: 'protocols/acne', more: ['best-for/oily-skin', 'best-for/acne-marks'],
      am: [
        S('Benzoyl peroxide 2.5–5% wash', 'Leave on for 1–2 minutes, then rinse. Bleaches towels and pillowcases.', ING + 'benzoyl-peroxide/', 'microbe', 'blue', 'benzoyl-peroxide'),
        S('Lightweight moisturiser', 'Fragrance-free. "Non-comedogenic" isn\'t regulated, so judge by how your skin responds.', '/protocols/acne/', 'bricks', 'teal'),
        S('Sunscreen SPF 30+', 'Acids and retinoids make skin more sun-sensitive, and sun makes dark marks last longer.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen')
      ],
      pm: [
        S('Gentle cleanser', 'Non-stripping and fragrance-free.', '/protocols/acne/', 'droplet', 'blue'),
        S('Adapalene 0.1% (from week 3)', 'A pea-sized amount for the whole face, on dry skin, every other night at first.', ING + 'adapalene/', 'moon', 'purple', 'adapalene'),
        S('Moisturiser', 'Ceramide-based if your skin feels dry or tight.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides')
      ],
      /* pregnancy: acne protocol ("use azelaic acid instead") + pregnancy page acne routine */
      pregSwap: { adapalene: S('Azelaic acid 10–15%', 'Used instead of adapalene in pregnancy: once or twice a day. Check with your doctor or midwife first.', ING + 'azelaic-acid/', 'gem', 'pink', 'azelaic-acid') },
      pregNote: { 'benzoyl-peroxide': 'In pregnancy: only if your doctor agrees.' }
    },
    marks: { src: 'protocols/pigmentation', more: ['best-for/dark-spots', 'best-for/acne-marks'],
      am: [
        S('Gentle cleanser', 'Fragrance-free, non-stripping.', '/protocols/pigmentation/', 'droplet', 'blue'),
        S('Vitamin C serum 10–15%', 'Antioxidant protection and brightening.', ING + 'vitamin-c/', 'citrus', 'orange', 'vitamin-c', true),
        S('Moisturiser', 'Lightweight, hydrating.', '/protocols/pigmentation/', 'bricks', 'teal'),
        S('Sunscreen SPF 50+', 'Critical: UV undoes brightening work. A tinted one with iron oxides also blocks visible light.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen')
      ],
      pm: [
        S('Gentle cleanser', 'Double cleanse to remove sunscreen.', '/protocols/pigmentation/', 'droplet', 'blue'),
        S('Azelaic acid 10–15%', 'Slows the enzyme that makes pigment (tyrosinase) and calms inflammation.', ING + 'azelaic-acid/', 'gem', 'pink', 'azelaic-acid'),
        S('Moisturiser', 'Barrier-supporting.', '/protocols/pigmentation/', 'bricks', 'teal')
      ]
    },
    dry: { src: 'protocols/barrier-repair', sum: 'best-for/dry-skin', more: ['best-for/dry-skin'],
      am: [
        S('Water rinse or very gentle cleanser', 'No foaming, no fragrance.', '/protocols/barrier-repair/', 'droplet', 'blue'),
        S('Ceramide-rich moisturiser', 'Look for ceramides, cholesterol and fatty acids.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides'),
        S('Sunscreen SPF 30+', 'Mineral (physical) if your skin is very reactive.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen')
      ],
      pm: [
        S('Gentle cleanser', 'Cream or oil-based.', '/protocols/barrier-repair/', 'droplet', 'blue'),
        S('Ceramide-rich moisturiser', 'Apply to slightly damp skin.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides'),
        S('Occlusive layer (optional)', 'A thin layer of petrolatum to seal in moisture overnight. Squalane is lighter but seals in less.', ING + 'squalane/', 'layers', 'purple', 'squalane', true)
      ]
    },
    red: { src: 'protocols/rosacea', sum: 'best-for/redness', more: ['best-for/redness', 'protocols/sensitive-skin'],
      am: [
        S('Gentle cream or micellar cleanser', 'No foaming, no fragrance. Lukewarm water only, never hot.', '/protocols/rosacea/', 'droplet', 'blue'),
        S('Azelaic acid 10–15%', 'Reduces bumps. The strong evidence is for 15% (usually prescription); 10% is less studied.', ING + 'azelaic-acid/', 'gem', 'pink', 'azelaic-acid'),
        S('Barrier moisturiser', 'Ceramide-rich, fragrance-free.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides'),
        S('Mineral sunscreen SPF 30+', 'Zinc oxide-based is often tolerated best on reactive skin.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen')
      ],
      pm: [
        S('Gentle cleanser', 'Oil-based or cream, to remove sunscreen.', '/protocols/rosacea/', 'droplet', 'blue'),
        S('Niacinamide 4–5%', 'Barrier support, anti-inflammatory, well tolerated by most rosacea skin.', ING + 'niacinamide/', 'shield', 'green', 'niacinamide', true),
        S('Ceramide moisturiser', 'Same as the morning. Apply generously.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides')
      ]
    },
    ageing: { src: 'protocols/anti-ageing', more: ['best-for/fine-lines'],
      am: [
        S('Gentle cleanser', 'Hydrating, fragrance-free.', '/protocols/anti-ageing/', 'droplet', 'blue'),
        S('Vitamin C serum (10–15% L-ascorbic acid)', 'Antioxidant protection and collagen support, on clean, dry skin.', ING + 'vitamin-c/', 'citrus', 'orange', 'vitamin-c', true),
        S('Moisturiser with hyaluronic acid', 'Hydration and barrier support.', ING + 'hyaluronic-acid/', 'droplet', 'teal', 'hyaluronic-acid'),
        S('Sunscreen SPF 30–50+', 'The single most important anti-ageing step. Apply generously.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen')
      ],
      pm: [
        S('Double cleanse', 'Oil-based cleanser first to remove sunscreen, then a gentle water-based one.', '/protocols/anti-ageing/', 'layers', 'blue'),
        S('Retinoid (retinol 0.3–0.5% or tretinoin 0.025–0.05%)', 'The most evidence-backed anti-ageing active. Start low, increase gradually.', ING + 'retinol/', 'moon', 'purple', 'retinol'),
        S('Ceramide-rich moisturiser', 'Supports the barrier during retinoid use. Apply generously.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides')
      ],
      /* pregnancy: "Fine lines and dullness" routine on /pregnancy-safe-skincare/ */
      pregSwap: { retinol: S('Niacinamide 4–5%', 'On our pregnancy-friendly list for fine lines while retinoids are paused. Considered low risk in pregnancy.', ING + 'niacinamide/', 'shield', 'green', 'niacinamide') }
    },
    basics: { src: 'protocols/general-maintenance', more: [],
      am: [
        S('Gentle cleanser (or water rinse)', 'Fragrance-free. If your skin isn\'t oily in the morning, water alone is fine.', '/protocols/general-maintenance/', 'droplet', 'blue'),
        S('Moisturiser', 'Lightweight for oily skin, richer for dry. Look for ceramides or hyaluronic acid.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides'),
        S('Sunscreen SPF 30+', 'Broad-spectrum, every day: the single highest-impact skincare step.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen')
      ],
      pm: [
        S('Cleanser', 'Double cleanse if you wore sunscreen: oil-based first, then water-based.', '/protocols/general-maintenance/', 'droplet', 'blue'),
        S('Moisturiser', 'Same as the morning, or slightly richer overnight.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides')
      ]
    },
    /* "Just the basics" + sensitive skin -> the Sensitive Skin Protocol */
    basicsSensitive: { src: 'protocols/sensitive-skin', more: ['best-for/redness'],
      am: [
        S('Gentle cream cleanser or water rinse', 'No foaming agents, no fragrance. If water alone feels fine in the morning, skip the cleanser.', '/protocols/sensitive-skin/', 'droplet', 'blue'),
        S('Ceramide moisturiser', 'Fragrance-free, with a short ingredient list.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides'),
        S('Mineral sunscreen SPF 30+', 'Zinc oxide-based is often tolerated best.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen')
      ],
      pm: [
        S('Gentle cleanser', 'Oil-based or cream. One cleanse is usually enough.', '/protocols/sensitive-skin/', 'droplet', 'blue'),
        S('Ceramide moisturiser', 'On slightly damp skin. For sensitive skin, barrier repair is the treatment.', ING + 'ceramides/', 'bricks', 'teal', 'ceramides'),
        S('Occlusive layer (optional)', 'A thin layer of petrolatum, squalane or a balm to seal in moisture overnight.', ING + 'squalane/', 'layers', 'purple', 'squalane', true)
      ]
    }
  };
  var RETINOIDS = ['adapalene', 'retinol', 'retinal', 'tretinoin'];

  /* Skin-type tips: each quotes the matching best-for or protocol page */
  var TIPS = {
    oily: { t: 'Oily skin', x: 'A gentle cleanser and a light moisturiser matter more than stripping products. Skipping moisturiser doesn\'t help.', u: '/best-for/oily-skin/', l: 'Best for oily skin', i: 'sparkle', c: 'yellow' },
    dry: { t: 'Dry skin', x: 'Ceramide moisturisers have the strongest evidence for dryness. Hyaluronic acid needs a cream on top to hold the water in.', u: '/best-for/dry-skin/', l: 'Best for dry skin', i: 'droplet', c: 'blue' },
    combo: { t: 'Combination skin', x: 'Mostly shiny, or mostly tight? Our best-for pages rank ingredients for each.', u: '/best-for/oily-skin/', l: 'Oily skin', u2: '/best-for/dry-skin/', l2: 'Dry skin', i: 'grid', c: 'teal' },
    sensitive: { t: 'Sensitive skin', x: 'Use as few products as possible. Add anything new one at a time, with a patch test, two weeks apart.', u: '/protocols/sensitive-skin/', l: 'Sensitive Skin Protocol', i: 'leaf', c: 'pink' }
  };
  /* Sensitive skin: the protocols' mineral sunscreen line (sensitive-skin, rosacea, barrier-repair) */
  var MINERAL = S('Mineral sunscreen SPF 30+', 'Zinc oxide-based is often tolerated best on sensitive skin.', ING + 'sunscreen/', 'sun', 'yellow', 'sunscreen');

  var ans = {};
  var order = ['goal', 'skin', 'preg', 'effort', 'result'];
  var screens = {};
  root.querySelectorAll('.sq-screen').forEach(function (s) { screens[s.dataset.q] = s; });
  var dots = root.querySelectorAll('.sq-dot');
  var back = root.querySelector('[data-sq-back]');
  var live = root.querySelector('[data-sq-live]');
  var out = root.querySelector('[data-sq-out]');
  var cur = 'goal';
  root.classList.add('sq--on');
  root.querySelector('.sq-top').hidden = false;

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ico(n) { return '<svg class="dd" width="40" height="40" aria-hidden="true"><use href="#dd-' + n + '"/></svg>'; }

  function show(q, dir) {
    var from = screens[cur], to = screens[q];
    if (from === to) return;
    var idx = order.indexOf(q);
    dots.forEach(function (d, i) { d.classList.toggle('is-done', i < idx); d.classList.toggle('is-on', i === idx); if (i === idx) d.setAttribute('aria-current', 'step'); else d.removeAttribute('aria-current'); });
    back.hidden = idx === 0;
    from.hidden = true;
    to.hidden = false;
    to.classList.remove('sq-in--l', 'sq-in--r');
    if (!reduce) { void to.offsetWidth; to.classList.add(dir < 0 ? 'sq-in--l' : 'sq-in--r'); }
    cur = q;
    var h = to.querySelector('.sq-q');
    live.textContent = q === 'result' ? 'Your routine is ready.' : (h ? h.textContent : '');
    var f = q === 'result' ? to : to.querySelector('.sq-card');
    if (f) f.focus({ preventScroll: true });
    var top = root.getBoundingClientRect().top;
    if (top < 0) root.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }

  root.querySelectorAll('.sq-screen[data-q] .sq-card').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var scr = btn.closest('.sq-screen');
      var q = scr.dataset.q;
      ans[q] = btn.dataset.v;
      scr.querySelectorAll('.sq-card').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      var next = order[order.indexOf(q) + 1];
      if (next === 'result') { render(); confetti(); }
      btn.classList.add('is-picked');
      setTimeout(function () { btn.classList.remove('is-picked'); show(next, 1); }, reduce ? 0 : 220);
    });
  });
  back.addEventListener('click', function () { var i = order.indexOf(cur); if (i > 0) show(order[i - 1], -1); });

  /* ---- build the routine from the answers ---- */
  function build(a) {
    var key = a.goal;
    if (a.goal === 'basics' && a.skin === 'sensitive') key = 'basicsSensitive';
    var r = R[key];
    var preg = a.preg === 'yes';
    var dropped = [];
    function prep(list) {
      var outl = [];
      list.forEach(function (s0) {
        var s = s0;
        if (preg && r.pregSwap && r.pregSwap[s.k]) s = r.pregSwap[s.k];
        if (a.skin === 'sensitive' && s.k === 'sunscreen' && !/Mineral/.test(s.n)) s = MINERAL;
        var note = '';
        if (preg && r.pregNote && r.pregNote[s.k]) note = r.pregNote[s.k];
        if (!preg && RETINOIDS.indexOf(s.k) > -1) note = 'Not for use in pregnancy or when trying to conceive.';
        /* safety net: nothing the site flags "avoid in pregnancy" reaches a pregnant user */
        if (preg && (AVOID.indexOf(s.k) > -1 || RETINOIDS.indexOf(s.k) > -1)) return;
        if (a.effort === 'quick' && s.x) { dropped.push(s.n); return; }
        outl.push({ s: s, note: note });
      });
      return outl;
    }
    return { key: key, r: r, am: prep(r.am), pm: prep(r.pm), dropped: dropped, preg: preg };
  }

  function card(item, i, when) {
    var s = item.s;
    return '<li class="sq-step" style="--c:var(--pl-' + s.c + ');--d:' + (i * 70) + 'ms">' +
      '<span class="sq-step__n" aria-hidden="true">' + (i + 1) + '</span>' +
      '<span class="sq-step__ico">' + ico(s.i) + '</span>' +
      '<span class="sq-step__body"><a class="sq-step__t" href="' + s.href + '">' + esc(s.n) + '</a>' +
      '<span class="sq-step__why">' + esc(s.why) + '</span>' +
      (item.note ? '<span class="sq-step__note">' + esc(item.note) + '</span>' : '') + '</span></li>';
  }

  function render() {
    var b = build(ans);
    var src = D.src[b.r.src] || {};
    var sum = D.src[b.r.sum || b.r.src] || src;
    var h = '';
    /* the source page's own one-line answer (skipped for pregnant users where it names the retinoid we swap out) */
    var sa = sum.sa || '';
    if (b.preg && b.r.pregSwap) sa = '';
    h += '<p class="sq-from">Built from the <a href="' + src.u + '">' + esc(src.t) + ' protocol</a>' + (b.r.sum ? ' and <a href="' + sum.u + '">' + esc(sum.t) + '</a>' : '') + '.</p>';
    if (sa) h += '<p class="sq-sum">' + esc(sa) + '</p>';
    if (b.preg) {
      h += '<div class="sq-preg"><span class="sq-preg__ico">' + ico('heart') + '</span><div><b>Pregnant or trying</b>' +
        '<p>Retinoids (adapalene, retinol, retinal, tretinoin) are left out of this routine.' + (src.preg ? ' ' + esc(src.preg) : '') + '</p>' +
        '<a href="/pregnancy-safe-skincare/">Pregnancy-safe skincare: every ingredient checked →</a></div></div>';
    } else if (ans.preg === 'skip') {
      h += '<p class="sq-hint">' + ico('heart') + ' If you are or could be pregnant, see <a href="/pregnancy-safe-skincare/">pregnancy-safe skincare</a>: retinoids are avoided.</p>';
    }
    h += '<div class="sq-routine">';
    h += '<div class="sq-col sq-col--am"><h3 class="sq-col__h">' + ico('sun') + ' Morning</h3><ol class="sq-steps">' + b.am.map(function (x, i) { return card(x, i, 'am'); }).join('') + '</ol></div>';
    h += '<div class="sq-col sq-col--pm"><h3 class="sq-col__h">' + ico('moon') + ' Evening</h3><ol class="sq-steps">' + b.pm.map(function (x, i) { return card(x, i, 'pm'); }).join('') + '</ol></div>';
    h += '</div>';
    if (ans.effort === 'quick') {
      h += b.dropped.length
        ? '<p class="sq-hint">' + ico('clock') + ' The full plan also adds: <b>' + b.dropped.map(esc).join(', ') + '</b>. Add one new product at a time once this is a habit.</p>'
        : '<p class="sq-hint">' + ico('clock') + ' Good news: this plan is already as short as it gets.</p>';
    }
    var tip = TIPS[ans.skin];
    if (tip && !(b.key === 'basicsSensitive')) {
      h += '<div class="sq-tip" style="--c:var(--pl-' + tip.c + ')"><span class="sq-tip__ico">' + ico(tip.i) + '</span><div><b>' + esc(tip.t) + '</b><p>' + esc(tip.x) + '</p>' +
        '<a href="' + tip.u + '">' + esc(tip.l) + ' →</a>' + (tip.u2 ? ' · <a href="' + tip.u2 + '">' + esc(tip.l2) + ' →</a>' : '') + '</div></div>';
    }
    if (b.r.more && b.r.more.length) {
      h += '<p class="sq-more">Go deeper: ' + b.r.more.map(function (k) { var p = D.src[k]; return p ? '<a href="' + p.u + '">' + esc(p.t) + '</a>' : ''; }).filter(Boolean).join(' · ') + '</p>';
    }
    h += '<div class="sq-cta"><a class="sq-btn sq-btn--main" href="' + src.u + '">See the full protocol →</a><a class="sq-btn" href="/can-i-mix/">Check your mix →</a><button type="button" class="sq-btn sq-btn--ghost" data-sq-again>Start again ↺</button></div>';
    var doc = src.doc;
    h += '<div class="sq-doc"><b>Educational, not medical advice.</b> Add one new product at a time and patch test first.' + (doc ? ' See a doctor if ' + esc(doc) : ' See a doctor if your skin is painful, worsening or not improving.') + '</div>';
    out.innerHTML = h;
    out.querySelector('[data-sq-again]').addEventListener('click', function () {
      ans = {};
      root.querySelectorAll('.sq-card[aria-pressed]').forEach(function (c) { c.removeAttribute('aria-pressed'); });
      show('goal', -1);
    });
  }

  function confetti() {
    if (reduce) return;
    var c = screens.result.querySelector('.sq-confetti');
    var cols = ['pink', 'orange', 'yellow', 'green', 'blue', 'purple', 'teal'];
    var h = '';
    for (var i = 0; i < 26; i++) {
      h += '<i style="--x:' + Math.round(Math.random() * 100) + '%;--r:' + Math.round(Math.random() * 360) + 'deg;--dl:' + Math.round(Math.random() * 300) + 'ms;--c:var(--pl-' + cols[i % cols.length] + ')"></i>';
    }
    c.innerHTML = h;
    setTimeout(function () { c.innerHTML = ''; }, 2200);
  }

  /* test hook for automated checks (read-only) */
  root._sqBuild = build;
})();
