/* eME proposal builder (costs.html).
 * Drafts a client proposal from the form: the reseller's value added services (ADDS), EME Provided Sprints and
 * hosting. Keeps the agency's earnings on screen only, and hands the details to the eME chat
 * (window.emeChat) for an AI rewrite. Avoid template literals: the page is rendered by Velocity. */
(function () {
  var SPRINT = 1500, HOSTING = 149, YEAR = HOSTING * 12, MONTHS = 3; // months of monthly services counted in the total cost
  var form = document.getElementById('pb-form');
  if (!form) return;
  var el = function (id) { return document.getElementById(id); };
  var money = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
  var num = function (name, dflt) { var v = parseFloat(form.elements[name].value); return isNaN(v) || v < 0 ? dflt : v; };
  var txt = function (name, dflt) { return (form.elements[name].value || '').trim() || dflt; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  // value added services: once or monthly, example prices the reseller can change
  var ADDS = [
    { name: 'AI Based Setup and Coaching 3 Months', price: 1000, on: true, monthly: true, months: 3, text: 'AI based setup of eME, with coaching for your team. Billed monthly for 3 months.', step: 'Setup: AI based setup, with coaching over the first 3 months' },
    { name: 'Project management', price: 600, on: false, text: 'One point of contact who plans the work, keeps the schedule and reports progress.', step: 'Kickoff: we agree on goals, schedule and who is involved' },
    { name: 'Requirements and skill gathering', price: 960, on: false, text: 'We learn how your team works and record it as skills that eME follows.', step: 'Discovery: we gather your requirements and the skills of your team' },
    { name: 'Pilot project', price: 1200, on: false, text: 'A small group tries eME on one real process before everyone does.', step: 'Pilot: a small group uses eME on one real process' },
    { name: 'Data and system setup', price: 600, on: false, text: 'We load your information and connect the tools you already use.', step: 'Setup: we load your information and connect your tools' },
    { name: 'End user training', price: 480, on: false, text: 'Hands on sessions so each person is confident using eME.', step: 'Training: hands on sessions for your team' },
    { name: 'Process improvement reviews', price: 200, on: false, monthly: true, text: 'A regular review of how the work is going and what to improve next.' }
  ];

  var box = el('pb-adds');
  ADDS.forEach(function (a, i) {
    box.insertAdjacentHTML('beforeend',
      '<div class="pb-add"><label class="pb-pick"><input type="checkbox" name="add" value="' + i + '"' + (a.on ? ' checked' : '') + '>' +
      '<span><strong>' + esc(a.name) + '</strong><em>' + esc(a.text) + '</em></span></label>' +
      '<span class="pb-unit">$<input name="price' + i + '" type="number" min="0" max="100000" value="' + a.price + '" aria-label="' + esc(a.name) + ' price">' +
      (a.monthly ? 'a month' : 'one time') + '</span></div>');
  });

  // agency name and logo passed by a reseller landing page: costs.html?agency=Name&logo=file.png
  var query = new URLSearchParams(window.location.search);
  var agency = (query.get('agency') || '').trim().slice(0, 80);
  var logo = query.get('logo') || '';
  // file name only, so the link can't load an image from anywhere else
  if (!/^[a-z0-9-]+\.(png|svg|jpg|webp)$/.test(logo)) logo = '';
  if (agency) form.elements.agency.value = agency;
  var logos = document.querySelectorAll('.pb-logo');
  if (logo) [].forEach.call(logos, function (img) { img.src = './overview/agencies/' + logo; img.alt = agency; });

  function list(a) {
    if (a.length < 2) return a.join('');
    return a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  }

  function state() {
    var adds = [].slice.call(form.querySelectorAll('input[name=add]:checked')).map(function (c) {
      var a = ADDS[+c.value];
      return { name: a.name, text: a.text, step: a.step, months: a.months, monthly: !!a.monthly, price: num('price' + c.value, 0) };
    });
    var sum = function (monthly) { return adds.reduce(function (t, a) { return a.monthly === monthly ? t + a.price : t; }, 0); };
    var sprints = Math.round(num('sprints', 0)), valid = Math.round(num('valid', 30)) || 30;
    var hosting = form.querySelector('input[name=hosting]:checked').value;
    return {
      agency: txt('agency', '[Your agency name]'), author: txt('author', ''), email: txt('email', ''),
      client: txt('client', 'your organization'), goal: txt('goal', ''),
      adds: adds, sprints: sprints, valid: valid, hosting: hosting,
      setup: sum(false), retainer: sum(true), sprintTotal: sprints * SPRINT
    };
  }

  function order(step) {
    return ['Kickoff', 'Discovery', 'Setup', 'Pilot', 'Build', 'Training'].indexOf(step.split(':')[0]);
  }

  function render() {
    var s = state();
    var today = new Date(), until = new Date(today.getTime() + s.valid * 864e5);
    var fmt = function (d) { return d.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }); };
    var names = s.adds.map(function (a) { return /^[A-Z][a-z]/.test(a.name) ? a.name.charAt(0).toLowerCase() + a.name.slice(1) : a.name; });

    // the logo belongs to the passed agency: hide it if the name is changed
    [].forEach.call(logos, function (img) { img.hidden = !logo || s.agency !== (agency || s.agency); });

    el('pb-d-title').textContent = 'eME for ' + s.client;
    el('pb-d-meta').textContent = 'Prepared by ' + s.agency + (s.author ? ', ' + s.author : '') + '  ·  ' + fmt(today) + '  ·  Valid until ' + fmt(until);

    el('pb-d-summary').textContent =
      (s.goal ? s.client + ' wants to ' + s.goal.replace(/^(to |we want to |i want to )/i, '').replace(/\.$/, '') + '. ' : '') +
      s.agency + ' will set up eME on ' + s.client + '’s own private server' + (names.length ? ', with ' + list(names) : '') +
      '. Your team gets one app in the browser and on phones, a live dashboard, and an Electronic Me for each person that takes on routine follow ups, reports and record keeping.';

    var steps = s.adds.filter(function (a) { return a.step; }).map(function (a) { return a.step; });
    if (s.sprints) steps.push('Build: ' + (s.sprints === 1 ? 'one EME Provided Sprint' : s.sprints + ' EME Provided Sprints') + ' for the connections and features specific to ' + s.client);
    // training comes after the build
    steps.sort(function (a, b) { return order(a) - order(b); });
    steps.push('Launch: your team starts using the app');
    steps.push('Every month: maintenance, updates and improvements as your work changes');
    el('pb-d-time').innerHTML = steps.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('');

    var rows = [];
    var item = function (name, text, price) { rows.push('<tr><td><strong>' + esc(name) + '</strong><span>' + esc(text) + '</span></td><td class="num">' + esc(price) + '</td></tr>'); };
    var head = function (t) { rows.push('<tr class="pb-group"><td colspan="2">' + t + '</td></tr>'); };
    var total = function (t, price) { rows.push('<tr class="pb-sum"><td>' + t + '</td><td class="num">' + esc(price) + '</td></tr>'); };

    var yours = function (monthly, title, label) {
      var picked = s.adds.filter(function (a) { return a.monthly === monthly; });
      if (!picked.length) return;
      var per = monthly ? ' / month' : '';
      head('Provided by ' + esc(s.agency) + ', ' + title);
      picked.forEach(function (a) { item(a.name, a.text, money(a.price) + per); });
      total(label, money(monthly ? s.retainer * MONTHS : s.setup));
    };
    yours(false, 'one time', 'One time total');
    yours(true, 'every month', MONTHS + ' months total');
    head('Provided by EME');
    if (s.sprints) item('EME Provided Sprint' + (s.sprints > 1 ? 's × ' + s.sprints : ''), 'Features and connections built for you and maintained long term.', money(s.sprintTotal));
    item('Private eME server hosting, 12 months', 'Your own server, with maintenance and updates. ' + money(HOSTING) + ' a month.', money(YEAR));
    total('EME total', money(s.sprintTotal + YEAR));
    total('Total cost', money(s.setup + s.retainer * MONTHS + s.sprintTotal + YEAR));
    el('pb-d-items').innerHTML = rows.join('');
    el('pb-d-fine').textContent = 'The total cost includes 12 months of hosting' + (s.retainer ? ' and ' + MONTHS + ' months of monthly services' : '') + '. ' +
      (s.hosting === 'direct'
        ? 'Hosting is billed to you directly by EME World at ' + money(HOSTING) + ' a month.'
        : 'Hosting is billed to you by ' + s.agency + ' at ' + money(HOSTING) + ' a month.');

    el('pb-d-next').textContent = 'Reply to accept this proposal' + (s.email ? ' or write to ' + s.email : '') +
      ', and ' + s.agency + ' will schedule the first session within a week.';

    // agency only
    el('pb-e-once').textContent = money(s.setup);
    el('pb-e-month').textContent = money(s.retainer);
    return s;
  }

  function plain() {
    var d = el('pb-doc'), out = [];
    d.querySelectorAll('h2, h3, h4, p, li, tr').forEach(function (n) {
      if (n.tagName === 'TR') {
        out.push([].map.call(n.children, function (c) {
          return c.firstElementChild ? [].map.call(c.children, function (e) { return e.textContent; }).join(': ') : c.textContent;
        }).join('    '));
        return;
      }
      if (n.closest('li') && n.tagName !== 'LI') return;
      var t = n.textContent.trim(); if (!t) return;
      if (/^H/.test(n.tagName)) out.push('', t.toUpperCase());
      else if (n.tagName === 'LI') out.push('- ' + t);
      else out.push(t);
    });
    return out.join('\n').trim();
  }

  form.addEventListener('input', render);
  form.addEventListener('change', render);

  el('pb-print').addEventListener('click', function () { window.print(); });

  el('pb-copy').addEventListener('click', function () {
    var b = this;
    navigator.clipboard.writeText(plain()).then(function () {
      b.textContent = 'Copied';
      setTimeout(function () { b.textContent = 'Copy text'; }, 1600);
    });
  });

  el('pb-ai').addEventListener('click', function () {
    var s = render();
    var ask = 'Write a client proposal for ' + s.client + ' from ' + s.agency + '. ' +
      (s.goal ? 'The client wants to: ' + s.goal + '. ' : '') +
      'Services we add: ' + (s.adds.map(function (a) { return a.name + ' ' + money(a.price) + (a.monthly ? ' a month' : ''); }).join(', ') || 'to be decided') + '. ' +
      'Prices to show the client: ' + s.sprints + ' EME Provided Sprint(s) at ' + money(SPRINT) + ' each, ' +
      '12 months of hosting at ' + money(YEAR) + ' billed ' + (s.hosting === 'direct' ? 'directly by EME World' : 'by us') + '. ' +
      'Show the sprints and hosting in a section called Provided by EME, separate from our services. ' +
      'Use a warm, confident tone, plain English, and focus on what the client gets. Here is my draft:\n\n' + plain();
    if (window.emeChat) window.emeChat.open(ask);
    else window.location.href = '/site/app/?message=' + encodeURIComponent(ask.slice(0, 1500));
  });

  render();
})();
