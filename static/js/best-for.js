/* Ingredient finder: switch concern, filter for pregnancy and sensitive skin. */
(function () {
  var root = document.getElementById('bfFinder');
  if (!root) return;
  var chips = [].slice.call(root.querySelectorAll('.bf-chip'));
  var panels = [].slice.call(root.querySelectorAll('.bf-panel'));
  var preg = document.getElementById('bfPreg'), sens = document.getElementById('bfSens');
  var KEY = 'dp-finder';

  function apply() {
    var p = preg.checked, s = sens.checked;
    root.classList.toggle('is-preg', p);
    root.classList.toggle('is-sens', s);
    panels.forEach(function (panel) {
      var list = panel.querySelector('.bf-mini');
      var rows = [].slice.call(list.children);
      rows.sort(function (a, b) {
        var pa = p && a.dataset.preg === 'avoid' ? 1 : 0, pb = p && b.dataset.preg === 'avoid' ? 1 : 0;
        if (pa !== pb) return pa - pb;
        var ia = s && a.dataset.irr === '1' ? 1 : 0, ib = s && b.dataset.irr === '1' ? 1 : 0;
        if (ia !== ib) return ia - ib;
        return +a.dataset.rank - +b.dataset.rank;
      }).forEach(function (r) { list.appendChild(r); });
    });
    try { localStorage.setItem(KEY, JSON.stringify({ p: p, s: s, k: current })); } catch (e) {}
  }
  var current = chips[0].dataset.k;
  function pick(k, focus) {
    current = k;
    chips.forEach(function (c) { var on = c.dataset.k === k; c.setAttribute('aria-checked', on); c.tabIndex = on ? 0 : -1; if (on && focus) c.focus(); });
    panels.forEach(function (pn) { pn.hidden = pn.dataset.k !== k; });
    apply();
  }
  chips.forEach(function (c, i) {
    c.addEventListener('click', function () { pick(c.dataset.k); });
    c.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
      if (d) { e.preventDefault(); pick(chips[(i + d + chips.length) % chips.length].dataset.k, true); }
    });
  });
  preg.addEventListener('change', apply); sens.addEventListener('change', apply);
  try {
    var saved = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (saved) { preg.checked = !!saved.p; sens.checked = !!saved.s; if (saved.k && chips.some(function (c) { return c.dataset.k === saved.k; })) current = saved.k; }
  } catch (e) {}
  var hash = location.hash.slice(1);
  if (hash && chips.some(function (c) { return c.dataset.k === hash; })) current = hash;
  pick(current);
})();
