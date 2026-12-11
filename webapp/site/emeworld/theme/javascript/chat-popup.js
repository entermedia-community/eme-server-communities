/*
 * PLACEHOLDER chat popup, only on pages whose xconf sets chatplaceholder (partners without a bot yet).
 * Every other page uses the live chat, /site/salesbot/embed.js.
 *
 * Hooks the pages already use, so keep them when the live code goes in:
 *   - Any element with  data-chat-open                 opens the popup.
 *   - Add               data-prompt="Question text"    to also send that question.
 *   - One element with  data-chat-prompts='["A","B"]'  sets the starter prompts for that page.
 *   - An element with   data-bot-slot                  is a reserved in-page spot for the bot.
 *   - window.emeChat.open(prompt?), .close(), .send(text)
 *   - Every message the visitor sends fires "eme-chat:send" on window, with event.detail.text.
 */
(function () {
  "use strict";

  var DEFAULT_PROMPTS = [
    "What can eME build for my clients?",
    "How does agency pricing work?",
    "Do I need to know how to code?",
    "Show me a field service example"
  ];

  // Photo of Christopher B. for the chat avatar. The initials show until this file exists.
  var ME = document.currentScript && document.currentScript.src;
  var AVATAR = ME ? ME.replace(/javascript\/chat-popup\.js.*$/, "images/echristopher.jpg") : "./theme/images/echristopher.jpg";
  var WELCOME = "Hi, I'm eChristopher, Christopher B.'s Electronic Me. Ask me what you could build and sell to your clients.";
  var PLACEHOLDER_REPLY =
    "Thanks for your question. Live chat is being set up on this page. " +
    "For now you can open the full eME app or request a meeting and our team will answer.";

  var launcher, panel, log, input, promptsBox;
  var persona = null; // set from data-chat-persona on pages with their own sales chat

  function pagePersona() {
    var holder = document.querySelector("[data-chat-persona]");
    if (!holder) return null;
    try { return JSON.parse(holder.getAttribute("data-chat-persona")); } catch (e) { return null; }
  }

  function initials(name) {
    return /^e[A-Z]/.test(name) ? name.slice(0, 2) : name.charAt(0);
  }

  function el(tag, attrs, text) {
    var node = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    if (text) node.textContent = text;
    return node;
  }

  function pagePrompts() {
    var holder = document.querySelector("[data-chat-prompts]");
    if (!holder) return DEFAULT_PROMPTS;
    try {
      var list = JSON.parse(holder.getAttribute("data-chat-prompts"));
      return Array.isArray(list) && list.length ? list.slice(0, 4) : DEFAULT_PROMPTS;
    } catch (e) { return DEFAULT_PROMPTS; }
  }

  function addMessage(who, text) {
    var msg = el("div", { "class": "eme-chat-msg " + who }, text);
    log.appendChild(msg);
    log.scrollTop = log.scrollHeight;
    return msg;
  }

  function addPlaceholderReply() {
    if (persona) {
      var own = addMessage("bot", "Thanks for your question. Live chat is being set up on this page. For now you can reach the team directly.\n");
      own.appendChild(el("a", { href: persona.contact, rel: "noopener" }, "Contact " + persona.company));
      log.scrollTop = log.scrollHeight;
      return;
    }
    var msg = addMessage("bot", PLACEHOLDER_REPLY + "\n");
    var app = el("a", { href: "/site/app" }, "Open eME");
    var meet = el("a", { href: "#open-schedule-meeting" }, "Request a meeting");
    meet.addEventListener("click", function (e) {
      var link = document.getElementById("schedule-meeting");
      if (link) { e.preventDefault(); close(); link.click(); }
    });
    msg.appendChild(app);
    msg.appendChild(document.createTextNode("  ·  "));
    msg.appendChild(meet);
    log.scrollTop = log.scrollHeight;
  }

  function send(text) {
    text = (text || "").trim();
    if (!text) return;
    if (panel.hidden) show();
    addMessage("me", text);
    promptsBox.hidden = true;
    window.dispatchEvent(new CustomEvent("eme-chat:send", { detail: { text: text } }));
    setTimeout(addPlaceholderReply, 600);
  }

  function show() {
    panel.hidden = false;
    launcher.setAttribute("aria-expanded", "true");
  }

  function open(prompt) {
    show();
    if (prompt) send(prompt); else input.focus();
  }

  function close() {
    panel.hidden = true;
    launcher.setAttribute("aria-expanded", "false");
    launcher.focus();
  }

  function build() {
    persona = pagePersona();
    var who = persona ? persona.name : "eChristopher B.";
    launcher = el("button", { type: "button", "class": "eme-chat-launch", "aria-controls": "eme-chat", "aria-expanded": "false" });
    launcher.innerHTML =
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
      '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/></svg><span>Talk to eME</span>';
    if (persona) launcher.querySelector("span").textContent = persona.company === persona.name ? "Chat" : "Chat with " + (persona.name.indexOf(persona.company) === 0 ? "sales" : persona.name);
    var face = el("img", { src: AVATAR, alt: "", "class": "eme-chat-launch-photo" });
    face.addEventListener("error", function () { face.remove(); });
    if (!persona) launcher.insertBefore(face, launcher.firstChild); // the photo is Christopher's only

    panel = el("section", { id: "eme-chat", "class": "eme-chat", role: "dialog", "aria-label": "Chat with " + who });
    panel.hidden = true;

    var head = el("header", { "class": "eme-chat-head" });
    var avatar = el("div", { "class": "eme-chat-avatar", "aria-hidden": "true" }, persona ? initials(who) : "eCB");
    var photo = el("img", { src: AVATAR, alt: "" });
    photo.addEventListener("error", function () { photo.remove(); });
    if (!persona) avatar.appendChild(photo);
    head.appendChild(avatar);
    var title = el("div", { "class": "eme-chat-title" });
    title.appendChild(el("strong", null, who));
    if (persona) title.appendChild(el("span", null, "Sales, " + persona.company));
    head.appendChild(title);
    var closeBtn = el("button", { type: "button", "class": "eme-chat-close", "aria-label": "Close chat" }, "×");
    head.appendChild(closeBtn);

    log = el("div", { "class": "eme-chat-log", "aria-live": "polite" });

    promptsBox = el("div", { "class": "eme-chat-prompts" });
    pagePrompts().forEach(function (p) {
      var b = el("button", { type: "button" }, p);
      b.addEventListener("click", function () { send(p); });
      promptsBox.appendChild(b);
    });

    var form = el("form", { "class": "eme-chat-form" });
    input = el("input", { type: "text", name: "message", placeholder: persona ? "Ask a question" : "Ask eChristopher a question", "aria-label": "Your message", autocomplete: "off" });
    form.appendChild(input);
    form.appendChild(el("button", { type: "submit" }, "Send"));

    panel.appendChild(head);
    panel.appendChild(log);
    panel.appendChild(promptsBox);
    panel.appendChild(form);
    panel.appendChild(el("p", { "class": "eme-chat-note" }, "Preview. Live chat coming soon."));

    document.body.appendChild(launcher);
    document.body.appendChild(panel);

    addMessage("bot", persona ? persona.welcome : WELCOME);
    // open on arrival, without taking focus; small screens keep the button so the page stays readable
    if (persona && persona.open && window.matchMedia("(min-width: 900px)").matches) show();

    launcher.addEventListener("click", function () { open(); });
    closeBtn.addEventListener("click", close);
    form.addEventListener("submit", function (e) { e.preventDefault(); send(input.value); input.value = ""; });
    panel.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });

    document.addEventListener("click", function (e) {
      var trigger = e.target.closest && e.target.closest("[data-chat-open]");
      if (!trigger) return;
      e.preventDefault();
      open(trigger.getAttribute("data-prompt"));
    });

    window.emeChat = { open: open, close: close, send: send };
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build);
  else build();
})();
