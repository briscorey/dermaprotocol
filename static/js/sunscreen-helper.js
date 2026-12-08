/* Sunscreen amount (2 mg/cm2) by body area, today's UV from Open-Meteo, and a reapply timer. */
(function () {
  var app = document.getElementById('uvApp'); if (!app) return;
  // Approximate adult skin areas in cm2 (body surface area about 1.8 m2, rule-of-nines proportions)
  var AREA = { face: 600, neck: 350, arms: 3300, legs: 6400, chest: 3200, back: 3200 };
  function tsp(ml) { var t = ml / 4.93; if (t < 0.375) return 'about ¼ teaspoon'; if (t < 0.625) return 'about ½ teaspoon'; if (t < 0.875) return 'about ¾ teaspoon'; if (t < 1.5) return 'about 1 teaspoon'; if (ml < 30) return 'about ' + Math.round(t) + ' teaspoons'; return 'about ' + Math.round(t) + ' teaspoons, roughly a shot glass'; }
  function calc() {
    var cm = 0; [].forEach.call(app.querySelectorAll('.uv-area input:checked'), function (c) { cm += AREA[c.value]; });
    var ml = cm * 2 / 1000; // 2 mg/cm2, density about 1 g/ml
    document.getElementById('uvMl').textContent = (ml < 10 ? ml.toFixed(1) : Math.round(ml)) + ' ml';
    document.getElementById('uvTsp').textContent = cm ? tsp(ml) : 'Pick an area';
    document.getElementById('uvReal').textContent = cm ? 'Most people apply only ' + (ml * 0.2).toFixed(1) + '–' + (ml * 0.5).toFixed(1) + ' ml for the same area.' : '';
    var f = document.getElementById('uvFill'), s = Math.min(1, ml / 5); f.style.transform = 'scale(' + (0.25 + 0.75 * s) + ')'; f.style.transformOrigin = '44px 30px';
  }
  app.addEventListener('change', function (e) { if (e.target.closest('.uv-area')) calc(); });
  calc();

  var out = document.getElementById('uvOut'), note = document.getElementById('uvNote');
  function band(u) { return u < 3 ? ['Low', 'var(--hl-strong)', 'Sunscreen optional for short times outdoors, but daily use on the face still helps prevent ageing.'] : u < 6 ? ['Moderate', 'var(--hl-moderate)', 'Seek shade around midday, cover up, and wear a hat and SPF 30+ if you are outside for a while.'] : u < 8 ? ['High', 'var(--hl-limited)', 'SPF 30+ and reapply. Seek shade around midday; hat and sunglasses.'] : u < 11 ? ['Very high', 'var(--hl-against)', 'Avoid being outside around midday where you can; shade, clothing, hat, sunglasses and SPF 30+ (50 if you burn easily).'] : ['Extreme', 'var(--redpen)', 'Avoid being outside around midday. Full protection: shade, clothing, hat, sunglasses, SPF 50.']; }
  function show(lat, lon, place) {
    out.innerHTML = '<p class="lc-status">Checking the forecast…</p>';
    fetch('https://api.open-meteo.com/v1/forecast?latitude=' + lat.toFixed(2) + '&longitude=' + lon.toFixed(2) + '&hourly=uv_index&daily=uv_index_max&timezone=auto&forecast_days=1')
      .then(function (r) { return r.json(); }).then(function (d) {
        var max = d.daily.uv_index_max[0], hrs = d.hourly.time.map(function (t, i) { return { h: +t.slice(11, 13), u: d.hourly.uv_index[i] }; }).filter(function (x) { return x.h >= 6 && x.h <= 20; });
        var b = band(max), above = hrs.filter(function (x) { return x.u >= 3; });
        var h = '<div class="uv-today" style="--b:' + b[1] + '"><div class="uv-dial"><b>' + Math.round(max) + '</b><span>UV max</span></div><div><p class="uv-band">' + b[0] + (place ? ' in ' + place.replace(/[<>&]/g, '') : '') + '</p><p>' + b[2] + '</p>' + (above.length ? '<p class="uv-win">UV 3+ from about <b>' + above[0].h + ':00</b> to <b>' + (above[above.length - 1].h + 1) + ':00</b>.</p>' : '') + '</div></div>';
        var mx = Math.max(3, Math.max.apply(null, hrs.map(function (x) { return x.u; })));
        h += '<div class="uv-bars" role="img" aria-label="Hourly UV index today">' + hrs.map(function (x) { var bb = band(x.u); return '<div class="uv-bar"><i style="height:' + Math.max(4, x.u / mx * 100) + '%;background:' + bb[1] + '" title="' + x.h + ':00 UV ' + x.u.toFixed(1) + '"></i><span>' + (x.h % 3 === 0 ? x.h : '') + '</span></div>'; }).join('') + '</div>';
        out.innerHTML = h;
      }).catch(function () { out.innerHTML = '<p class="lc-status">Sorry, the UV forecast isn\'t available right now.</p>'; });
  }
  document.getElementById('uvGeo').addEventListener('click', function () {
    if (!navigator.geolocation) { note.textContent = 'Your browser can\'t share location. Type a town instead.'; return; }
    navigator.geolocation.getCurrentPosition(function (p) { show(p.coords.latitude, p.coords.longitude, ''); }, function () { note.textContent = 'Location wasn\'t shared. Type a town or city instead.'; }, { maximumAge: 3600000, timeout: 10000 });
  });
  document.getElementById('uvForm').addEventListener('submit', function (e) {
    e.preventDefault(); var q = document.getElementById('uvCity').value.trim(); if (!q) return;
    fetch('https://geocoding-api.open-meteo.com/v1/search?count=1&name=' + encodeURIComponent(q)).then(function (r) { return r.json(); }).then(function (d) {
      if (!d.results || !d.results.length) { out.innerHTML = '<p class="lc-status">Couldn\'t find that place. Try a nearby city.</p>'; return; }
      var g = d.results[0]; show(g.latitude, g.longitude, g.name + (g.country ? ', ' + g.country : ''));
    }).catch(function () { out.innerHTML = '<p class="lc-status">Sorry, place search isn\'t available right now.</p>'; });
  });

  var tm, tEl = document.getElementById('uvTimer');
  [].forEach.call(app.querySelectorAll('[data-min]'), function (b) {
    b.addEventListener('click', function () {
      clearInterval(tm); var end = Date.now() + (+b.dataset.min) * 60000;
      if (window.Notification && Notification.permission === 'default') Notification.requestPermission();
      function tick() { var left = Math.max(0, end - Date.now()), m = Math.ceil(left / 60000);
        tEl.textContent = left ? 'Reapply in ' + m + ' min. Keep this tab open.' : 'Time to reapply your sunscreen!';
        if (!left) { clearInterval(tm); document.title = 'Reapply sunscreen! · DermaProtocol'; try { if (window.Notification && Notification.permission === 'granted') new Notification('Time to reapply your sunscreen'); } catch (e) {} } }
      tick(); tm = setInterval(tick, 15000);
    });
  });
})();
