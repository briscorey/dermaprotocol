/* DermaProtocol My Routine: order steps, flag clashes, plan the week, save locally, share by link. */
(function () {
  var root = document.getElementById('myRoutine');
  if (!root) return;
  var PAIRS = JSON.parse(document.getElementById('mrPairs').textContent);
  // o = order within a session (lower first). s = site slug for mix checks. k = strong active class (one per night). fam = colour.
  var T = [
    ['cleanser', 'Cleanser', { o: 10, fam: 'base' }],
    ['bpwash', 'Benzoyl peroxide wash', { o: 12, s: 'benzoyl-peroxide', k: 'bp', fam: 'antimicrobial', p: '/ingredients/benzoyl-peroxide/' }],
    ['toner', 'Toner (no acids)', { o: 20, fam: 'base' }],
    ['aha', 'AHA (glycolic, lactic, mandelic)', { o: 30, s: 'glycolic-acid', k: 'acid', fam: 'exfoliant', p: '/ingredients/glycolic-acid/', pmOnly: 1 }],
    ['bha', 'BHA (salicylic acid) leave-on', { o: 30, s: 'salicylic-acid', k: 'acid', fam: 'exfoliant', p: '/ingredients/salicylic-acid/' }],
    ['vitc', 'Vitamin C serum', { o: 35, s: 'vitamin-c', fam: 'antioxidant', p: '/ingredients/vitamin-c/', amBest: 1 }],
    ['niacinamide', 'Niacinamide serum', { o: 40, s: 'niacinamide', fam: 'brightener', p: '/ingredients/niacinamide/' }],
    ['txa', 'Tranexamic acid serum', { o: 40, s: 'tranexamic-acid', fam: 'brightener', p: '/ingredients/tranexamic-acid/' }],
    ['arbutin', 'Alpha-arbutin serum', { o: 40, s: 'alpha-arbutin', fam: 'brightener', p: '/ingredients/alpha-arbutin/' }],
    ['azelaic', 'Azelaic acid', { o: 45, s: 'azelaic-acid', fam: 'antimicrobial', p: '/ingredients/azelaic-acid/' }],
    ['ha', 'Hyaluronic acid serum', { o: 42, s: 'hyaluronic-acid', fam: 'barrier', p: '/ingredients/hyaluronic-acid/' }],
    ['peptides', 'Peptide serum', { o: 44, s: 'peptides', fam: 'antioxidant', p: '/ingredients/peptides/' }],
    ['retinol', 'Retinol', { o: 50, s: 'retinol', k: 'retinoid', fam: 'retinoid', p: '/ingredients/retinol/', pmOnly: 1 }],
    ['retinal', 'Retinal', { o: 50, s: 'retinol', k: 'retinoid', fam: 'retinoid', p: '/ingredients/retinal/', pmOnly: 1 }],
    ['adapalene', 'Adapalene', { o: 50, s: 'adapalene', k: 'retinoid', fam: 'retinoid', p: '/ingredients/adapalene/', pmOnly: 1 }],
    ['tretinoin', 'Tretinoin (prescription)', { o: 50, s: 'tretinoin', k: 'retinoid', fam: 'retinoid', p: '/ingredients/tretinoin/', pmOnly: 1 }],
    ['bpgel', 'Benzoyl peroxide gel', { o: 52, s: 'benzoyl-peroxide', k: 'bp', fam: 'antimicrobial', p: '/ingredients/benzoyl-peroxide/' }],
    ['rx', 'Other prescription cream', { o: 54, fam: 'retinoid' }],
    ['eye', 'Eye cream', { o: 60, fam: 'base' }],
    ['moist', 'Moisturiser', { o: 70, s: 'ceramides', fam: 'barrier', p: '/ingredients/ceramides/' }],
    ['oil', 'Face oil or balm', { o: 80, fam: 'barrier' }],
    ['spf', 'Sunscreen', { o: 90, s: 'sunscreen', fam: 'sun', p: '/ingredients/sunscreen/', amOnly: 1 }],
    ['other', 'Something else', { o: 65, fam: 'base' }]
  ];
  var TYPE = {}; T.forEach(function (t) { TYPE[t[0]] = Object.assign({ id: t[0], label: t[1] }, t[2]); });
  var DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  var KEY = 'dp-routine', state = { items: [] }, seq = 1;

  var sel = document.getElementById('mrType');
  sel.innerHTML = T.map(function (t) { return '<option value="' + t[0] + '">' + t[1] + '</option>'; }).join('');
  sel.value = 'moist';

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function load() {
    var m = location.hash.match(/^#r=(.+)$/);
    if (m) { try { state = JSON.parse(decodeURIComponent(escape(atob(m[1])))); history.replaceState(null, '', location.pathname); save(); return; } catch (e) {} }
    try { var s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && s.items) state = s; } catch (e) {}
  }
  function nextId() { var m = 0; state.items.forEach(function (i) { m = Math.max(m, i.id); }); return m + 1; }

  // spread a frequency across the week, avoiding nights already taken by another strong active
  function defaultDays(freq, taken) {
    var n = freq === 'alt' ? 4 : +freq; if (n >= 7) return [0, 1, 2, 3, 4, 5, 6];
    var pref = { 4: [0, 2, 4, 6], 3: [0, 2, 4], 2: [1, 4], 1: [5] }[n] || [0, 2, 4];
    var out = pref.filter(function (d) { return !taken[d]; });
    for (var d = 0; out.length < n && d < 7; d++) if (out.indexOf(d) < 0 && !taken[d]) out.push(d);
    for (d = 0; out.length < n && d < 7; d++) if (out.indexOf(d) < 0) out.push(d);
    return out.sort();
  }
  function takenNights(exceptId) {
    var t = {}; state.items.forEach(function (i) { if (i.id !== exceptId && TYPE[i.t].k && i.w !== 'am') i.days.forEach(function (d) { t[d] = 1; }); }); return t;
  }
  function add(type, name, when, freq) {
    var ty = TYPE[type];
    if (ty.pmOnly && when !== 'pm') when = 'pm';
    if (ty.amOnly) when = 'am';
    var days = ty.k ? defaultDays(freq, takenNights()) : defaultDays(freq, {});
    state.items.push({ id: nextId(), t: type, n: name || '', w: when, f: freq, days: days });
    save(); render();
  }

  function session(which) {
    return state.items.filter(function (i) { return i.w === which || i.w === 'both'; }).sort(function (a, b) { return TYPE[a.t].o - TYPE[b.t].o; });
  }
  function freqLabel(i) { return i.days.length === 7 ? 'Every day' : i.days.map(function (d) { return DAYS[d]; }).join(', '); }
  function renderSteps(which) {
    var el = document.getElementById(which === 'am' ? 'mrAm' : 'mrPm'), s = session(which);
    if (!s.length) { el.innerHTML = '<li class="mr-empty">Nothing yet. Add a product above.</li>'; return; }
    el.innerHTML = s.map(function (i) {
      var ty = TYPE[i.t];
      return '<li class="mr-step fam--' + ty.fam + '"><span class="mr-step__dot" aria-hidden="true"></span><div class="mr-step__b"><b>' + (ty.p ? '<a href="' + ty.p + '">' + esc(ty.label) + '</a>' : esc(ty.label)) + '</b>' + (i.n ? '<span class="mr-step__n">' + esc(i.n) + '</span>' : '') + '<span class="mr-step__f">' + freqLabel(i) + '</span></div><button type="button" class="mr-x" data-del="' + i.id + '" aria-label="Remove ' + esc(ty.label) + '">×</button></li>';
    }).join('');
  }
  function pairOf(a, b) {
    for (var i = 0; i < PAIRS.length; i++) { var p = PAIRS[i]; if ((p.a === a && p.b === b) || (p.a === b && p.b === a)) return p; }
    return null;
  }
  function checks() {
    var out = [], am = session('am'), pm = session('pm'), all = state.items;
    var has = function (arr, f) { return arr.some(function (i) { return f(TYPE[i.t]); }); };
    if (!all.length) return '<div class="lc-v lc-v--warn"><span class="lc-v__i">!</span><div><b class="lc-v__t">Add your products to see checks</b><p>Start with the basics: a cleanser, a moisturiser and a sunscreen.</p></div></div>';
    if (!has(am, function (t) { return t.id === 'spf'; })) out.push(['bad', 'No sunscreen in the morning', 'Daily SPF 30+ is the single best-evidenced step for preventing skin ageing, and essential if you use retinoids or acids.', '/ingredients/sunscreen/']);
    else out.push(['ok', 'Sunscreen is in', 'Apply it last in the morning, generously.', null]);
    if (!has(all, function (t) { return t.id === 'moist'; })) out.push(['warn', 'No moisturiser', 'A plain moisturiser helps your skin tolerate actives, especially retinoids and acids.', '/ingredients/ceramides/']);
    // strong actives on the same night
    var clash = [];
    for (var d = 0; d < 7; d++) {
      var night = pm.filter(function (i) { return TYPE[i.t].k && i.days.indexOf(d) >= 0; });
      var kinds = {}; night.forEach(function (i) { kinds[TYPE[i.t].k] = TYPE[i.t].label; });
      var ks = Object.keys(kinds); if (ks.length > 1) clash.push(DAYS[d] + ' (' + ks.map(function (k) { return kinds[k]; }).join(' + ') + ')');
    }
    if (clash.length) out.push(['bad', 'Two strong actives on the same night', clash.join('; ') + '. Move one to another night in the week planner below.', '/mix/']);
    // mix-page verdicts within a session
    [['am', am], ['pm', pm]].forEach(function (pair) {
      var s = pair[1];
      for (var x = 0; x < s.length; x++) for (var y = x + 1; y < s.length; y++) {
        var a = TYPE[s[x].t], b = TYPE[s[y].t]; if (!a.s || !b.s || a.s === b.s) continue;
        var shared = s[x].days.some(function (dd) { return s[y].days.indexOf(dd) >= 0; }); if (!shared) continue;
        var p = pairOf(a.s, b.s);
        if (p && (p.v === 'separate' || p.v === 'avoid')) out.push([p.v === 'avoid' ? 'bad' : 'warn', a.label + ' + ' + b.label + ' in the same ' + (pair[0] === 'am' ? 'morning' : 'evening'), p.s, p.u]);
      }
    });
    if (has(am, function (t) { return t.k === 'retinoid'; })) out.push(['warn', 'Retinoid in the morning', 'Most retinoids break down in sunlight; use them at night.', '/ingredients/retinol/']);
    var vc = pm.filter(function (i) { return i.t === 'vitc'; }); if (vc.length) out.push(['warn', 'Vitamin C at night', 'It works, but it is most useful in the morning under sunscreen, as extra protection against UV damage.', '/ingredients/vitamin-c/']);
    var actives = all.filter(function (i) { return TYPE[i.t].k; }); var kinds = {}; actives.forEach(function (i) { kinds[TYPE[i.t].k] = 1; });
    if (Object.keys(kinds).length >= 3) out.push(['warn', 'Lots of strong actives', 'Retinoids, acids and benzoyl peroxide together is a lot for most skin. Dermatologists see irritation from busy routines often; consider dropping one.', '/protocols/barrier-repair/']);
    if (!clash.length && !out.some(function (o) { return o[0] === 'bad'; })) out.push(['ok', 'No clashes found', 'Nothing in your routine is flagged as a bad combination. Introduce new products one at a time, two weeks apart.', null]);
    var rank = { bad: 0, warn: 1, ok: 2 };
    return out.sort(function (a, b) { return rank[a[0]] - rank[b[0]]; }).map(function (o) {
      return '<div class="lc-v lc-v--' + o[0] + '"><span class="lc-v__i" aria-hidden="true">' + (o[0] === 'ok' ? '✓' : o[0] === 'warn' ? '!' : '✕') + '</span><div><b class="lc-v__t">' + esc(o[1]) + '</b><p>' + esc(o[2]) + (o[3] ? ' <a href="' + o[3] + '">Learn more</a>' : '') + '</p></div></div>';
    }).join('');
  }
  function renderWeek() {
    var el = document.getElementById('mrWeek');
    var acts = state.items.filter(function (i) { return i.days.length < 7 || TYPE[i.t].k; });
    if (!acts.length) { el.innerHTML = '<p class="mr-empty">Products you don\'t use every day, and strong actives, will appear here.</p>'; return; }
    var h = '<table class="mr-table"><thead><tr><th scope="col">Product</th>' + DAYS.map(function (d) { return '<th scope="col">' + d + '</th>'; }).join('') + '</tr></thead><tbody>';
    acts.forEach(function (i) {
      var ty = TYPE[i.t];
      h += '<tr class="fam--' + ty.fam + '"><th scope="row">' + esc(ty.label) + '<span>' + (i.w === 'am' ? 'AM' : i.w === 'pm' ? 'PM' : 'AM + PM') + '</span></th>' + DAYS.map(function (d, di) {
        var on = i.days.indexOf(di) >= 0; return '<td><button type="button" class="mr-day' + (on ? ' on' : '') + '" data-id="' + i.id + '" data-d="' + di + '" aria-pressed="' + on + '" aria-label="' + esc(ty.label) + ' on ' + d + '"></button></td>';
      }).join('') + '</tr>';
    });
    el.innerHTML = h + '</tbody></table>';
  }
  function render() {
    renderSteps('am'); renderSteps('pm');
    document.getElementById('mrChecks').innerHTML = checks();
    renderWeek();
  }

  root.addEventListener('click', function (e) {
    var del = e.target.closest('[data-del]'); if (del) { state.items = state.items.filter(function (i) { return i.id !== +del.dataset.del; }); save(); render(); return; }
    var day = e.target.closest('.mr-day');
    if (day) { var it = state.items.filter(function (i) { return i.id === +day.dataset.id; })[0], d = +day.dataset.d, k = it.days.indexOf(d);
      if (k >= 0) { if (it.days.length > 1) it.days.splice(k, 1); } else { it.days.push(d); it.days.sort(); }
      save(); render(); var b = root.querySelector('.mr-day[data-id="' + it.id + '"][data-d="' + d + '"]'); if (b) b.focus(); return; }
    var pre = e.target.closest('[data-preset]'); if (pre) { preset(pre.dataset.preset); }
  });
  document.getElementById('mrAddBtn').addEventListener('click', function () {
    add(sel.value, document.getElementById('mrName').value.trim(), document.getElementById('mrWhen').value, document.getElementById('mrFreq').value);
    document.getElementById('mrName').value = '';
    document.getElementById('mrMsg').textContent = 'Added. Saved in this browser.';
  });
  sel.addEventListener('change', function () {
    var ty = TYPE[sel.value], w = document.getElementById('mrWhen'), f = document.getElementById('mrFreq');
    if (ty.pmOnly) w.value = 'pm'; else if (ty.amOnly || ty.amBest) w.value = 'am'; else if (['cleanser', 'moist'].indexOf(ty.id) >= 0) w.value = 'both';
    f.value = ty.k === 'retinoid' || ty.k === 'acid' ? '3' : '7';
  });
  function preset(name) {
    state.items = [];
    var P = { basic: [['cleanser', 'both', '7'], ['moist', 'both', '7'], ['spf', 'am', '7']],
      acne: [['cleanser', 'both', '7'], ['bpwash', 'am', '7'], ['moist', 'both', '7'], ['spf', 'am', '7'], ['adapalene', 'pm', 'alt']],
      ageing: [['cleanser', 'both', '7'], ['vitc', 'am', '7'], ['moist', 'both', '7'], ['spf', 'am', '7'], ['retinol', 'pm', '3'], ['niacinamide', 'pm', '7']] }[name];
    P.forEach(function (p) { add(p[0], '', p[1], p[2]); });
    document.getElementById('mrMsg').textContent = 'Loaded. Edit it to match what you actually use.';
  }
  document.getElementById('mrShare').addEventListener('click', function () {
    var u = location.origin + location.pathname + '#r=' + btoa(unescape(encodeURIComponent(JSON.stringify(state))));
    var m = document.getElementById('mrMsg');
    (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { m.textContent = 'Share link copied. Anyone who opens it gets a copy of this routine.'; }, function () { m.textContent = u; });
  });
  document.getElementById('mrClear').addEventListener('click', function () { if (state.items.length && !root.querySelector('.mr-clear.confirm')) { this.classList.add('confirm'); this.textContent = 'Tap again to clear'; return; } state.items = []; save(); render(); this.classList.remove('confirm'); this.textContent = 'Start again'; });
  load(); render();

  /* Prefill from ?add=retinol or ?add=vitamin-c,niacinamide (type ids or site slugs). Selects the product in the
     "Add a product" form so the reader confirms when and how often; nothing is added or saved until they press Add.
     Several items queue up: after each Add the next one is selected. Unknown keys get a gentle note. */
  (function () {
    var q; try { q = new URLSearchParams(location.search).get('add'); } catch (e) { return; }
    if (!q) return;
    var BY = { 'lactic-acid': 'aha', 'mandelic-acid': 'aha', squalane: 'oil', 'benzoyl-peroxide': 'bpgel' };
    T.forEach(function (t) { var p = t[2].p; if (p) { var s = p.split('/')[2]; if (s && !BY[s]) BY[s] = t[0]; } });
    var want = [], miss = [];
    q.split(',').slice(0, 6).forEach(function (k) { k = k.toLowerCase().trim().slice(0, 40); if (!k) return; var id = TYPE[k] && k !== 'other' ? k : BY[k]; if (id && want.indexOf(id) < 0) want.push(id); else if (!id) miss.push(k); });
    var btn = document.getElementById('mrAddBtn'), form = root.querySelector('.mr-form'), msg = document.createElement('p');
    msg.className = 'lc-status mr-prefill-note'; msg.setAttribute('aria-live', 'polite'); form.parentNode.insertBefore(msg, form.nextSibling);
    function pick() {
      var id = want.shift(); if (!id) return false;
      sel.value = id; sel.dispatchEvent(new Event('change'));
      var have = state.items.some(function (i) { return i.t === id; });
      msg.textContent = TYPE[id].label + ' is selected' + (have ? ' (you already have one in your routine)' : '') + '. Check when and how often, then press "Add to routine".' + (want.length ? ' ' + TYPE[want[0]].label + ' comes next.' : '');
      root.querySelector('.mr-add').classList.add('mr-add--prefill');
      return true;
    }
    if (!pick() && miss.length) msg.textContent = 'That product isn\'t in the list yet. Choose "Something else" and type its name.';
    btn.addEventListener('click', function () { if (want.length) setTimeout(pick, 0); else { msg.textContent = 'Added. See your morning and evening steps below.'; root.querySelector('.mr-add').classList.remove('mr-add--prefill'); } });
  })();
})();
