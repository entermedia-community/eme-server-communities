/* Side menu: highlights the home page section being read. Does nothing on other pages. */
(function () {
  if (!document.querySelector('.side-nav a[data-spy="home"].on')) return;
  // section id -> data-spy of its menu item. Sections not listed (FAQ, contact) highlight nothing.
  var MAP = { top: 'home', why: 'home', compare: 'home', try: 'home', sell: 'solutions', pricing: 'pricing', agencies: 'agencies' };
  var links = document.querySelectorAll('.side-nav a[data-spy]');
  var sections = document.querySelectorAll('main section[id]');
  var current, waiting;

  function update() {
    waiting = false;
    var line = window.innerHeight * 0.35, id = 'top';
    [].forEach.call(sections, function (s) { if (s.getBoundingClientRect().top <= line) id = s.id; });
    var key = MAP[id] || '';
    if (key === current) return;
    current = key;
    [].forEach.call(links, function (a) {
      var on = a.getAttribute('data-spy') === key;
      a.classList.toggle('on', on);
      if (on) a.setAttribute('aria-current', 'location');
      else a.removeAttribute('aria-current');
    });
  }

  function queue() {
    if (!waiting) { waiting = true; window.requestAnimationFrame(update); }
  }

  window.addEventListener('scroll', queue, { passive: true });
  window.addEventListener('resize', queue);
  window.addEventListener('load', queue);
  update();
})();
