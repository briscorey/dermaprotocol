/* DermaProtocol: blog story cards (partials/story.html).
   One panel at a time: tap right/left, swipe, arrow keys or the buttons. No auto-advance, so readers set the pace. */
(function () {
  'use strict';
  document.querySelectorAll('[data-story]').forEach(function (st) {
    var panels = st.querySelectorAll('.story__panel');
    var bars = st.querySelectorAll('.story__bars span');
    var frame = st.querySelector('.story__frame');
    var prev = st.querySelector('[data-story-prev]');
    var next = st.querySelector('[data-story-next]');
    var pos = st.querySelector('[data-story-pos]');
    var n = panels.length, i = 0;
    if (!n) return;
    st.classList.add('story--on');
    frame.tabIndex = 0;
    frame.setAttribute('aria-label', 'Story cards. Use left and right arrow keys to move.');

    function go(k, announce) {
      i = Math.max(0, Math.min(n - 1, k));
      panels.forEach(function (p, j) {
        var on = j === i;
        p.classList.toggle('is-on', on);
        p.setAttribute('aria-hidden', on ? 'false' : 'true');
        p.querySelectorAll('a').forEach(function (a) { a.tabIndex = on ? 0 : -1; });
      });
      bars.forEach(function (b, j) { b.classList.toggle('is-done', j < i); b.classList.toggle('is-on', j === i); });
      prev.disabled = i === 0;
      next.disabled = i === n - 1;
      if (announce !== false) pos.textContent = 'Card ' + (i + 1) + ' of ' + n;
      else pos.textContent = '';
    }
    function fwd() { if (i < n - 1) go(i + 1); }
    function bwd() { if (i > 0) go(i - 1); }

    prev.addEventListener('click', bwd);
    next.addEventListener('click', fwd);
    st.querySelector('.story__tap--prev').addEventListener('click', bwd);
    st.querySelector('.story__tap--next').addEventListener('click', fwd);
    frame.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); fwd(); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); bwd(); }
      else if (e.key === 'Home') { e.preventDefault(); go(0); }
      else if (e.key === 'End') { e.preventDefault(); go(n - 1); }
    });
    /* swipe */
    var x0 = null, y0 = 0;
    frame.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    frame.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      x0 = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) { e.preventDefault(); if (dx < 0) fwd(); else bwd(); }
    });
    /* "Read the full article" / "Skip": move focus to the article start */
    st.parentNode.querySelectorAll('a[href="#read-full"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        var t = document.getElementById('read-full');
        if (!t) return;
        e.preventDefault();
        t.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
        t.focus({ preventScroll: true });
      });
    });
    go(0, false);
  });
})();
