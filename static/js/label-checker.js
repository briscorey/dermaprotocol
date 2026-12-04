/* DermaProtocol label checker: parse an INCI list, flag it for pregnancy, fungal acne, fragrance, pore-cloggers, irritation. Runs entirely in the browser. */
(function () {
  var root = document.getElementById('labelChecker');
  if (!root) return;
  var DB = JSON.parse(document.getElementById('lcData').textContent);
  var input = document.getElementById('lcInput'), out = document.getElementById('lcOut'), status = document.getElementById('lcStatus');
  var MAP = {};
  function norm(s) {
    return s.toLowerCase().replace(/[‘’]/g, "'").replace(/[*†‡+]/g, '').replace(/\s+/g, ' ').replace(/^[\s\-–•.]+|[\s.]+$/g, '').trim();
  }
  function key(s) { return norm(s).replace(/\s*\([^)]*\)\s*/g, ' ').replace(/\s+/g, ' ').trim(); }
  DB.forEach(function (e) { [e.name].concat(e.a || []).forEach(function (n) { MAP[key(n)] = e; MAP[norm(n)] = e; }); });

  var FAMILY = [
    [/^ceramide\b/, { name: 'Ceramide', c: 'Ceramide', r: 'active', p: '/ingredients/ceramides/' }],
    [/retin(ol|al|oate|oic|yl)/, { name: 'Retinoid', c: 'Retinoid', r: 'active', preg: 'avoid', x: 'retinoid', i: 2 }],
    [/hyaluron/, { name: 'Hyaluronic acid form', c: 'Humectant', r: 'humectant', p: '/ingredients/hyaluronic-acid/' }],
    [/ascorb/, { name: 'Vitamin C form', c: 'Vitamin C derivative', r: 'active', p: '/ingredients/vitamin-c/' }],
    [/peptide/, { name: 'Peptide', c: 'Peptide', r: 'active', p: '/ingredients/peptides/' }],
    [/ferment/, { name: 'Ferment', c: 'Ferment', r: 'active', fa: 1, nt: 'Yeast and bacterial ferments are avoided by some people with fungal acne.' }],
    [/(leaf|flower|peel|bark|herb|root|wood|needle) oil$/, { name: 'Essential oil', c: 'Essential oil', r: 'fragrance', fr: 1, ess: 1, i: 2 }],
    [/(seed|kernel|fruit|nut|germ) oil$|\boil$/, { name: 'Plant oil', c: 'Plant oil', r: 'emollient', fa: 1 }],
    [/butter$/, { name: 'Plant butter', c: 'Emollient', r: 'emollient', fa: 1 }],
    [/(stearate|palmitate|myristate|laurate|oleate|isostearate|behenate)$/, { name: 'Ester or emulsifier', c: 'Emollient (ester)', r: 'emollient', fa: 1 }],
    [/polysorbate|sorbitan/, { name: 'Emulsifier', c: 'Emulsifier', r: 'functional', fa: 1 }],
    [/^peg-|^ppg-/, { name: 'PEG compound', c: 'Emulsifier or solvent', r: 'functional' }],
    [/^ci \d{5}|iron oxides?|mica/, { name: 'Colourant or mineral', c: 'Colourant', r: 'base' }],
    [/glucoside$/, { name: 'Mild cleanser', c: 'Mild cleanser (surfactant)', r: 'surfactant' }],
    [/sulfate$/, { name: 'Cleanser (surfactant)', c: 'Cleanser (surfactant)', r: 'surfactant', i: 1 }],
    [/(extract|juice|water|powder)$/, { name: 'Botanical extract', c: 'Botanical extract', r: 'base' }],
    [/silox|methicone$|silicone/, { name: 'Silicone', c: 'Silicone', r: 'base' }],
    [/gum$|cellulose$|crosspolymer$|copolymer$/, { name: 'Thickener or film-former', c: 'Thickener', r: 'base' }]
  ];

  function split(text) {
    var t = text.replace(/\r/g, '');
    var m = t.match(/ingredients?\s*[:\-]/i); if (m) t = t.slice(m.index + m[0].length);
    t = t.split(/may contain|\[\+\/-\]|\+\/-/i)[0];
    t = t.replace(/\n+/g, ', ').replace(/\s*\.\s*$/, '');
    // split on commas not inside parentheses
    var parts = [], depth = 0, cur = '';
    for (var i = 0; i < t.length; i++) {
      var ch = t[i];
      if (ch === '(' || ch === '[') depth++; else if ((ch === ')' || ch === ']') && depth) depth--;
      if ((ch === ',' || ch === ';' || ch === '•') && !depth) { parts.push(cur); cur = ''; } else cur += ch;
    }
    parts.push(cur);
    return parts.map(function (s) { return s.trim(); }).filter(function (s) { return norm(s).length > 1; });
  }
  function lookup(raw) {
    var n = norm(raw), cands = [n, key(raw)];
    var paren = n.match(/\(([^)]*)\)/g); if (paren) paren.forEach(function (p) { cands.push(norm(p.slice(1, -1))); });
    n.split('/').forEach(function (p) { cands.push(key(p)); });
    for (var i = 0; i < cands.length; i++) if (MAP[cands[i]]) return MAP[cands[i]];
    var k = key(raw);
    for (var j = 0; j < FAMILY.length; j++) if (FAMILY[j][0].test(k)) return FAMILY[j][1];
    return null;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function checksOn() { var o = {}; [].forEach.call(root.querySelectorAll('[data-c]'), function (c) { o[c.dataset.c] = c.checked; }); return o; }

  var ROLE = { active: 'Active', uv: 'UV filter', humectant: 'Hydrator', emollient: 'Emollient', fragrance: 'Fragrance', preservative: 'Preservative', surfactant: 'Cleanser', functional: 'Helper', base: 'Base' };
  var GR = { strong: 'Strong', moderate: 'Moderate', limited: 'Limited', emerging: 'Emerging' };

  function analyse(text) {
    var items = split(text).map(function (raw, idx) { return { raw: raw.replace(/\s+/g, ' '), pos: idx + 1, e: lookup(raw) }; });
    var C = checksOn(), res = [];
    function list(f) { return items.filter(function (it) { return it.e && f(it.e, it); }); }
    function names(arr) { return arr.map(function (it) { return '<b>' + esc(it.e.name === 'Retinoid' || it.e.name === 'Plant oil' || it.e.name === 'Essential oil' ? it.raw : it.e.name) + '</b>'; }).join(', '); }

    if (C.preg) {
      var av = list(function (e) { return e.preg === 'avoid'; }), ca = list(function (e) { return e.preg === 'caution'; });
      res.push(av.length ? { k: 'bad', t: 'Pregnancy: avoid', d: 'Contains ' + names(av) + ', which is avoided in pregnancy and usually while trying to conceive.' + (ca.length ? ' Also ask first about ' + names(ca) + '.' : ''), l: '/pregnancy-safe-skincare/' }
        : ca.length ? { k: 'warn', t: 'Pregnancy: ask first', d: names(ca) + ' is usually considered low risk at low strengths, but check with your midwife, doctor or pharmacist.', l: '/pregnancy-safe-skincare/' }
        : { k: 'ok', t: 'Pregnancy: nothing flagged', d: 'No retinoids, hydroquinone or other ingredients we flag for pregnancy. Still mention new products to your midwife or doctor.', l: '/pregnancy-safe-skincare/' });
    }
    if (C.fungal) {
      var fa = list(function (e) { return e.fa; });
      res.push(fa.length ? { k: 'warn', t: 'Fungal acne: ' + fa.length + ' possible trigger' + (fa.length > 1 ? 's' : ''), d: names(fa.slice(0, 8)) + (fa.length > 8 ? ' and ' + (fa.length - 8) + ' more' : '') + '. These can feed <em>Malassezia</em> yeast in the lab; whether they matter for your skin is individual.' }
        : { k: 'ok', t: 'Fungal acne: nothing flagged', d: 'No oils, fatty acids, esters, polysorbates or ferments that we recognise.' });
    }
    if (C.frag) {
      var fr = list(function (e) { return e.fr; }), main = fr.filter(function (it) { return it.e.r === 'fragrance' && (it.e.name === 'Fragrance' || it.e.ess); });
      res.push(fr.length ? { k: main.length ? 'bad' : 'warn', t: main.length ? 'Fragranced' : 'Contains fragrance allergens', d: names(fr.slice(0, 10)) + (fr.length > 10 ? ' and more' : '') + '. Fragrance is one of the commonest causes of skin allergy; skip it if you have eczema, rosacea or reactive skin.' }
        : { k: 'ok', t: 'Fragrance: none found', d: 'No fragrance, essential oils or EU-listed fragrance allergens.' });
    }
    if (C.clog) {
      var cm = list(function (e) { return e.cm; });
      res.push(cm.length ? { k: 'warn', t: 'Possible pore-cloggers', d: names(cm) + ' are often cited as pore-clogging. The evidence is weak (old rabbit-ear tests), so judge by how your skin actually responds.' }
        : { k: 'ok', t: 'Pore-cloggers: none commonly cited', d: 'No ingredients from the short list often cited as pore-clogging. That alone doesn\'t guarantee a product won\'t break you out.' });
    }
    if (C.sens) {
      var cls = {}; list(function (e, it) { return e.x && (e.x !== 'aha' || it.pos <= 12) && e.x !== 'pha'; }).forEach(function (it) { cls[it.e.x] = (cls[it.e.x] || []).concat(it); });
      var strong = Object.keys(cls), irr = list(function (e, it) { return (e.i || 0) >= 3 || (e.name === 'Alcohol denat.' && it.pos <= 5); });
      var msgs = [];
      if (strong.length >= 2) msgs.push('It combines ' + strong.length + ' kinds of strong active (' + strong.map(function (k) { return names(cls[k].slice(0, 1)); }).join(', ') + '), which raises the chance of irritation. Introduce it slowly.');
      if (irr.length) msgs.push(names(irr) + ' can irritate sensitive skin' + (irr.some(function (it) { return it.e.name === 'Alcohol denat.'; }) ? ' (drying alcohol high up the list)' : '') + '.');
      res.push(msgs.length ? { k: strong.length >= 2 ? 'bad' : 'warn', t: 'Sensitive skin: take care', d: msgs.join(' '), l: '/protocols/sensitive-skin/' }
        : { k: 'ok', t: 'Sensitive skin: nothing major flagged', d: 'No strong actives stacked together and no common harsh irritants high on the list. Patch test anything new.' , l: '/protocols/sensitive-skin/'});
    }
    return { items: items, res: res };
  }

  function render(text) {
    var a = analyse(text), items = a.items;
    if (!items.length) { out.hidden = true; return; }
    var known = items.filter(function (it) { return it.e; }).length, actives = items.filter(function (it) { return it.e && it.e.r === 'active'; });
    var h = '<h2 class="lc-h"><span class="bf-step__n">3</span> Results</h2>';
    h += '<div class="lc-stats"><div><b>' + items.length + '</b>ingredients</div><div><b>' + known + '</b>recognised</div><div><b>' + actives.length + '</b>actives</div><div><b>' + a.res.filter(function (r) { return r.k !== 'ok'; }).length + '</b>flags</div></div>';
    h += '<div class="lc-verdicts">' + a.res.map(function (r) { return '<div class="lc-v lc-v--' + r.k + '"><span class="lc-v__i" aria-hidden="true">' + (r.k === 'ok' ? '✓' : r.k === 'warn' ? '!' : '✕') + '</span><div><b class="lc-v__t">' + r.t + '</b><p>' + r.d + (r.l ? ' <a href="' + r.l + '">Learn more</a>' : '') + '</p></div></div>'; }).join('') + '</div>';
    if (actives.length) {
      h += '<h3 class="lc-sub">The actives</h3><ul class="lc-actives">' + actives.map(function (it) {
        var e = it.e; return '<li>' + (e.p ? '<a href="' + e.p + '">' : '<span>') + '<b>' + esc(e.name) + '</b>' + (e.p ? '</a>' : '</span>') + ' <span class="lc-pos">#' + it.pos + (it.pos <= 5 ? ' · high in the list' : '') + '</span>' + (e.g ? ' <span class="ev-chip ev-chip--' + e.g + '">' + GR[e.g] + ' evidence</span>' : '') + '<span class="lc-cat">' + esc(e.c) + (e.nt ? ' · ' + esc(e.nt) : '') + '</span></li>';
      }).join('') + '</ul>';
    }
    h += '<h3 class="lc-sub">Every ingredient, in order</h3><ol class="lc-all">' + items.map(function (it) {
      var e = it.e, tags = [];
      if (e) { if (e.preg === 'avoid') tags.push('<i class="t-bad">pregnancy</i>'); else if (e.preg === 'caution') tags.push('<i class="t-warn">pregnancy?</i>'); if (e.fa) tags.push('<i class="t-warn">fungal</i>'); if (e.fr) tags.push('<i class="t-bad">fragrance</i>'); if (e.cm) tags.push('<i class="t-warn">pore</i>'); if ((e.i || 0) >= 3) tags.push('<i class="t-warn">irritant</i>'); }
      return '<li class="lc-i lc-i--' + (e ? e.r : 'unknown') + '"><span class="lc-i__n">' + esc(it.raw) + '</span><span class="lc-i__r">' + (e ? (ROLE[e.r] || e.r) + ' · ' + esc(e.c) : 'Not recognised') + '</span>' + tags.join('') + (e && e.p ? '<a class="lc-i__l" href="' + e.p + '" aria-label="Read about ' + esc(e.name) + '">→</a>' : '') + '</li>';
    }).join('') + '</ol>';
    h += '<div class="lc-actions"><button type="button" class="tl-btn" id="lcShare">Copy a link to these results</button><a class="tl-btn" href="/my-routine/">Add products to My Routine</a></div>';
    out.innerHTML = h; out.hidden = false;
    document.getElementById('lcShare').addEventListener('click', function () {
      var u = location.origin + location.pathname + '#l=' + encodeURIComponent(input.value.trim());
      (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { status.textContent = 'Link copied.'; }, function () { status.textContent = u; });
    });
  }

  var t; input.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { render(input.value); }, 250); });
  [].forEach.call(root.querySelectorAll('[data-c]'), function (c) { c.addEventListener('change', function () { render(input.value); }); });
  var EX = {
    night: 'Aqua, Caprylic/Capric Triglyceride, Glycerin, Cetearyl Alcohol, Squalane, Niacinamide, Glyceryl Stearate, Retinol, Ceramide NP, Sodium Hyaluronate, Tocopherol, Xanthan Gum, Phenoxyethanol, Ethylhexylglycerin',
    moist: 'Aqua, Glycerin, Isopropyl Myristate, Butyrospermum Parkii Butter, Cetyl Alcohol, Dimethicone, Parfum, Lavandula Angustifolia Oil, Glycolic Acid, Salicylic Acid, Linalool, Limonene, Citronellol, Polysorbate 20, Methylparaben',
    spf: 'Aqua, Zinc Oxide, C12-15 Alkyl Benzoate, Butylene Glycol, Titanium Dioxide, Niacinamide, Glycerin, Polyhydroxystearic Acid, Dimethicone, Tocopherol, Allantoin, Xanthan Gum, Phenoxyethanol'
  };
  [].forEach.call(root.querySelectorAll('[data-ex]'), function (b) { b.addEventListener('click', function () { input.value = EX[b.dataset.ex]; render(input.value); out.scrollIntoView({ behavior: 'smooth', block: 'start' }); }); });

  // photo reading with Tesseract.js, loaded only when asked
  var photo = document.getElementById('lcPhoto');
  function loadTess() {
    if (window.Tesseract) return Promise.resolve(window.Tesseract);
    return new Promise(function (ok, no) { var s = document.createElement('script'); s.src = 'https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js'; s.onload = function () { ok(window.Tesseract); }; s.onerror = no; document.head.appendChild(s); });
  }
  photo.addEventListener('change', function () {
    var f = photo.files && photo.files[0]; if (!f) return;
    status.textContent = 'Loading the text reader (about 3 MB, once)…';
    loadTess().then(function (T) {
      return T.recognize(f, 'eng', { logger: function (m) { if (m.status === 'recognizing text') status.textContent = 'Reading the label… ' + Math.round(m.progress * 100) + '%'; } });
    }).then(function (r) {
      var txt = r.data.text.replace(/-\n/g, '').replace(/\n/g, ' ');
      input.value = txt; render(txt);
      status.textContent = 'Done. Photos can misread words: check the list above and fix any mistakes.';
    }).catch(function () { status.textContent = 'Sorry, the photo couldn\'t be read here. Try typing or pasting the list instead.'; });
  });

  var m = location.hash.match(/^#l=(.+)$/);
  if (m) { try { input.value = decodeURIComponent(m[1]); render(input.value); } catch (e) {} }
})();
