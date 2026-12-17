/* Full screen deck: arrows, space, click or swipe to move; F for full screen. Reads data-lang, data-pdf, data-alt, data-alt-label from <body>. */
(function () {
  var root = document.documentElement, body = document.body;
  var slides = [].slice.call(document.querySelectorAll('.slide'));
  if (!slides.length) return;
  root.classList.add('deck');
  var es = (body.getAttribute('data-lang') || root.lang) === 'es';
  var T = es
    ? { prev: 'Anterior', next: 'Siguiente', full: 'Pantalla completa', pdf: 'Descargar PDF' }
    : { prev: 'Previous', next: 'Next', full: 'Full screen', pdf: 'Download PDF' };
  var i = 0;

  function el(tag, cls, text, attrs) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    for (var k in (attrs || {})) n.setAttribute(k, attrs[k]);
    return n;
  }
  var bar = el('nav', 'deck-bar', '', { 'aria-label': 'Deck' });
  var prev = el('button', '', '‹', { type: 'button', 'aria-label': T.prev });
  var count = el('span', 'count');
  var next = el('button', '', '›', { type: 'button', 'aria-label': T.next });
  var full = el('button', 'opt', T.full, { type: 'button' });
  bar.appendChild(prev); bar.appendChild(count); bar.appendChild(next);
  bar.appendChild(el('span', 'sep')); bar.appendChild(full);
  if (body.getAttribute('data-alt')) {
    bar.appendChild(el('a', 'opt', body.getAttribute('data-alt-label') || '', { href: body.getAttribute('data-alt') }));
  }
  if (body.getAttribute('data-pdf')) {
    bar.appendChild(el('a', '', T.pdf, { href: body.getAttribute('data-pdf'), download: '' }));
  }
  body.appendChild(bar);

  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach(function (s, k) { s.classList.toggle('current', k === i); });
    count.textContent = (i + 1) + ' / ' + slides.length;
    if (history.replaceState) history.replaceState(null, '', '#' + (i + 1));
  }
  function toggleFull() {
    if (document.fullscreenElement) document.exitFullscreen();
    else if (root.requestFullscreen) root.requestFullscreen();
  }
  prev.addEventListener('click', function (e) { e.stopPropagation(); show(i - 1); });
  next.addEventListener('click', function (e) { e.stopPropagation(); show(i + 1); });
  full.addEventListener('click', function (e) { e.stopPropagation(); toggleFull(); });

  document.addEventListener('keydown', function (e) {
    if (e.target.closest && e.target.closest('input,textarea,select')) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var k = e.key;
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ') { show(i + 1); e.preventDefault(); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp') { show(i - 1); e.preventDefault(); }
    else if (k === 'Home') { show(0); e.preventDefault(); }
    else if (k === 'End') { show(slides.length - 1); e.preventDefault(); }
    else if (k === 'f' || k === 'F') { toggleFull(); }
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest('a,button,input,textarea,select,.deck-bar')) return;
    show(e.clientX < window.innerWidth * 0.25 ? i - 1 : i + 1);
  });
  var x0 = null;
  document.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) show(dx < 0 ? i + 1 : i - 1);
  }, { passive: true });

  var idle;
  function wake() { bar.classList.remove('idle'); clearTimeout(idle); idle = setTimeout(function () { bar.classList.add('idle'); }, 3000); }
  ['mousemove', 'touchstart', 'keydown'].forEach(function (ev) { document.addEventListener(ev, wake, { passive: true }); });
  wake();

  var start = parseInt((location.hash || '').slice(1), 10);
  show(isNaN(start) ? 0 : start - 1);
})();
