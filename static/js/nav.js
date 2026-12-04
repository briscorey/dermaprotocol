/* DermaProtocol main menu: panels, mobile binder, quick find, reading progress */
(function () {
  var dn = document.getElementById('dn');
  if (!dn) return;
  var root = document.documentElement;
  var canHover = window.matchMedia('(hover:hover) and (pointer:fine)').matches;
  var items = [].slice.call(dn.querySelectorAll('.dn__item.has-panel'));
  var openItem = null, tOpen, tClose;

  function setOpen(li, on) {
    var btn = li.querySelector('.dn__caret'), panel = li.querySelector('.dn__panel');
    li.classList.toggle('is-open', on);
    btn.setAttribute('aria-expanded', on ? 'true' : 'false');
    panel.hidden = !on;
  }
  function open(li) {
    if (openItem === li) return;
    if (openItem) setOpen(openItem, false);
    setOpen(li, true); openItem = li;
  }
  function closeAll(focusBack) {
    if (!openItem) return;
    var li = openItem; setOpen(li, false); openItem = null;
    if (focusBack) li.querySelector('.dn__caret').focus();
  }

  items.forEach(function (li) {
    var btn = li.querySelector('.dn__caret'), panel = li.querySelector('.dn__panel');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      if (openItem === li) closeAll(); else {
        open(li);
        var first = panel.querySelector('a'); if (first && e.detail === 0) first.focus();
      }
    });
    if (canHover) {
      li.addEventListener('mouseenter', function () {
        clearTimeout(tClose); clearTimeout(tOpen);
        tOpen = setTimeout(function () { open(li); }, openItem ? 0 : 140);
      });
      li.addEventListener('mouseleave', function () {
        clearTimeout(tOpen);
        tClose = setTimeout(function () { if (openItem === li) closeAll(); }, 260);
      });
    }
    li.addEventListener('focusout', function (e) {
      if (openItem === li && !li.contains(e.relatedTarget)) closeAll();
    });
  });
  document.addEventListener('click', function (e) { if (openItem && !openItem.contains(e.target)) closeAll(); });

  /* ── mobile binder menu ── */
  var burger = document.getElementById('burger'), mob = document.getElementById('mobileNav');
  function setMob(on) {
    mob.classList.toggle('active', on);
    burger.setAttribute('aria-expanded', on ? 'true' : 'false');
    burger.setAttribute('aria-label', on ? 'Close menu' : 'Open menu');
    mob.setAttribute('aria-hidden', on ? 'false' : 'true');
    if (on) mob.removeAttribute('inert'); else mob.setAttribute('inert', '');
    root.classList.toggle('dm-lock', on);
  }
  if (burger && mob) {
    burger.addEventListener('click', function () { setMob(!mob.classList.contains('active')); });
    mob.addEventListener('click', function (e) { if (e.target.closest('a')) setMob(false); });
    window.matchMedia('(min-width:941px)').addEventListener('change', function (m) { if (m.matches) setMob(false); });
  }

  /* ── reading progress + scrolled state ── */
  var bar = document.getElementById('dnProgress'), ticking = false;
  function onScroll() {
    ticking = false;
    var y = window.scrollY, h = root.scrollHeight - window.innerHeight;
    dn.classList.toggle('is-scrolled', y > 8);
    var long = h > window.innerHeight * 1.2;
    dn.classList.toggle('has-progress', long && y > 40);
    if (long && bar) bar.style.setProperty('--p', Math.min(1, Math.max(0, y / h)).toFixed(4));
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* ── quick find palette ── */
  var pal = document.getElementById('dnPalette'), input = document.getElementById('dkInput'), list = document.getElementById('dkList');
  var data = null, loading = null, results = [], sel = 0, lastFocus = null;
  var popular = ['/comparisons/retinol-vs-tretinoin/', '/ingredients/salicylic-acid/', '/mix/', '/supplements/astaxanthin/', '/evidence-scorecard/', '/how-skin-works/', '/protocols/acne/'];
  var gradeName = { strong: 'Strong', moderate: 'Moderate', limited: 'Limited', emerging: 'Emerging', against: 'Against' };

  function load() {
    if (data) return Promise.resolve(data);
    if (!loading) loading = fetch('/index.json').then(function (r) { return r.json(); }).then(function (d) {
      d.forEach(function (p) { p.h = (p.t + ' ' + p.s + ' ' + p.x + ' ' + p.d).toLowerCase(); p.tl = p.t.toLowerCase(); });
      return (data = d);
    }).catch(function () { loading = null; return []; });
    return loading;
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function mark(t, words) {
    var out = esc(t);
    words.forEach(function (w) { if (w.length > 1) out = out.replace(new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>'); });
    return out;
  }
  function search(q) {
    q = q.trim().toLowerCase().replace(/\band\b|\bwith\b|\bcan i\b|\?/g, ' ');
    var words = q.split(/\s+/).filter(Boolean);
    if (!words.length) return { words: [], items: popular.map(function (u) { return data.filter(function (p) { return p.u === u; })[0]; }).filter(Boolean) };
    var scored = [];
    data.forEach(function (p) {
      var s = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        if (p.h.indexOf(w) < 0) return;
        if (p.tl.indexOf(w) === 0) s += 6; else if (p.tl.indexOf(' ' + w) >= 0) s += 4; else if (p.tl.indexOf(w) >= 0) s += 3; else s += 1;
      }
      if (p.k === 'ingredients' || p.k === 'supplements') s += 1.5;
      if (p.k === 'mix' && words.length < 2) s -= 2;
      scored.push([s, p]);
    });
    scored.sort(function (a, b) { return b[0] - a[0] || a[1].t.length - b[1].t.length; });
    return { words: words, items: scored.slice(0, 9).map(function (x) { return x[1]; }) };
  }
  function render() {
    var r = search(input.value);
    results = r.items; sel = 0;
    var html = r.words.length ? '' : '<li class="dk__group" role="presentation">Popular right now</li>';
    if (!results.length) html = '<li class="dk__empty" role="presentation">Nothing found for “' + esc(input.value) + '”. Try one ingredient name, like “niacinamide”.</li>';
    results.forEach(function (p, i) {
      html += '<li class="dk__opt" role="option" id="dk-o' + i + '" data-k="' + p.k + '" aria-selected="' + (i === 0) + '"><a href="' + p.u + '" tabindex="-1">' +
        '<span class="dk__sec">' + esc(p.s) + '</span><span class="dk__t">' + mark(p.t, r.words) +
        (p.g ? '<i class="dn__g g--' + p.g + '" title="' + (gradeName[p.g] || '') + ' evidence"></i>' : '') + '</span>' +
        '<span class="dk__d">' + esc(p.d || '') + '</span></a></li>';
    });
    list.innerHTML = html;
    input.setAttribute('aria-activedescendant', results.length ? 'dk-o0' : '');
  }
  function move(d) {
    if (!results.length) return;
    var opts = list.querySelectorAll('.dk__opt');
    opts[sel].setAttribute('aria-selected', 'false');
    sel = (sel + d + results.length) % results.length;
    opts[sel].setAttribute('aria-selected', 'true');
    opts[sel].scrollIntoView({ block: 'nearest' });
    input.setAttribute('aria-activedescendant', 'dk-o' + sel);
  }
  function openPal() {
    if (mob && mob.classList.contains('active')) setMob(false);
    closeAll();
    lastFocus = document.activeElement;
    pal.hidden = false; root.classList.add('dk-lock');
    input.value = ''; list.innerHTML = '<li class="dk__empty" role="presentation">Opening the index…</li>';
    input.focus();
    load().then(function () { if (!pal.hidden) render(); });
  }
  function closePal() {
    pal.hidden = true; root.classList.remove('dk-lock');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  if (pal) {
    document.getElementById('dnFind').addEventListener('click', openPal);
    [].forEach.call(document.querySelectorAll('[data-find]'), function (b) { b.addEventListener('click', openPal); });
    pal.addEventListener('click', function (e) { if (e.target.hasAttribute('data-close')) closePal(); });
    list.addEventListener('mousemove', function (e) {
      var o = e.target.closest('.dk__opt'); if (!o) return;
      var i = +o.id.slice(4); if (i !== sel) move(i - sel);
    });
    input.addEventListener('input', function () { if (data) render(); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
      else if (e.key === 'Enter' && results[sel]) { e.preventDefault(); location.href = results[sel].u; }
      else if (e.key === 'Tab') e.preventDefault();
    });
    canHover && dn.querySelector('.dn__find').addEventListener('mouseenter', load, { once: true });
  }

  /* ── global keys ── */
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      if (pal && !pal.hidden) { closePal(); return; }
      if (openItem) { closeAll(true); return; }
      if (mob && mob.classList.contains('active')) { setMob(false); burger.focus(); return; }
    }
    var t = e.target, typing = t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
    if (pal && pal.hidden && ((e.key === '/' && !typing) || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k'))) { e.preventDefault(); openPal(); }
  });
})();
