/* Cost-per-active calculator: monthly cost, days a bottle lasts, cost per 1% active. */
(function () {
  var app = document.getElementById('cpaApp'); if (!app) return;
  var rowsEl = document.getElementById('cpaRows'), outEl = document.getElementById('cpaOut');
  var USE = [['0.3', 'Serum: a few drops (0.3 ml)'], ['0.5', 'Face cream: a pea or two (0.5 ml)'], ['1.2', 'Sunscreen, face only (1.2 ml)'], ['2', 'Sunscreen, face and neck (2 ml)'], ['1', 'Cleanser (1 ml)']];
  var COL = ['var(--hl-strong)', 'var(--dn-blue)', 'var(--hl-limited)'];
  var KEY = 'dp-cpa', rows;
  try { rows = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  if (!rows) rows = [{ n: 'Product A', p: '12', s: '30', a: '10', u: '0.3', t: '1' }, { n: 'Product B', p: '38', s: '30', a: '15', u: '0.3', t: '1' }];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function drawRows() {
    rowsEl.innerHTML = rows.map(function (r, i) {
      return '<fieldset class="cpa-row lc-card" style="--c:' + COL[i] + '"><legend>Product ' + (i + 1) + (rows.length > 1 ? ' <button type="button" class="mr-x" data-rm="' + i + '" aria-label="Remove product ' + (i + 1) + '">×</button>' : '') + '</legend>' +
        '<label>Name<input data-i="' + i + '" data-k="n" value="' + esc(r.n) + '" maxlength="40"></label>' +
        '<label>Price<input data-i="' + i + '" data-k="p" inputmode="decimal" value="' + esc(r.p) + '"></label>' +
        '<label>Size (ml)<input data-i="' + i + '" data-k="s" inputmode="decimal" value="' + esc(r.s) + '"></label>' +
        '<label>Active % <small>(optional)</small><input data-i="' + i + '" data-k="a" inputmode="decimal" value="' + esc(r.a) + '"></label>' +
        '<label>Amount each time<select data-i="' + i + '" data-k="u">' + USE.map(function (u) { return '<option value="' + u[0] + '"' + (u[0] === r.u ? ' selected' : '') + '>' + u[1] + '</option>'; }).join('') + '</select></label>' +
        '<label>How often<select data-i="' + i + '" data-k="t"><option value="2"' + (r.t === '2' ? ' selected' : '') + '>Twice a day</option><option value="1"' + (r.t === '1' ? ' selected' : '') + '>Once a day</option><option value="0.5"' + (r.t === '0.5' ? ' selected' : '') + '>Every other day</option><option value="0.43"' + (r.t === '0.43' ? ' selected' : '') + '>3 times a week</option></select></label></fieldset>';
    }).join('') + (rows.length < 3 ? '<button type="button" class="tl-btn cpa-add" id="cpaAdd">+ Add a product to compare</button>' : '');
  }
  function num(v) { var n = parseFloat(String(v).replace(',', '.')); return isFinite(n) && n > 0 ? n : 0; }
  function calc() {
    try { localStorage.setItem(KEY, JSON.stringify(rows)); } catch (e) {}
    var res = rows.map(function (r, i) {
      var p = num(r.p), s = num(r.s), a = num(r.a), perDay = num(r.u) * num(r.t);
      if (!p || !s || !perDay) return null;
      var days = s / perDay, month = p / days * 30.4;
      return { i: i, n: r.n || 'Product ' + (i + 1), days: days, month: month, perMl: p / s, perPct: a ? month / a : null };
    });
    var ok = res.filter(Boolean); if (!ok.length) { outEl.innerHTML = '<p class="lc-status">Enter a price and size to see the results.</p>'; return; }
    var maxM = Math.max.apply(null, ok.map(function (r) { return r.month; })), minM = Math.min.apply(null, ok.map(function (r) { return r.month; }));
    var pcts = ok.filter(function (r) { return r.perPct; }), minP = pcts.length ? Math.min.apply(null, pcts.map(function (r) { return r.perPct; })) : null;
    var h = '<h2 class="lc-h"><span class="bf-step__n">=</span> Monthly cost at your usage</h2><div class="cpa-bars">';
    ok.forEach(function (r) {
      h += '<div class="cpa-bar" style="--c:' + COL[r.i] + '"><span class="cpa-bar__n">' + esc(r.n) + (ok.length > 1 && r.month === minM ? ' <em>Cheapest per month</em>' : '') + '</span><div class="cpa-bar__t"><i style="width:' + (r.month / maxM * 100) + '%"></i><b>' + r.month.toFixed(2) + ' / month</b></div>' +
        '<span class="cpa-bar__d">Lasts about <b>' + (r.days < 60 ? Math.round(r.days) + ' days' : (r.days / 30.4).toFixed(1) + ' months') + '</b> · ' + r.perMl.toFixed(2) + ' per ml' + (r.perPct ? ' · <b>' + r.perPct.toFixed(2) + '</b> per 1% active per month' + (pcts.length > 1 && r.perPct === minP ? ' <em>Best value per active</em>' : '') : '') + '</span></div>';
    });
    outEl.innerHTML = h + '</div>';
  }
  rowsEl.addEventListener('input', function (e) { var t = e.target; if (t.dataset.k) { rows[+t.dataset.i][t.dataset.k] = t.value; calc(); } });
  rowsEl.addEventListener('change', function (e) { var t = e.target; if (t.dataset.k) { rows[+t.dataset.i][t.dataset.k] = t.value; calc(); } });
  rowsEl.addEventListener('click', function (e) {
    if (e.target.id === 'cpaAdd') { rows.push({ n: 'Product ' + String.fromCharCode(65 + rows.length), p: '', s: '30', a: '', u: '0.3', t: '1' }); drawRows(); calc(); }
    var rm = e.target.closest('[data-rm]'); if (rm) { rows.splice(+rm.dataset.rm, 1); drawRows(); calc(); }
  });
  drawRows(); calc();
})();
