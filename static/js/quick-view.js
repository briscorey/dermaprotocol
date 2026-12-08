/* 60-second view (partials/quick-view.html): turns the stacked steps into tabs with a Next button and swipe.
   Without this script every step stays visible, stacked. ARIA: tablist / tab / tabpanel with roving tabindex. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function init(root) {
    var tabsWrap = root.querySelector('[data-qv-tabs]');
    var track = root.querySelector('[data-qv-track]');
    var next = root.querySelector('[data-qv-next]');
    var tabs = [].slice.call(root.querySelectorAll('[data-qv-tab]'));
    var panels = [].slice.call(root.querySelectorAll('[data-qv-panel]'));
    if (!tabsWrap || !track || tabs.length < 2 || tabs.length !== panels.length) return;

    var labels = tabs.map(function (t) { var l = t.querySelector('.qv__tabl'); return l ? l.textContent : ''; });
    var current = 0;
    var scrollTimer = null;
    var target = null;      /* step we are scrolling to ourselves; swipe sync waits until we get there */
    var targetTimer = null;
    function aimAt(i) {
      target = i;
      clearTimeout(targetTimer);
      targetTimer = setTimeout(function () { target = null; }, 1500);
    }

    root.classList.add('qv--js');
    tabsWrap.hidden = false;
    tabsWrap.setAttribute('role', 'tablist');
    tabsWrap.setAttribute('aria-label', '60-second view, ' + tabs.length + ' steps');
    tabs.forEach(function (t, i) {
      t.setAttribute('role', 'tab');
      t.setAttribute('aria-controls', panels[i].id);
    });
    panels.forEach(function (p, i) {
      p.setAttribute('role', 'tabpanel');
      p.setAttribute('aria-labelledby', tabs[i].id);
    });
    if (next) next.hidden = false;

    function fitHeight() {
      track.style.height = panels[current].offsetHeight + 'px';
    }

    function select(i, opts) {
      opts = opts || {};
      i = Math.max(0, Math.min(panels.length - 1, i));
      current = i;
      tabs.forEach(function (t, j) {
        var on = j === i;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        panels[j].setAttribute('aria-hidden', on ? 'false' : 'true');
        panels[j].tabIndex = on ? 0 : -1;
      });
      panels[i].classList.add('is-shown');
      if (next) {
        var last = i === panels.length - 1;
        next.innerHTML = last ? 'Start again <span aria-hidden="true">↺</span>'
          : 'Next: ' + labels[i + 1] + ' <span aria-hidden="true">→</span>';
      }
      fitHeight();  /* before scrolling: a later layout change would make the browser re-snap mid-scroll */
      if (opts.scroll !== false) {
        var left = i * track.clientWidth;
        if (Math.abs(track.scrollLeft - left) > 1) {
          aimAt(i);
          if (track.scrollTo) track.scrollTo({ left: left, behavior: reduce ? 'auto' : 'smooth' });
          else track.scrollLeft = left;
        }
      }
      if (opts.focus) tabs[i].focus({ preventScroll: true });
    }

    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, to = null;
        if (k === 'ArrowRight' || k === 'ArrowDown') to = (i + 1) % tabs.length;
        else if (k === 'ArrowLeft' || k === 'ArrowUp') to = (i - 1 + tabs.length) % tabs.length;
        else if (k === 'Home') to = 0;
        else if (k === 'End') to = tabs.length - 1;
        if (to !== null) { e.preventDefault(); select(to, { focus: true }); }
      });
    });

    if (next) next.addEventListener('click', function () {
      select(current === panels.length - 1 ? 0 : current + 1);
    });

    /* swipe: scroll-snap moves the track; pick up the step it settles on */
    track.addEventListener('scroll', function () {
      clearTimeout(scrollTimer);
      scrollTimer = setTimeout(function () {
        var w = track.clientWidth || 1;
        var i = Math.round(track.scrollLeft / w);
        if (target !== null) {
          if (Math.abs(track.scrollLeft - target * w) < 2) target = null;
          return;
        }
        if (i !== current) select(i, { scroll: false });
      }, 120);
    }, { passive: true });

    if (window.ResizeObserver) {
      var ro = new ResizeObserver(function () {
        fitHeight();
        if (target !== null) return;
        /* keep the active step aligned after a resize */
        var left = current * track.clientWidth;
        if (Math.abs(track.scrollLeft - left) > 2) { aimAt(current); track.scrollLeft = left; }
      });
      panels.forEach(function (p) { ro.observe(p); });
    } else {
      window.addEventListener('resize', fitHeight);
    }

    select(0, { scroll: false });
  }

  [].forEach.call(document.querySelectorAll('[data-qv]'), init);
})();
