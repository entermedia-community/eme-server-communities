---
name: eme-website-strategist
description: Strategy, copy rules and page generators for the EME World marketing site (webapp/site/emeworld), aimed at non-technical AI consultants and automation agencies. Use when writing or changing site copy, the home page, pricing, template (solution-*) pages, problem (fix-*) pages, the searchable solutions index, dashboard/phone screen SVGs, or the placeholder chat popup.
---

# eME website strategy and conversion

## 1. Positioning
- **Brand:** always **eME** (lowercase e, uppercase ME), short for **Electronic Me**. The company is EME World.
- **One sentence:** eME is the self contained, no code AI business platform that lets independent AI consultants and automation agencies launch custom web and mobile apps, live operations dashboards and staff assistants, backed by enterprise Java and done for you engineering.
- **Buyer (home page):** independent AI consultants and boutique automation agencies who **do not code** and sell to SMBs and mid sized organizations. Address only this audience on the home page.
- **End users:** operations heavy businesses (field services, logistics, clinics, agencies, institutions).

## 2. Pillars (always enforce)
- **A. Collective intelligence.** eME is on the team's side: every person gets an AI counterpart (Christopher gets **e-Christopher**) that takes on follow ups, field reports and data entry so people get more done. Teams embrace AI when it is on their side. (Never pitch it as cutting staff, and don't raise that fear either.)
- **B. Everything in one place.** eME brings chat, app, dashboard and AI together in one self contained system that runs smoothly for years. When comparing with separate tools, describe them neutrally ("connect several tools yourself") and put the energy on what eME adds.
- **C. Enterprise Java = stability.** Never ask visitors to write Java or pitch Java developers. Java means longevity, reliability and easier client IT approval ("the foundation banks, universities and institutions run").
- **D. LGPL open source = open for good.** The license is **LGPL, not Apache 2.0**. Frame it as a gain: the code stays open for good, clients own their system and keep the freedom to choose. eME runs its own AI models, so client data stays with the client.
- **E. Institutional proof.** Write **United Nations, CBC, Yale University** as plain text (search and AI engines must read it): "Built on the same enterprise foundation trusted by".
- **F. Flutter for web and mobile.** eME UIs are Flutter, so one app runs in the browser and on iPhone and Android. Clients get web and mobile without paying for two apps. Say "Flutter" once as proof; don't explain it technically.
- **H. Vibe coding (home `#chat-based`).** Heading "Sell custom AI eME enabled apps to your clients, built by chatting", written as plain paragraphs, no cards. Describe the creation process: the agency describes screens, fields, workflows and dashboards and eME builds a first version from one prompt; models are the built in ones at a flat price or Claude, OpenAI, Qwen or DeepSeek, chosen per client; eME saves **skills files** that capture the client's business requirements and the Java skills logic behind the app; every approved change is deployed instantly to web and phones. Below it a short list (title "An Electronic Me for every employee"): learns each person over time, speaks for the role with knowledge files on the profile, empowers staff. The Client Chat Portal and 3rd Party (MCP) chat integration cards were removed from the home page.
- **G. Agencies building on eME.** GenAI Labs (genailabs.tech, helps mid size organizations go AI native), Level Up (levelup.gt, Guatemala: tech talent, training, custom projects) and TrazerEdge (trazeredge.com: content technology, EnterMedia DAM, Drupal, OpenKM). They use the no code solution for reliable, scalable systems that eME switches on with its AI models and supports with low cost hosting. Logos were taken from their own sites at the owner's request; confirm each agency is happy to be shown.

## 3. Pricing (confirmed by the owner)
Show tiers most expensive first on the home page: Custom Solution Sprint $1,500, eME Hosting Only $149/month, Open Source Community $0 (self hosted). (The Agency Partner Plan was dropped; don't offer white label agency branding unless the owner confirms it.)
Anchor high first: **a typical custom mobile app costs $30,000 or more; an eME Custom Sprint is $1,500.** Always note the $30,000 is a broad industry estimate.
- eME Hosting Only (was Turnkey Client Instance) **$149/month per client**, we bill only the hosting (no resale calculator, no resale price claims): the agency does the customization itself by chatting; includes an **Autonomous Private Server** (dedicated, self contained), web and mobile app, solution recipes, maintenance.
- Custom Solution Sprint **$1,500 one time** (agencies mark it up in their own custom proposals; this is how they earn, along with their own chat customization work): our engineers do the heavy lifting, maintained long term.
- Open Source Community **$0** (LGPL, self hosted).
- Known inconsistency to leave alone unless asked: pro.html says $1500 install + **$150**/month hosting.

## 4. Tone
**Always positive: say what you get, not what you lose.** Headlines, chips, FAQ questions and card copy describe gains ("built by chatting", "yours for good", "for the price of one", "about 5% of a typical $30,000 app"), not pain or fear ("no code", "never locked in", "breaks at 2 AM", "replace", "without"). Turn "Do I need to code? No." into "How do I build client apps? By chatting." Pain-style search phrases may stay in `keywords` metadata only.

**No contrast formulas.** Don't write headlines or lines that set one idea against another: "One app, every screen", "Powerful, yet gentle", "Simple but smart", "Hardware, not tokens", "Less X, more Y", "Not just X, it's Y". State the one benefit directly instead: "Your app runs in the browser and on phones", "Easy for staff to learn", "Pay for hardware at a flat price".

**No cards anywhere on the site. Always choose an SVG instead.** No boxed panels (background, border, rounded corners) around content. Show the idea as an SVG graphic (`overview/*.svg`), or set text open on the page with spacing and thin rules, or use a table. `theme/css/nocards.css` (loaded last by `sitepage.html`) strips box styling from the old card classes; don't add new ones. Screenshots, chat mock ups, forms, buttons and chips are not cards. The one exception the owner asked for is the outline around the first pricing column.

**No text-only step sections.** Don't create "How the day flows", "How it works" or similar numbered step-by-step sections made only of text: they are hard to understand. Show a process only as a visual, ideally a Gantt chart (a schedule of who does what and when, like the crew schedule dashboards). If there is no chart, leave the section out. Workflow steps may still feed search data, the build prompt and the proposal builder.

Plain English for smart non-coders. No jargon on conversion pages (no "vector embeddings", "orchestration", "containerization", "API endpoints"). Outcome first: what the consultant can sell and how easily it is maintained. Name other tools only in factual "alternative to X" wording.

## 5. Site map and structure
- The home hero's phone is a WhatsApp customer chat (`field-service-whatsapp.svg`, from `whatsapp_phone()` in screens.py) beside the dashboard.
- `index.html`: agency home. Section order: hero (headline "Your eME thinks and acts like you.", Electronic Me lead, animated `overview/eme-custom-app-hub.svg` showing stacked custom apps with employees + eME on one side and customers on the other; CTAs **Talk to eME** + **See agency pricing**) → proof bar → `#try`/`#chat-based` vibe coding paragraphs + Electronic Me list → `#compare` "One adaptive system that lasts for years" table → `#sell` "Solutions you can sell" (three open gallery entries with big dashboard screenshots) → `#agencies` Featured AI Consultants → `#pricing` (`overview/eme-price-compare.svg`, then 3 open tier columns each topped by an SVG `overview/price-*.svg`, most expensive first, outline on the Custom Solution Sprint) → FAQ → CTA → contact. Sections alternate backgrounds (plain, soft, tint, dark). The old `#apps`, `#eme` and "Talk to eME" chat slot sections were removed.
- `ai-solutions-for-agencies.html`: searchable "Solutions" index (menu label Solutions); search box, **Markets** chips (from each page's categories or market; problem pages are "Agency win"; picking several shows any match); no technology, type or sort controls; state in the URL (`?q=&market=`) so filtered views can be linked.
- `vibe-coded/<slug>.html`: **solution recipes** (each has its own URL for SEO; nine so far, including SalesBot, Knowledge and Media Database, Finance Manager and the pro.html dashboards Help Desk Tickets, Ride Share Operations, Product Sales Dashboard) (never call them templates or example apps). A solution is a recipe: a specific configuration of **integrations, skills and plugins** that work together, which can be vibe coded in eME from one **build prompt**. Sections: workflow, screens, the recipe (three lists + the build prompt with Build it with eME and Copy prompt buttons), Electronic Me pairs, try it, sell it, FAQ, related. Each `kind='template'` entry in pages.py needs `recipe=dict(integrations, skills, plugins)` and `build_prompt`; write the prompt as a plain instruction a consultant could paste and adapt.
- `fix-<slug>.html`: bottom of funnel "agency win" pages for buyers solving a specific problem right now. The title promises the outcome; sections: what you and your client gain, how eME does it, neutral comparison table, screens, try it, FAQ. Not blog posts.
- Agencies appear only in the home `#agencies` section (agencies.html was removed).
- `technology-stack.html`: **Technology Stack** (replaced it-departments.html). Focus is how easy the stack is to use: cards for the client's staff, the consultant, the client's IT team and the years ahead; a plain words stack table (layer, what it is, what it gives you); short answers. Styles in `theme/css/it.css`.
- `costs.html`: the **Proposal builder** (menu label) for agencies to bill their clients. Form (agency, client, solutions, sprint markup, setup hours and rate, monthly support, hosting billed direct or included) drives a live client proposal; an agency only earnings panel is left out of print and copy; "Ask eME to write it" sends the draft to the chat. Logic in `theme/javascript/proposal.js`, solution data in `theme/javascript/solutions-data.js` (generated by pages.py), styles in `theme/css/costs.css`.
- SalesBot is the solution `vibe-coded/salesbot.html` (the old SalesBot.html page and its $20 price were removed). `pro.html`: eME Pro; its dashboard gallery links each dashboard to its solution page. `ai-solutions-for-agencies.html` shows a large screenshot on every card.
- Folders: the layout prefixes its links with `$b` (from the page property `sitebase`, default `.`). Pages in a subfolder need `<property name="sitebase">..</property>` in their xconf and `../` links in the body; pages.py does both for `vibe-coded/`. Other pages stay flat.

**Side menu** (keep it short, only what a consultant needs): Home, Solutions, Pricing, Proposal builder, Technology Stack, plus the Talk to eME and Meeting Request buttons. No home section anchors; Developers, eME Pro and Architecture live in the footer.

## 6. How to build pages
Run from `webapp/site/emeworld`:
- `python3 .../scripts/pages.py`: writes every page in its `PAGES` list (+ `.xconf`) and `ai-solutions-for-agencies.html`. Add a page by adding a dict (kind, slug, order, title, h1, market, roles, tags, summary, lead, keywords, workflow, prompts, faq, related, and `pairs`/`phone`/`dash` for templates or `why`/`compare`/`dash` for problems). Remove names from `COMING` as they get built.
- `python3 .../scripts/connect.py`: the visitors, dashboard and employees graphic used on index.html.
- `python3 .../scripts/screens.py`: phone and dashboard SVGs in `overview/solutions/` (sample data, labelled). Card images on ai-solutions-for-agencies.html come from each page's `thumb` (falls back to `dash`). **Vary the screens: not every card should be a dashboard.** `python3 .../scripts/thumbs.py` draws the others (appointment calendar, route map, media library, invoice with reminders, ticket inbox with a draft reply, weekly summary email, one system diagram, IT checklist, branded phones); `whatsapp_chat()` in screens.py draws SalesBot's WhatsApp window. Use a dashboard only where it is the point (Field Operations Gantt, Ride Share). The home page Solutions you can sell cards use the same images. Card layout: header row with the title on the left and category tags top right (`.sol-cats`; from `categories=[...]` on the page dict, else the market), then the screenshot, then the summary (no tag row at the bottom; technology tags stay in data-tags for the filters). `python3 .../scripts/dash.py` regenerates `overview/gallery/`. Follow the dataviz skill for any new chart.
- Styles live in `theme/css/products.css` (sections marked "Agency home page and template pages"). Bump `?v=` in `theme/layouts/sitepage.html` (extracss) and `CSSV` in pages.py, and the `products.css?v=` link in index.html and costs.html, after CSS changes.
- Velocity renders these pages: never write `$` directly before a letter, or a `#` directive word (`#if`, `#set`, `#end`) in copy.
- The server caches `.xconf` files: changed titles need a server restart. New pages' xconf load fine.

## 7. Chat bot
The live bot isn't deployed yet. `theme/javascript/chat-popup.js` + `theme/css/chat-popup.css` are a **placeholder** popup on every page. Keep these hooks when the live code replaces it:
- `data-chat-open` opens the chat; add `data-prompt="..."` to send a question.
- `data-chat-prompts='[...]'` on one element sets that page's starter prompts.
- `data-bot-slot` (`#eme-chatbot` on the home page) is a reserved in-page spot for an embedded bot.
- The chat persona is **eChristopher B.** (name only, no subtitle). The avatar photo is `theme/images/echristopher.jpg` (set as `AVATAR` in chat-popup.js and as an `<img>` in each `.ag-bot-head`); the initials eCB show until the file exists.
- `window.emeChat.open/close/send`, and the `eme-chat:send` event.

## 8. SEO and AI search
Target high intent, low competition queries ("white label AI mobile app builder for agencies", "no code AI platform for consultants", "self hosted AI platform for small business operations", "alternative to Zapier for agencies"). Put proof, prices and differentiators (LGPL, self contained Java, Flutter web and mobile, Electronic Me) in plain HTML text and real tables. Each page gets JSON-LD (FAQPage, BreadcrumbList; ItemList on the index). Update `sitemap.xml` and `llms.txt` when pages are added.

## 9. Checklist before finishing
- eME spelled right everywhere; LGPL, never Apache.
- Java only as reliability; never framed as replacing staff.
- Every section reinforces simplicity, longevity and building by chatting, phrased as gains.
- No contrast formulas ("X, yet Y", "One X, every Y", "X, not Y") in headlines or copy.
- No text-only "How the day flows" style step sections; processes appear only as a Gantt chart or other visual.
- Verify on the running site (http://localhost:8080/) with headless Chrome screenshots at desktop and phone widths; use a fresh profile and a `?r=` query or Chrome serves stale pages.
- Flag claims the owner hasn't confirmed instead of inventing them.
