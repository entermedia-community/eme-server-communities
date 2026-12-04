/* Featured eME apps carousel: thumbnails on the left, slow cycling, click the screen to view it larger.
   Without this script the slides simply show one under another. */
(function () {
  "use strict";
  var DELAY = 7000;
  var root = document.querySelector("[data-carousel]");
  if (!root) return;
  var slides = [].slice.call(root.querySelectorAll(".ag-slides > li"));
  if (slides.length < 2) return;

  var current = 0, timer = null, hover = false, focus = false;
  var stopped = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function make(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  var nav = make("div", "ag-thumbs");
  var thumbs = slides.map(function (slide, i) {
    var b = make("button");
    b.type = "button";
    b.setAttribute("aria-label", "Show " + slide.querySelector("strong").textContent);
    var img = make("img");
    img.src = slide.querySelector("img").getAttribute("data-thumb");
    img.alt = "";
    b.appendChild(img);
    b.addEventListener("click", function () { show(i); schedule(); });
    nav.appendChild(b);
    return b;
  });
  var pause = make("button", "ag-pause");
  pause.type = "button";
  pause.addEventListener("click", function () { stopped = !stopped; label(); schedule(); });
  nav.appendChild(pause);
  root.insertBefore(nav, root.firstChild);
  root.classList.add("is-live");

  var dialog = make("dialog", "ag-lightbox");
  var close = make("button", "", "Close");
  close.type = "button";
  var big = make("img");
  dialog.appendChild(close);
  dialog.appendChild(big);
  document.body.appendChild(dialog);
  // a click on the backdrop, the picture or the button closes the large view
  dialog.addEventListener("click", function () { dialog.close(); });
  dialog.addEventListener("close", schedule);

  slides.forEach(function (slide) {
    slide.querySelector("a").addEventListener("click", function (e) {
      if (!dialog.showModal) return; // old browsers follow the link to the picture
      e.preventDefault();
      var img = slide.querySelector("img");
      big.src = slide.querySelector("a").getAttribute("href"); // full size file, loaded only now
      big.alt = img.alt;
      // fill the window even when the picture file is small
      var ratio = img.getAttribute("width") / img.getAttribute("height");
      big.style.width = "min(96vw - 24px, (94vh - 70px) * " + ratio + ")";
      dialog.showModal();
      schedule();
    });
  });

  function show(i) {
    current = (i + slides.length) % slides.length;
    slides.forEach(function (s, n) { s.hidden = n !== current; });
    thumbs.forEach(function (t, n) { t.setAttribute("aria-current", n === current ? "true" : "false"); });
  }

  function label() { pause.textContent = stopped ? "Play" : "Pause"; }

  function schedule() {
    clearTimeout(timer);
    if (stopped || hover || focus || dialog.open) return;
    timer = setTimeout(function () { show(current + 1); schedule(); }, DELAY);
  }

  root.addEventListener("mouseenter", function () { hover = true; schedule(); });
  root.addEventListener("mouseleave", function () { hover = false; schedule(); });
  // only keyboard focus holds the slide, so a mouse click does not stop the cycle for good
  root.addEventListener("focusin", function (e) { focus = e.target.matches(":focus-visible"); schedule(); });
  root.addEventListener("focusout", function () { focus = false; schedule(); });

  show(0);
  label();
  schedule();
})();
