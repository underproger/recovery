/* RECOVERY — скрипти верстки.
   Плавний скрол (Lenis), поява заголовків, заливка маніфесту, галерея стаціонару на скрол,
   карусель відгуків, мобільне меню, кнопка «вгору». Без залежностей, окрім lenis.min.js. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var mqMobile = window.matchMedia('(max-width: 760px)');
  var mqPin = window.matchMedia('(min-width: 901px)');
  var HEADER_OFFSET = function () { var h = document.querySelector('header'); return h ? h.getBoundingClientRect().height + 12 : 90; };

  /* ---------- плавний скрол ---------- */
  var lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new window.Lenis({ duration: 1.15, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, smoothWheel: true });
    (function raf(time) { lenis.raf(time); requestAnimationFrame(raf); })(performance.now());
  }
  function scrollToY(y, immediate) {
    if (lenis) lenis.scrollTo(y, { immediate: !!immediate });
    else window.scrollTo({ top: y, behavior: immediate || reduce ? 'auto' : 'smooth' });
  }
  function onScroll(fn) { if (lenis) lenis.on('scroll', fn); window.addEventListener('scroll', fn, { passive: true }); }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href');
    if (id.length < 2) { e.preventDefault(); return; }
    var el = document.getElementById(id.slice(1));
    if (!el) return;
    e.preventDefault();
    closeMenu();
    scrollToY(el.getBoundingClientRect().top + window.scrollY - (id === '#top' ? 0 : HEADER_OFFSET()));
    history.replaceState(null, '', id);
  });

  /* ---------- заголовки секцій: рядками, як у банері ---------- */
  function splitWords(root, cls) {
    var words = [];
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.textContent.split(/(\s+)/);
          var frag = document.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span');
            if (cls === 'wm') { w.className = 'wm'; var i = document.createElement('span'); i.textContent = p; w.appendChild(i); }
            else { w.className = cls; w.textContent = p; }
            frag.appendChild(w); words.push(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR' && n.tagName !== 'svg') walk(n);
      });
    })(root);
    return words;
  }
  function lineIndex(words) {
    var tops = [], idx = [];
    words.forEach(function (w) {
      var t = Math.round(w.getBoundingClientRect().top);
      var k = tops.findIndex(function (x) { return Math.abs(x - t) < 6; });
      if (k < 0) { tops.push(t); k = tops.length - 1; }
      idx.push(k);
    });
    return idx;
  }
  var heads = Array.prototype.slice.call(document.querySelectorAll('main h2, .page > section h2, .page section h1, [data-reveal]'))
    .filter(function (h) { return !h.closest('header, footer, .mnav, .hero-h1') && !h.querySelector('.ln'); });
  if (!reduce && 'IntersectionObserver' in window) {
    var headSets = heads.map(function (h) {
      h.classList.remove('sr', 'sr2');
      return { el: h, words: splitWords(h, 'wm') };
    });
    var setLines = function () {
      headSets.forEach(function (s) { lineIndex(s.words).forEach(function (l, i) { s.words[i].firstChild.style.setProperty('--l', l); }); });
    };
    setLines();
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('rv-in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    headSets.forEach(function (s) { io.observe(s.el); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(setLines);
  }

  /* ---------- поява блоків (замість CSS scroll-timeline — однаково в усіх браузерах) ---------- */
  var revealEls = Array.prototype.slice.call(document.querySelectorAll('.sr, .sr2, .sr-clip'));
  var settle = function (el) { el.classList.remove('sr', 'sr2', 'sr-clip', 'in'); el.style.removeProperty('--rd'); };
  if (reduce || !('IntersectionObserver' in window)) revealEls.forEach(settle);
  else {
    var rio = new IntersectionObserver(function (ents) {
      var batch = ents.filter(function (en) { return en.isIntersecting; }).map(function (en) { return en.target; });
      batch.sort(function (a, b) { var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect(); return (ra.top - rb.top) || (ra.left - rb.left); });
      batch.forEach(function (el, i) {
        var d = Math.min(i, 5) * 90;
        el.style.setProperty('--rd', d + 'ms');
        el.classList.add('in');
        rio.unobserve(el);
        setTimeout(function () { settle(el); }, 1700 + d);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    revealEls.forEach(function (el) { rio.observe(el); });
  }

  /* ---------- паралакс, зум банера, прогрес у шапці ---------- */
  var pxEls = Array.prototype.slice.call(document.querySelectorAll('.px img'));
  var heroZoom = document.querySelector('.hero-zoom');
  var progs = Array.prototype.slice.call(document.querySelectorAll('.prog'));
  var motion = function () {
    var y = window.scrollY, vh = window.innerHeight, max = document.documentElement.scrollHeight - vh;
    progs.forEach(function (p) { p.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, y / max) : 0).toFixed(4) + ')'; });
    if (reduce) return;
    if (heroZoom && y < 1400) heroZoom.style.transform = 'scale(' + (1 + 0.12 * Math.min(1, y / 1100)).toFixed(4) + ')';
    pxEls.forEach(function (img) {
      var r = img.parentNode.getBoundingClientRect();
      if (r.bottom < -50 || r.top > vh + 50) return;
      var p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
      img.style.transform = 'translateY(' + (-6 + 12 * p).toFixed(2) + '%) scale(1.14)';
    });
  };
  onScroll(motion);
  window.addEventListener('resize', motion);
  motion();

  /* ---------- карта: перезавантажити, якщо ширина суттєво змінилась (поворот екрана тощо) ---------- */
  document.querySelectorAll('.map-frame').forEach(function (f) {
    var w0 = f.getBoundingClientRect().width, t = null;
    window.addEventListener('resize', function () {
      clearTimeout(t);
      t = setTimeout(function () {
        var w = f.getBoundingClientRect().width;
        if (Math.abs(w - w0) > 120) { w0 = w; var s = f.src; f.src = 'about:blank'; f.src = s; }
      }, 500);
    });
  });

  /* ---------- маніфест: заливка рядок за рядком ---------- */
  document.querySelectorAll('.fill-text').forEach(function (p) {
    if (reduce) return;
    var words = splitWords(p, 'fw');
    var lines = [];
    var layout = function () {
      lines = [];
      var pr = p.getBoundingClientRect();
      var map = {};
      words.forEach(function (w) {
        var r = w.getBoundingClientRect();
        var key = Math.round(r.top - pr.top);
        var k = Object.keys(map).find(function (x) { return Math.abs(x - key) < 8; });
        if (k === undefined) { map[key] = { words: [], left: Infinity, right: -Infinity }; k = key; }
        var L = map[k];
        L.words.push({ el: w, l: r.left - pr.left, w: r.width });
        L.left = Math.min(L.left, r.left - pr.left); L.right = Math.max(L.right, r.right - pr.left);
        w.style.setProperty('--fc', getComputedStyle(w.parentNode).color);
      });
      Object.keys(map).sort(function (a, b) { return a - b; }).forEach(function (k) { lines.push(map[k]); });
      paint();
    };
    var paint = function () {
      var r = p.getBoundingClientRect(), vh = window.innerHeight;
      // прогрес: від появи нижнього краю абзацу на 85% висоти екрана до верхнього краю на 30%
      var start = vh * 0.88, end = vh * 0.30 - r.height * 0.35;
      var prog = Math.min(1, Math.max(0, (start - r.top) / (start - end)));
      var n = lines.length;
      lines.forEach(function (L, i) {
        var lp = Math.min(1, Math.max(0, prog * n - i));
        var x = L.left + (L.right - L.left) * lp;
        L.words.forEach(function (o) {
          var wp = Math.min(1, Math.max(0, (x - o.l) / o.w));
          o.el.style.backgroundPosition = (100 - wp * 100) + '% 0';
        });
      });
    };
    layout();
    onScroll(paint);
    window.addEventListener('resize', layout);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
  });

  /* ---------- стаціонар: галерея гортається скролом ---------- */
  document.querySelectorAll('.hpin').forEach(function (pin) {
    var inner = pin.querySelector('.hpin-in');
    var track = pin.querySelector('[data-track]');
    if (!inner || !track) return;
    var dist = 0, top = 96;
    var measure = function () {
      if (!mqPin.matches || reduce) { pin.classList.remove('on'); pin.style.height = ''; return; }
      pin.classList.add('on');
      dist = Math.max(0, track.scrollWidth - track.clientWidth);
      var ih = inner.getBoundingClientRect().height;
      top = Math.max(HEADER_OFFSET(), (window.innerHeight - ih) / 2);
      pin.style.setProperty('--pt', top + 'px');
      pin.style.height = (ih + dist) + 'px';
      update();
    };
    var update = function () {
      if (!pin.classList.contains('on')) return;
      var y = top - pin.getBoundingClientRect().top;
      track.scrollLeft = Math.min(dist, Math.max(0, y));
    };
    pin.querySelectorAll('[data-scroll]').forEach(function (b) {
      b.addEventListener('click', function (e) {
        if (!pin.classList.contains('on')) return;
        e.stopImmediatePropagation();
        var first = track.firstElementChild;
        var step = first ? first.getBoundingClientRect().width + 18 : 400;
        var y0 = window.scrollY + pin.getBoundingClientRect().top - top;
        var cur = Math.min(dist, Math.max(0, track.scrollLeft));
        var next = Math.min(dist, Math.max(0, cur + Number(b.dataset.dir) * step));
        scrollToY(y0 + next);
      }, true);
    });
    measure();
    onScroll(update);
    window.addEventListener('resize', measure);
    mqPin.addEventListener('change', measure);
    window.addEventListener('load', measure);
  });

  /* ---------- відгуки: карусель по колу ---------- */
  document.querySelectorAll('[data-track="rev"]').forEach(function (track) {
    var cards = Array.prototype.slice.call(track.children);
    var n = cards.length;
    if (n < 2) return;
    track.classList.add('rv-on');
    track.classList.remove('hs');
    var rail = document.createElement('div');
    rail.className = 'rv-rail';
    var mk = function (hidden) {
      return cards.map(function (c) {
        var k = c.cloneNode(true);
        if (hidden) { k.setAttribute('aria-hidden', 'true'); k.setAttribute('inert', ''); }
        return k;
      });
    };
    var before = mk(true), after = mk(true);
    before.concat(cards, after).forEach(function (c) { rail.appendChild(c); });
    track.appendChild(rail);
    var gap = parseFloat(getComputedStyle(track).columnGap) || 16;
    rail.style.gap = gap + 'px';
    var all = Array.prototype.slice.call(rail.children);
    var idx = n, x = 0, timer = null, hover = false, dragging = false;
    var step = function () { return all[n].getBoundingClientRect().width + gap; };
    var place = function (anim) {
      rail.style.transition = anim ? 'transform .9s cubic-bezier(.16,1,.3,1)' : 'none';
      x = -idx * step();
      rail.style.transform = 'translate3d(' + x + 'px,0,0)';
    };
    var normalize = function () {
      if (idx >= 2 * n) { idx -= n; place(false); }
      else if (idx < n) { idx += n; place(false); }
    };
    rail.addEventListener('transitionend', function (e) { if (e.target === rail) normalize(); });
    var go = function (d) { normalize(); idx += d; place(true); };
    var stop = function () { clearInterval(timer); timer = null; };
    var start = function () { stop(); if (!reduce && !hover && !dragging && !document.hidden) timer = setInterval(function () { go(1); }, 4500); };
    place(false);
    start();
    track.addEventListener('mouseenter', function () { hover = true; stop(); });
    track.addEventListener('mouseleave', function () { hover = false; start(); });
    document.addEventListener('visibilitychange', start);
    window.addEventListener('resize', function () { place(false); });
    document.querySelectorAll('[data-scroll="rev"]').forEach(function (b) {
      b.addEventListener('click', function (e) { e.stopImmediatePropagation(); go(Number(b.dataset.dir)); start(); }, true);
    });
    // перетягування мишею / пальцем
    var sx = 0, sy = 0, bx = 0, moved = false, pid = null, axis = null;
    track.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      // беремо фактичну позицію (навіть посеред анімації) і зсуваємо в середню копію
      var s = step();
      var cur = new DOMMatrixReadOnly(getComputedStyle(rail).transform).m41;
      rail.style.transition = 'none';
      x = cur;
      var raw = -x / s;
      if (raw >= 2 * n - 0.5) x += n * s; else if (raw < n - 0.5) x -= n * s;
      rail.style.transform = 'translate3d(' + x + 'px,0,0)';
      idx = Math.round(-x / s);
      dragging = true; moved = false; axis = null; pid = e.pointerId;
      sx = e.clientX; sy = e.clientY; bx = x;
      stop();
    });
    track.addEventListener('pointermove', function (e) {
      if (!dragging || e.pointerId !== pid) return;
      var dx = e.clientX - sx, dy = e.clientY - sy;
      if (!axis) {
        if (Math.abs(dx) < 6 && Math.abs(dy) < 6) return;
        axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
        if (axis === 'y') { dragging = false; start(); return; }
        track.setPointerCapture(pid);
        track.classList.add('drag');
      }
      moved = true;
      x = bx + dx;
      rail.style.transform = 'translate3d(' + x + 'px,0,0)';
    });
    var end = function (e) {
      if (!dragging || (e && e.pointerId !== pid)) return;
      dragging = false;
      track.classList.remove('drag');
      if (moved) {
        var s = step();
        var raw = -x / s;
        var d = raw - idx;
        idx = Math.abs(d) < 0.15 ? idx : (d > 0 ? Math.ceil(raw - 0.15) : Math.floor(raw + 0.15));
      }
      place(true);
      start();
    };
    track.addEventListener('pointerup', end);
    track.addEventListener('pointercancel', end);
    track.addEventListener('lostpointercapture', end);
    track.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    track.addEventListener('dragstart', function (e) { e.preventDefault(); });
  });

  /* ---------- інші горизонтальні треки: кнопки ---------- */
  document.querySelectorAll('[data-scroll]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var track = document.querySelector('[data-track="' + btn.dataset.scroll + '"]');
      if (!track || track.classList.contains('rv-on')) return;
      var first = track.firstElementChild;
      var step = first ? first.getBoundingClientRect().width + 18 : track.clientWidth * 0.8;
      track.scrollBy({ left: Number(btn.dataset.dir) * step, behavior: 'smooth' });
    });
  });

  /* ---------- мобільне меню ---------- */
  var menu = document.getElementById('mnav');
  var openers = document.querySelectorAll('[data-menu-open]');
  function openMenu() {
    if (!menu) return;
    menu.classList.add('open');
    doc.classList.add('menu-open');
    openers.forEach(function (b) { b.setAttribute('aria-expanded', 'true'); });
    if (lenis) lenis.stop();
    var c = menu.querySelector('[data-menu-close]'); if (c) c.focus({ preventScroll: true });
  }
  function closeMenu() {
    if (!menu || !menu.classList.contains('open')) return;
    menu.classList.remove('open');
    doc.classList.remove('menu-open');
    openers.forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
    if (lenis) lenis.start();
  }
  openers.forEach(function (b) { b.addEventListener('click', openMenu); });
  if (menu) {
    menu.querySelectorAll('[data-menu-close]').forEach(function (b) { b.addEventListener('click', closeMenu); });
    menu.addEventListener('click', function (e) { var a = e.target.closest('a'); if (a && !a.getAttribute('href').startsWith('#')) closeMenu(); });
    // в акордеоні відкрита лише одна група
    menu.querySelectorAll('details').forEach(function (d) {
      d.addEventListener('toggle', function () { if (d.open) menu.querySelectorAll('details[open]').forEach(function (o) { if (o !== d) o.open = false; }); });
    });
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });
  window.addEventListener('resize', function () { if (window.innerWidth > 1360) closeMenu(); });

  /* ---------- посилання «Усі …» на мобільному — після карток ---------- */
  var movers = Array.prototype.slice.call(document.querySelectorAll('.more-top')).map(function (el) {
    var mark = document.createComment('more-top');
    el.parentNode.insertBefore(mark, el);
    var sec = el.closest('section');
    var strip = sec && sec.querySelector('.cta-strip, .dips');
    var holder = document.createElement('div');
    holder.className = 'more-bottom';
    if (strip) { holder.style.marginTop = '28px'; strip.parentNode.insertBefore(holder, strip); }
    else if (sec) {
      var wrap = el.closest('[style*="max-width"]');
      holder.setAttribute('style', (wrap ? wrap.getAttribute('style') : '') + '; margin-top: 28px');
      sec.appendChild(holder);
    }
    return { el: el, mark: mark, holder: holder };
  });
  function placeMovers() {
    movers.forEach(function (m) {
      if (mqMobile.matches) { if (m.el.parentNode !== m.holder) m.holder.appendChild(m.el); m.holder.style.display = ''; }
      else { if (m.el.parentNode === m.holder) m.mark.parentNode.insertBefore(m.el, m.mark.nextSibling); m.holder.style.display = 'none'; }
    });
  }
  placeMovers();
  mqMobile.addEventListener('change', placeMovers);

  /* ---------- блог на мобільному — слайдер з крапками ---------- */
  document.querySelectorAll('.bslide').forEach(function (tr) {
    var items = Array.prototype.slice.call(tr.children);
    if (items.length < 2) return;
    var dots = document.createElement('div');
    dots.className = 'bs-dots';
    items.forEach(function (it, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', (doc.lang === 'ru' ? 'Статья ' : 'Стаття ') + (i + 1));
      b.addEventListener('click', function () { tr.scrollTo({ left: it.offsetLeft - items[0].offsetLeft, behavior: reduce ? 'auto' : 'smooth' }); });
      dots.appendChild(b);
    });
    tr.parentNode.insertBefore(dots, tr.nextSibling);
    var bs = Array.prototype.slice.call(dots.children);
    var upd = function () {
      var step = items.length > 1 ? items[1].offsetLeft - items[0].offsetLeft : 1;
      var max = tr.scrollWidth - tr.clientWidth;
      var i = tr.scrollLeft >= max - 4 ? items.length - 1 : Math.round(tr.scrollLeft / step);
      bs.forEach(function (b, k) { b.classList.toggle('on', k === i); });
    };
    tr.addEventListener('scroll', upd, { passive: true });
    window.addEventListener('resize', upd);
    upd();
  });

  /* ---------- сусідні блоки з однаковим фоном ---------- */
  (function () {
    var root = document.querySelector('.page');
    if (!root) return;
    var rootBg = getComputedStyle(root).backgroundColor;
    var bg = function (el) { var c = getComputedStyle(el).backgroundColor; return (c === 'rgba(0, 0, 0, 0)' || c === 'transparent') ? rootBg : c; };
    root.querySelectorAll('section').forEach(function (s) {
      var prev = s.previousElementSibling;
      if (!prev || prev.tagName !== 'SECTION' || s.parentNode !== prev.parentNode) return;
      if (bg(prev) === bg(s) && !s.style.borderRadius && !prev.style.borderRadius) s.classList.add('tight');
    });
  })();

  /* ---------- кнопка «вгору» ---------- */
  var tt = document.createElement('button');
  tt.type = 'button';
  tt.className = 'totop';
  tt.setAttribute('aria-label', doc.lang === 'ru' ? 'Наверх' : 'Нагору');
  tt.innerHTML = '<svg class="tt-ring" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" pathLength="100" stroke-dasharray="0 100"/></svg>' +
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg>';
  document.body.appendChild(tt);
  var ring = tt.querySelector('circle');
  tt.addEventListener('click', function () { scrollToY(0); });
  var ttUpdate = function () {
    var y = window.scrollY, max = document.documentElement.scrollHeight - window.innerHeight;
    tt.classList.toggle('show', y > 800);
    ring.setAttribute('stroke-dasharray', (max > 0 ? Math.min(100, y / max * 100) : 0).toFixed(1) + ' 100');
  };
  onScroll(ttUpdate);
  ttUpdate();
})();
