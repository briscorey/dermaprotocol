/* Skin diary: photos, score and notes stored in IndexedDB on this device; before/after slider. */
(function () {
  var app = document.getElementById('skinDiary'); if (!app) return;
  var msg = document.getElementById('sdMsg'), file = document.getElementById('sdFile'), prev = document.getElementById('sdPrev');
  var dbp, pending = null, urls = {};
  var dateEl = document.getElementById('sdDate'); dateEl.value = new Date().toISOString().slice(0, 10);
  function db() {
    if (dbp) return dbp;
    dbp = new Promise(function (ok, no) { if (!window.indexedDB) return no(); var r = indexedDB.open('dp-diary', 1);
      r.onupgradeneeded = function () { r.result.createObjectStore('e', { keyPath: 'id', autoIncrement: true }); };
      r.onsuccess = function () { ok(r.result); }; r.onerror = no; });
    return dbp;
  }
  function tx(mode, fn) { return db().then(function (d) { return new Promise(function (ok, no) { var t = d.transaction('e', mode), s = t.objectStore('e'), out = fn(s); t.oncomplete = function () { ok(out && out.result !== undefined ? out.result : out); }; t.onerror = no; }); }); }
  function all() { return db().then(function (d) { return new Promise(function (ok) { var r = d.transaction('e').objectStore('e').getAll(); r.onsuccess = function () { ok(r.result.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : a.id - b.id; })); }; }); }); }
  function shrink(f) {
    return new Promise(function (ok, no) {
      var img = new Image(), u = URL.createObjectURL(f);
      img.onload = function () { var s = Math.min(1, 1280 / Math.max(img.width, img.height)), c = document.createElement('canvas'); c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(u); c.toBlob(function (b) { b ? ok(b) : no(); }, 'image/jpeg', 0.85); };
      img.onerror = no; img.src = u;
    });
  }
  function url(e) { if (!e.blob) return ''; if (!urls[e.id]) urls[e.id] = URL.createObjectURL(e.blob); return urls[e.id]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(d) { return new Date(d + 'T12:00:00').toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }); }
  var FACE = ['', '😣', '😕', '😐', '🙂', '😄'], COLS = ['', 'var(--hl-against)', 'var(--hl-limited)', 'var(--hl-moderate)', 'var(--dn-teal)', 'var(--hl-strong)'];

  file.addEventListener('change', function () {
    var f = file.files && file.files[0]; if (!f) return;
    shrink(f).then(function (b) { pending = b; prev.innerHTML = '<img src="' + URL.createObjectURL(b) + '" alt="Photo preview">'; }).catch(function () { msg.textContent = 'That image couldn\'t be read. Try another.'; });
  });
  document.getElementById('sdSave').addEventListener('click', function () {
    var s = +(app.querySelector('input[name="sdS"]:checked') || { value: 3 }).value;
    var e = { date: dateEl.value || new Date().toISOString().slice(0, 10), score: s, note: document.getElementById('sdNote').value.trim(), blob: pending };
    tx('readwrite', function (st) { return st.add(e); }).then(function () {
      pending = null; prev.textContent = 'Tap to take or choose a photo'; document.getElementById('sdNote').value = ''; file.value = '';
      msg.textContent = 'Saved. See you next week.'; render();
    }).catch(function () { msg.textContent = 'Sorry, this browser won\'t let us save (private browsing can block storage).'; });
  });

  function render() {
    all().then(function (list) {
      var grid = document.getElementById('sdGrid'), trend = document.getElementById('sdTrend');
      if (!list.length) { grid.innerHTML = '<p class="mr-empty">No entries yet. Your first photo starts the timeline.</p>'; trend.innerHTML = ''; document.getElementById('sdCompare').hidden = true; return; }
      trend.innerHTML = '<div class="sd-spark" role="img" aria-label="Skin score over time">' + list.map(function (e) { return '<i style="height:' + (e.score * 20) + '%;background:' + COLS[e.score] + '" title="' + fmt(e.date) + ': ' + e.score + '/5"></i>'; }).join('') + '</div>';
      grid.innerHTML = list.slice().reverse().map(function (e) {
        return '<figure class="sd-card" style="--c:' + COLS[e.score] + '">' + (e.blob ? '<img src="' + url(e) + '" alt="Skin photo from ' + fmt(e.date) + '" loading="lazy">' : '<div class="sd-nophoto">No photo</div>') +
          '<figcaption><b>' + fmt(e.date) + '</b> <span aria-label="Score ' + e.score + ' of 5">' + FACE[e.score] + '</span>' + (e.note ? '<span class="sd-note">' + esc(e.note) + '</span>' : '') +
          '<span class="sd-acts">' + (e.blob ? '<a href="' + url(e) + '" download="skin-' + e.date + '.jpg">Download</a>' : '') + '<button type="button" data-del="' + e.id + '">Delete</button></span></figcaption></figure>';
      }).join('');
      var withPhoto = list.filter(function (e) { return e.blob; }), cmp = document.getElementById('sdCompare');
      if (withPhoto.length >= 2) {
        cmp.hidden = false;
        var opts = withPhoto.map(function (e) { return '<option value="' + e.id + '">' + fmt(e.date) + (e.note ? ' · ' + esc(e.note.slice(0, 30)) : '') + '</option>'; }).join('');
        var A = document.getElementById('sdA'), B = document.getElementById('sdB'), a0 = A.value, b0 = B.value;
        A.innerHTML = opts; B.innerHTML = opts; A.value = a0 || withPhoto[0].id; B.value = b0 || withPhoto[withPhoto.length - 1].id;
        if (!A.value) A.value = withPhoto[0].id; if (!B.value) B.value = withPhoto[withPhoto.length - 1].id;
        var map = {}; withPhoto.forEach(function (e) { map[e.id] = e; });
        function upd() { document.getElementById('sdImgA').src = url(map[A.value]); document.getElementById('sdImgB').src = url(map[B.value]); }
        A.onchange = B.onchange = upd; upd();
      } else cmp.hidden = true;
    }).catch(function () { document.getElementById('sdGrid').innerHTML = '<p class="mr-empty">This browser doesn\'t allow on-device storage here.</p>'; });
  }
  app.addEventListener('click', function (e) {
    var d = e.target.closest('[data-del]'); if (!d) return;
    if (!d.classList.contains('confirm')) { d.classList.add('confirm'); d.textContent = 'Tap again to delete'; return; }
    tx('readwrite', function (st) { return st.delete(+d.dataset.del); }).then(render);
  });
  var range = document.getElementById('sdRange'), after = document.getElementById('sdAfter');
  range.addEventListener('input', function () { after.style.clipPath = 'inset(0 0 0 ' + range.value + '%)'; });
  after.style.clipPath = 'inset(0 0 0 50%)';
  render();
})();
