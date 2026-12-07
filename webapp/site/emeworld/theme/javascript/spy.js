/* Side menu: highlights the home page section being read. Does nothing on other pages. */
(function () {
  if (!document.querySelector('.side-nav a[data-spy="home"].on')) return;
  // section id -> data-spy of its menu item. Add a menu item in sitepage.html for each new home section.
  var MAP = { top: 'home', why: 'why', compare: 'compare', try: 'try', pricing: 'pricing', agencies: 'agencies', faq: 'faq', contact: 'contact' };
  var links = document.querySelectorAll('.side-nav a[data-spy]');
  var sections = document.querySelectorAll('main section[id]');
  var current, waiting;

  function update() {
    waiting = false;
    var line = window.innerHeight * 0.35, id = 'top';
    [].forEach.call(sections, function (s) { if (s.getBoundingClientRect().top <= line) id = s.id; });
    // the last section may be too short to reach the line
    var end = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
    if (end && sections.length) id = sections[sections.length - 1].id;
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
