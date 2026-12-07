"""Generate solution recipe pages, problem pages and the searchable solutions index for the EME World site.
Run from webapp/site/emeworld:   python3 <skill>/scripts/pages.py

Each entry in PAGES becomes its own URL:
  kind 'template' -> vibe-coded/<slug>.html (+ .xconf)   a solution recipe: workflow, screens, integrations/skills/plugins and a build prompt
  kind 'problem'  -> fix-<slug>.html (+ .xconf)        a bottom-of-funnel "problem and alternative" page
ai-solutions-for-agencies.html lists them all, searchable and filterable by market, technology tag and type.
To add a page: add a dict to PAGES (and screens in screens.py if it has its own), then rerun.
Keep copy in plain English, spell the brand eME, license is LGPL. Never put a bare $ before a letter (Velocity)."""
import html, json, os, re

SITE = 'https://eme.world/'
CSSV = '48'  # must match the extracss ?v= in theme/layouts/sitepage.html (cache busting)
E = html.escape

MEETING = 'href="#open-schedule-meeting" data-url="./meetingschedule/meeting-form.html" data-updateurl="true" rel="nofollow"'

PAGES = [
  dict(kind='template', slug='field-service', order=2,
    title='Field Operations Dashboard', h1='A field service app your client\'s technicians will actually use',
    market='Field services', roles=['Technicians', 'Dispatchers', 'Office managers'],
    tags=['Mobile app', 'Dashboard', 'Electronic Me', 'Photos', 'Scheduling'],
    summary='Jobs for every technician, photo check in and a live crew schedule for the office.',
    lead='Sell HVAC, plumbing, electrical and repair companies one app for the whole day: technicians see their jobs and check in with a photo, the office watches the crew schedule live, and each person has an Electronic Me that writes up the paperwork.',
    keywords='field service app for agencies, AI field service management, technician mobile app no code, white label field service app',
    workflow=[('Job comes in', 'A customer calls, chats or books online. eME creates the job and suggests the right crew.'),
              ('Technician checks in', 'On site, the technician taps check in and adds photos and a voice note.'),
              ('e-Christopher writes it up', 'The visit report, parts used and next steps are filled in from the photos and notes.'),
              ('Office sees it live', 'The crew schedule shows who is on site, done or running late.'),
              ('Customer follow up', 'eME sends the summary, the invoice link and the next service reminder.')],
    pairs=[('CB', 'e-Christopher', 'Christopher, technician', 'Turns photos and voice notes into visit reports and orders parts that are running low.'),
           ('DK', 'e-Dana', 'Dana, dispatcher', 'Suggests who to send, warns about late jobs and texts customers new arrival times.'),
           ('PO', 'e-Pat', 'Pat, office manager', 'Chases unsigned quotes and unpaid invoices, and prepares the weekly crew report.')],
    phone='field-service-phone.svg', dash='field-service-dash.svg',
    prompts=['How would this work for an HVAC company?', 'Can technicians use it offline?', 'How is hosting billed?', 'Can it send invoices?'],
    faq=[('Do the technicians need training?', 'Very little. They see their jobs, tap check in and talk to their Electronic Me in plain language.'),
         ('Can my client change the job form?', 'Yes. Your client, or you, can change fields and steps by chatting with eME. Bigger changes can be a $1,500 Custom Sprint.'),
         ('Does it work on phones and computers?', 'Yes. It is one Flutter app that runs in the browser and on iPhone and Android.')],
    recipe=dict(integrations=['Website and WhatsApp chat', 'Calendar', 'Invoicing', 'Email and text messages'],
                skills=['Write visit reports from photos and voice notes', 'Suggest the right crew for each job', 'Chase unsigned quotes and unpaid invoices'],
                plugins=['Job board', 'Photo check in', 'Crew schedule dashboard', 'Parts list']),
    build_prompt='Build a field service app called Field Operations Dashboard for an HVAC company. Technicians see their jobs for the day on their phone and check in with photos and a voice note. Give the office a crew schedule dashboard that shows who is on site, done or running late. Give each technician an Electronic Me that writes the visit report from their photos and notes. Connect website and WhatsApp chat, the calendar and invoicing. After each visit, send the customer a summary, an invoice link and a reminder for the next service.',
    related=['logistics-dispatch', 'fix-broken-automations', 'fix-white-label-mobile-app']),

  dict(kind='template', slug='clinic-front-desk', order=3,
    title='Front Desk Assistant', h1='A front desk assistant that cuts no shows for clinics',
    market='Clinics', roles=['Receptionists', 'Practice managers'],
    tags=['Mobile app', 'Dashboard', 'Chat bot', 'Electronic Me', 'Reminders', 'Scheduling'],
    summary='Reminders, check in and fewer no shows, with a dashboard for the manager.',
    lead='Sell dental offices, physiotherapy and family clinics a front desk that sends every reminder on time. Patients confirm or move visits in a chat, the receptionist sees who is arriving next, and the manager sees no shows and wait times at a glance.',
    keywords='clinic front desk AI assistant, appointment reminder app for clinics, reduce no shows AI, AI receptionist for agencies',
    workflow=[('Reminder goes out', 'The day before, eME sends each patient a reminder they can answer in a chat.'),
              ('Patient confirms or moves', 'Patients confirm, ask a question or pick a new time in a few taps.'),
              ('Forms before arrival', 'New patients fill in their forms on their phone before they arrive.'),
              ('Check in at the desk', 'The receptionist sees who is arriving next and checks them in with one tap.'),
              ('Manager sees the day', 'The dashboard shows visits, no shows and average wait.')],
    pairs=[('SL', 'e-Sara', 'Sara, reception', 'Sends reminders, answers common questions and fills gaps from the waiting list.'),
           ('JM', 'e-Jordan', 'Jordan, practice manager', 'Tracks no shows and wait times, and prepares the monthly report.')],
    phone='clinic-front-desk-phone.svg', dash='clinic-front-desk-dash.svg', thumb='clinic-front-desk-thumb.svg',
    prompts=['How does it reduce no shows?', 'Can patients reschedule in the chat?', 'Where is patient data stored?', 'How is hosting billed?'],
    faq=[('Where is the clinic\'s data kept?', 'In the clinic\'s own isolated eME server. Confirm any local health privacy rules with your client.'),
         ('Can patients use WhatsApp or the website?', 'Yes. The same eME chat can answer on the clinic website and in messaging apps.'),
         ('How does it help the receptionist?', 'e-Sara handles routine reminders and questions so Sara can focus on patients at the desk.')],
    recipe=dict(integrations=['Website and WhatsApp chat', 'Calendar', 'Email and text messages'],
                skills=['Send reminders and answer common questions', 'Fill open slots from the waiting list', 'Prepare the monthly no show report'],
                plugins=['Patient forms', 'Arrivals list and check in', 'Front desk dashboard']),
    build_prompt='Build a front desk assistant called Front Desk Assistant for a dental clinic. The day before each visit, send patients a reminder they can answer in a chat to confirm, ask a question or pick a new time. Let new patients fill in their forms on their phone before they arrive. Show the receptionist who is arriving next with one tap check in. Give the manager a dashboard with visits, no shows and average wait. Give the receptionist an Electronic Me that handles reminders and fills open slots from the waiting list.',
    related=['field-service', 'fix-it-security-review', 'fix-broken-automations']),

  dict(kind='template', slug='logistics-dispatch', order=4,
    title='Dispatch and Proof of Delivery', h1='Dispatch and proof of delivery on every driver\'s phone',
    market='Logistics', roles=['Drivers', 'Dispatchers', 'Customer service'],
    tags=['Mobile app', 'Dashboard', 'Electronic Me', 'Photos', 'Maps'],
    summary='Routes, stops and delivery photos on the driver\'s phone, with a live route board.',
    lead='Sell couriers, distributors and local delivery companies a dispatch app with proof of delivery built in. Drivers see their next stops and take a photo at each drop, dispatch watches every route live, and customer requests go straight to the right driver.',
    keywords='proof of delivery app for agencies, delivery dispatch app no code, AI logistics dashboard, white label driver app',
    workflow=[('Routes are planned', 'Orders become stops, grouped into routes for each driver.'),
              ('Driver starts the route', 'The phone shows the next stops, notes and delivery windows.'),
              ('Proof at each stop', 'The driver takes a photo or gets a signature. The customer is told right away.'),
              ('Requests reach the driver', 'When a customer asks for a new window, e-Mike updates the stop and tells the driver.'),
              ('Dispatch sees every route', 'The route board shows done, on the road, running late and planned.')],
    pairs=[('MR', 'e-Mike', 'Mike, driver', 'Keeps stops in order, records proof of delivery and passes on customer requests.'),
           ('AL', 'e-Alex', 'Alex, dispatcher', 'Flags late routes, suggests who can take an extra stop and updates customers.')],
    phone='logistics-dispatch-phone.svg', dash='../gallery/deliveries.svg', thumb='logistics-dispatch-thumb.svg',
    prompts=['How do drivers record proof of delivery?', 'Can customers change their delivery window?', 'How many drivers can it handle?', 'How is hosting billed?'],
    faq=[('What devices does it need?', 'Drivers use the phones they already have, and the office uses a browser.'),
         ('Can customers track their delivery?', 'eME can tell customers when their delivery is on the way and when it arrives, in a chat or message.'),
         ('Can it connect to my client\'s order system?', 'Often, yes. Connections to other systems are a typical Custom Sprint.')],
    recipe=dict(integrations=['Website and WhatsApp chat', 'Maps', 'Email and text messages'],
                skills=['Keep stops in order and pass on customer requests', 'Flag late routes and suggest who can help', 'Tell customers when their delivery is on the way'],
                plugins=['Route planner', 'Driver stop list', 'Proof of delivery photos and signatures', 'Live route board']),
    build_prompt='Build a dispatch app called Dispatch and Proof of Delivery for a local courier. Turn orders into stops and group them into routes for each driver. Drivers see their next stops, notes and delivery windows on their phone, and take a photo or signature at each drop. Tell the customer as soon as their delivery arrives. Give dispatch a live route board that shows done, on the road, running late and planned. Give each driver an Electronic Me that updates stops when a customer asks for a new delivery window.',
    related=['field-service', 'fix-white-label-mobile-app', 'fix-broken-automations']),

  dict(kind='template', slug='salesbot', order=1,
    title='SalesBot', categories=['Small business', 'Sales'], h1='A sales chat that answers, books and takes orders on your client\'s website',
    market='Small business', roles=['Owners', 'Sales staff', 'Support staff'],
    tags=['Chat bot', 'Dashboard', 'Electronic Me', 'Orders', 'Scheduling'],
    summary='Website and WhatsApp chat that answers questions, books meetings and takes orders, with follow up for the team.',
    lead='Sell shops, studios and service businesses a sales chat for their website and WhatsApp. Customers ask, book and order at any hour, answers come from the business\'s own information, and anything that needs a person lands with the right employee to follow up.',
    keywords='eME Salesbot, AI sales chat bot for small business websites, website chat that takes orders, AI booking chat for agencies, WhatsApp sales bot no code',
    workflow=[('Customer opens the chat', 'On the website or in WhatsApp, the customer asks about prices, products or availability.'),
              ('eME answers from the business', 'Answers come from the business\'s own product menu, prices and policies.'),
              ('Book or order', 'The customer books a meeting or orders from the product menu in the same chat.'),
              ('Harder questions become tickets', 'Anything that needs a person becomes a ticket for the right employee.'),
              ('The team follows up', 'Staff see every chat, booking and order in one app, each with their own Electronic Me.')],
    pairs=[('MR', 'e-Mike', 'Mike, sales', 'Drafts orders from the chat, confirms bookings and follows up on quotes.'),
           ('CB', 'e-Christopher', 'Christopher, support', 'Answers routine questions and hands over tickets with the full conversation.')],
    phone='salesbot-phone.svg', dash='salesbot-dash.svg', thumb='salesbot-whatsapp.svg',
    prompts=['What can customers do in the chat?', 'Can it take orders from a product menu?', 'Does it work in WhatsApp?', 'How is hosting billed?'],
    faq=[('What can customers do in the chat?', 'Ask sales questions, get support, book a meeting and order from the product menu, at any hour.'),
         ('Where do the answers come from?', 'From the business\'s own information: products, prices, opening hours and policies, which the team can update by chatting.'),
         ('What happens to questions the chat cannot answer?', 'They become tickets for the right person, with the whole conversation attached, so the team stays in charge.'),
         ('What does the team use to follow up?', 'eME Small Business, the app where employees see every chat, ticket, booking and order, with goals and bookkeeping in the same place.')],
    recipe=dict(integrations=['Website chat pop up', 'WhatsApp', 'Calendar', 'Email and text messages'],
                skills=['Answer questions from the business\'s own information', 'Take orders from the product menu', 'Book meetings with the right person', 'Turn harder questions into tickets'],
                plugins=['Product menu', 'Live chats inbox', 'Bookings', 'Tickets']),
    build_prompt='Build a sales chat called SalesBot for a small coffee roaster. Put a chat pop up on the website and connect WhatsApp. Answer questions about products, prices and delivery from the business\'s own product menu and policies. Let customers book a time with the owner and order from the product menu in the chat. Turn questions the chat cannot answer into tickets for the right employee. Give the team a live chats inbox that shows each chat, who it went to and what eME did, and give each employee an Electronic Me that follows up on orders and bookings.',
    related=['finance-manager', 'knowledge-media-database', 'fix-broken-automations']),

  dict(kind='template', slug='knowledge-media-database', order=5,
    title='Knowledge and Media Database', h1='A knowledge and media library your client\'s team can search by asking',
    market='Media and institutions', roles=['Marketing teams', 'Archivists', 'Staff across the organization'],
    tags=['Dashboard', 'Electronic Me', 'Search', 'Photos', 'Documents'],
    summary='Photos, videos and documents in one library, tagged by eME and found by asking a question.',
    lead='Sell marketing teams, universities and media organizations one library for their photos, videos and documents. eME tags every file as it arrives, staff find what they need by asking in plain words, and approved files are ready to share.',
    keywords='AI digital asset management for agencies, searchable media library with AI, knowledge base app no code, AI document search for organizations',
    workflow=[('Files come in', 'Staff upload photos, videos and documents, or eME collects them from shared folders and email.'),
              ('eME tags them', 'Each file gets a description, keywords and the people, places and products in it.'),
              ('Ask to find', 'Staff ask in plain words, like "photos of the spring open house", and get the right files.'),
              ('Review and approve', 'Editors approve files for use, with notes on rights and where they may appear.'),
              ('Share anywhere', 'Approved files go to the website, social posts and partners as links.')],
    pairs=[('SL', 'e-Sara', 'Sara, marketing', 'Finds the right photos for each campaign and prepares share links.'),
           ('JM', 'e-Jordan', 'Jordan, archivist', 'Checks new files for missing rights notes and keeps collections tidy.')],
    phone='knowledge-media-database-phone.svg', dash='knowledge-media-database-dash.svg', thumb='knowledge-media-database-thumb.svg',
    prompts=['How does eME tag files?', 'Can staff search by asking a question?', 'Where are the files stored?', 'How is hosting billed?'],
    faq=[('What kinds of files can it hold?', 'Photos, videos, audio and documents, with descriptions and keywords for each one.'),
         ('How do staff find things?', 'By asking in plain words, or by filtering on tags, collections and dates.'),
         ('Where are the files kept?', 'On your client\'s own eME server, so the library and its AI stay with the organization.')],
    recipe=dict(integrations=['Shared folders', 'Email', 'Website', 'Social media'],
                skills=['Describe and tag every new file', 'Find files from a plain language question', 'Check files for missing rights notes'],
                plugins=['Media library', 'Collections', 'Approval queue', 'Share links']),
    build_prompt='Build a knowledge and media library called Knowledge and Media Database for a university marketing team. Collect photos, videos and documents from uploads, shared folders and email. Have eME describe and tag each file with keywords and the people, places and events in it. Let staff find files by asking in plain words. Add an approval queue where editors approve files for use with notes on rights. Let approved files be shared as links to the website and partners. Give each staff member an Electronic Me that finds files for their projects.',
    related=['salesbot', 'finance-manager', 'fix-it-security-review']),

  dict(kind='template', slug='finance-manager', order=6,
    title='Finance Manager', categories=['Small business', 'Nonprofits'], h1='A finance manager that keeps invoices, payments and cash flow up to date',
    market='Small business', roles=['Owners', 'Bookkeepers', 'Office managers'],
    tags=['Dashboard', 'Electronic Me', 'Invoices', 'Reminders', 'Mobile app'],
    summary='Invoices, payment reminders and a cash flow dashboard, with an Electronic Me for the bookkeeper.',
    lead='Sell small businesses and nonprofits a finance manager they check every morning. Invoices go out on time, customers get friendly payment reminders, receipts are filed from a photo, and the owner sees cash coming in and going out at a glance.',
    keywords='AI finance manager for small business, invoice and payment reminder app, AI bookkeeping assistant for agencies, cash flow dashboard no code',
    workflow=[('Work is done', 'A finished job, order or subscription creates an invoice ready to send.'),
              ('Invoice goes out', 'eME sends the invoice with a payment link by email or message.'),
              ('Friendly reminders', 'When a payment is due, e-Sara sends a polite reminder and answers questions about the bill.'),
              ('Receipts from a photo', 'Staff snap a receipt on their phone and eME files the expense.'),
              ('Owner sees cash flow', 'The dashboard shows money in, money out and who still owes what.')],
    pairs=[('SL', 'e-Sara', 'Sara, bookkeeper', 'Sends invoices and reminders, matches payments and files receipts.'),
           ('PO', 'e-Pat', 'Pat, owner', 'Prepares a weekly cash summary and flags large or unusual expenses.')],
    phone='finance-manager-phone.svg', dash='finance-manager-dash.svg', thumb='finance-manager-thumb.svg',
    prompts=['How do payment reminders work?', 'Can staff file receipts from their phone?', 'Can it connect to my client\'s accounting software?', 'How is hosting billed?'],
    faq=[('Does it replace the accounting software?', 'It works alongside it. Connections to accounting software are a typical Custom Sprint.'),
         ('How are reminders worded?', 'Politely, in the business\'s own voice. Your client can change the wording by chatting.'),
         ('Who can see the numbers?', 'Only the people your client chooses. Each person sees what their role needs.')],
    recipe=dict(integrations=['Email and text messages', 'Payment links', 'Accounting software', 'Bank exports'],
                skills=['Send invoices and polite payment reminders', 'File expenses from receipt photos', 'Prepare the weekly cash summary'],
                plugins=['Invoices', 'Expenses and receipts', 'Cash flow dashboard']),
    build_prompt='Build a finance app called Finance Manager for a small landscaping company. Create an invoice when a job is marked done and send it by email with a payment link. When an invoice is due, send a polite reminder and answer questions about the bill. Let staff file expenses by taking a photo of the receipt on their phone. Give the owner a cash flow dashboard with money in, money out and who still owes what. Give the bookkeeper an Electronic Me that matches payments to invoices and prepares a weekly cash summary.',
    related=['salesbot', 'knowledge-media-database', 'field-service']),

  dict(kind='template', slug='help-desk-tickets', order=7,
    title='Help Desk Tickets', h1='A help desk where every ticket gets a fast first reply',
    market='Customer support', roles=['Support agents', 'Support managers', 'IT teams'],
    tags=['Dashboard', 'Chat bot', 'Electronic Me', 'Tickets'],
    summary='Tickets from chat, email and phone in one queue, with first replies from eME and a live dashboard.',
    lead='Sell support teams and IT departments one help desk for every channel. eME gives each ticket a fast first reply, sorts it by category and priority, and hands it to the right agent, while the manager sees what is open and when it comes in.',
    keywords='AI help desk for agencies, trouble ticket dashboard, AI first reply support desk, help desk app no code',
    workflow=[('Ticket comes in', 'From the chat, email or a phone note, every request becomes a ticket.'),
              ('eME replies first', 'Common questions get an answer right away. Others get a friendly first reply.'),
              ('Sorted and assigned', 'eME sets the category and priority and assigns the right agent.'),
              ('Agent solves it', 'The agent sees the whole conversation and suggested answers.'),
              ('Manager sees the queue', 'The dashboard shows open tickets, first reply time and busy hours.')],
    pairs=[('CB', 'e-Christopher', 'Christopher, support agent', 'Drafts replies, gathers account details and reminds customers to confirm a fix.'),
           ('JM', 'e-Jordan', 'Jordan, support manager', 'Watches high priority tickets and prepares the weekly support report.')],
    phone='help-desk-tickets-phone.svg', dash='../gallery/tickets.svg', thumb='help-desk-tickets-thumb.svg',
    prompts=['How does eME reply first?', 'Can tickets come from email and chat?', 'How are tickets assigned?', 'How is hosting billed?'],
    faq=[('Which channels can create tickets?', 'Website chat, WhatsApp, email and notes from phone calls.'),
         ('Can it answer common questions itself?', 'Yes, from the team\'s own help articles. Anything else goes to an agent.'),
         ('Can my client set their own categories?', 'Yes. Categories, priorities and rules can be changed by chatting with eME.')],
    recipe=dict(integrations=['Website and WhatsApp chat', 'Email', 'Help articles'],
                skills=['Reply first to every ticket', 'Set category and priority', 'Draft answers from help articles'],
                plugins=['Ticket queue', 'Help desk dashboard', 'Help article library']),
    build_prompt='Build a help desk called Help Desk Tickets for a software company. Turn website chat, WhatsApp and email requests into tickets. Answer common questions from the help articles and send a friendly first reply to the rest. Set each ticket\'s category and priority and assign the right agent. Give the manager a dashboard with open tickets by category, tickets by hour and first reply time. Give each agent an Electronic Me that drafts replies and reminds customers to confirm a fix.',
    related=['salesbot', 'knowledge-media-database', 'fix-broken-automations']),

  dict(kind='template', slug='ride-share-operations', order=8,
    title='Ride Share Operations', h1='A live operations board for ride and transport services',
    market='Transport', roles=['Operations managers', 'Driver support', 'Dispatchers'],
    tags=['Dashboard', 'Electronic Me', 'Maps', 'Scheduling'],
    summary='Ride demand, drivers online and pickup times by area, live for the operations team.',
    lead='Sell shuttle services, taxi companies and community transport a live operations board. The team sees ride requests by hour, how many drivers are online and pickup wait by area, and eME tells drivers where they are needed next.',
    keywords='ride share operations dashboard, transport dispatch dashboard for agencies, AI driver operations app, shuttle service app no code',
    workflow=[('Rides are requested', 'Riders book in the app, by chat or by phone.'),
              ('Drivers are matched', 'eME matches each ride to a nearby driver.'),
              ('Busy areas are flagged', 'When waits grow in an area, eME suggests where drivers should head.'),
              ('Drivers get updates', 'Drivers hear about busy areas and schedule changes from their Electronic Me.'),
              ('Operations sees it live', 'The board shows requests, drivers online and pickup wait by area.')],
    pairs=[('MR', 'e-Mike', 'Mike, driver', 'Suggests where to head next and keeps the day\'s earnings summary.'),
           ('AL', 'e-Alex', 'Alex, operations', 'Flags long waits by area and prepares the weekly service report.')],
    phone='ride-share-operations-phone.svg', dash='../gallery/rideshare.svg',
    prompts=['How does it show busy areas?', 'Can riders book by chat?', 'How many drivers can it handle?', 'How is hosting billed?'],
    faq=[('Can riders book in a chat?', 'Yes. The same eME chat can take bookings on the website and in messaging apps.'),
         ('Does it work for shuttles and community transport?', 'Yes. Routes, stops and ride types can be set up by chatting with eME.'),
         ('Can it connect to the existing booking system?', 'Often, yes. Connections to other systems are a typical Custom Sprint.')],
    recipe=dict(integrations=['Website and WhatsApp chat', 'Maps', 'Email and text messages'],
                skills=['Match rides to nearby drivers', 'Flag areas with long waits', 'Prepare the weekly service report'],
                plugins=['Ride requests', 'Driver board', 'Operations dashboard']),
    build_prompt='Build an operations board called Ride Share Operations for a shuttle service. Take ride requests from the app, chat and phone, and match each to a nearby driver. Show the operations team ride requests by hour and type, drivers online and pickup wait by area. When waits grow in an area, suggest where drivers should head. Give each driver an Electronic Me that shares busy areas and schedule changes.',
    related=['logistics-dispatch', 'field-service', 'fix-white-label-mobile-app']),

  dict(kind='template', slug='product-sales-dashboard', order=9,
    title='Product Sales Dashboard', h1='A sales dashboard that shows revenue, orders and best sellers every morning',
    market='Retail and ecommerce', roles=['Owners', 'Sales managers', 'Marketing'],
    tags=['Dashboard', 'Electronic Me', 'Orders', 'Reports'],
    summary='Revenue by month, orders and best sellers in one dashboard, with a weekly summary from eME.',
    lead='Sell shops, online stores and distributors a sales dashboard they open every morning. Revenue, orders and average order value are always up to date, best sellers stand out, and eME writes a short weekly summary of what changed.',
    keywords='product sales dashboard for small business, AI sales reporting for agencies, ecommerce dashboard no code, revenue dashboard app',
    workflow=[('Orders come in', 'From the online store, the shop counter and the sales chat.'),
              ('eME keeps the numbers', 'Revenue, orders and average order value update through the day.'),
              ('Best sellers stand out', 'The dashboard shows each product\'s share and how it is trending.'),
              ('Weekly summary', 'eME writes a short summary of what changed and why.'),
              ('Team acts on it', 'Marketing and purchasing see what to promote and what to restock.')],
    pairs=[('PO', 'e-Pat', 'Pat, owner', 'Writes the weekly sales summary and flags products that are slowing down.'),
           ('SL', 'e-Sara', 'Sara, marketing', 'Suggests which products to promote and prepares campaign numbers.')],
    phone='product-sales-dashboard-phone.svg', dash='../gallery/sales.svg', thumb='product-sales-dashboard-thumb.svg',
    prompts=['Which sales channels can it combine?', 'What does the weekly summary say?', 'Can it show stock levels too?', 'How is hosting billed?'],
    faq=[('Where do the numbers come from?', 'From your client\'s store, point of sale and sales chat. Connections to other systems are a typical Custom Sprint.'),
         ('Can it show other measures?', 'Yes. Your client can add charts and measures by chatting with eME.'),
         ('Who writes the weekly summary?', 'eME writes it in plain words, and the owner can ask follow up questions in the chat.')],
    recipe=dict(integrations=['Online store', 'Point of sale', 'Sales chat', 'Email'],
                skills=['Keep sales numbers up to date', 'Write the weekly sales summary', 'Flag products that are slowing down'],
                plugins=['Sales dashboard', 'Product list', 'Weekly report']),
    build_prompt='Build a sales dashboard called Product Sales Dashboard for a home goods store. Combine orders from the online store, the shop counter and the sales chat. Show revenue by month, orders, average order value and each product\'s share of sales. Every Monday, have eME write a short summary of what changed and email it to the owner. Give the owner and marketing lead an Electronic Me that flags slowing products and suggests what to promote.',
    related=['salesbot', 'finance-manager', 'fix-broken-automations']),

  dict(kind='problem', slug='broken-automations', order=10,
    title='Automations that keep running', h1='Client automations that keep running, in one system',
    market='All markets', roles=['AI consultants', 'Automation agencies'],
    tags=['Reliability', 'No code', 'Dashboard', 'Chat bot'],
    summary='Bring every client workflow into one self contained system that runs smoothly for years.',
    lead='Give your clients automations they can count on. eME brings the chat, app, dashboard and AI together in one self contained system, so workflows run smoothly and you spend your time on new clients.',
    keywords='alternative to Zapier for agencies, automations keep breaking, reliable AI automation platform, replace Make scenarios client',
    why=['One login, one price and one place for each client.',
         'Workflows that run reliably on enterprise Java.',
         'Changes made by chatting, in plain English.',
         'More of your week for selling and serving clients.'],
    workflow=[('Move the workflow into eME', 'Describe the process in plain English. eME sets up the forms, steps and dashboard.'),
              ('Everything on one server', 'Chat, app, dashboard and AI all live on the client\'s own eME server.'),
              ('Change it by chatting', 'When the client\'s process changes, tell eME what to change.'),
              ('Engineers for anything unique', 'Anything special becomes a $1,500 Custom Sprint, and we maintain it.')],
    compare=[('How it fits together', 'Connections between many tools', 'One self contained system'),
             ('Who looks after it', 'You', 'Automatic maintenance and our engineers'),
             ('Monthly tool costs', 'Several subscriptions per client', '$149 per client, flat'),
             ('Built on', 'Scripts and connectors', 'Enterprise Java')],
    phone='help-desk-tickets-phone.svg', dash='../gallery/tickets.svg', thumb='broken-automations-thumb.svg',
    prompts=['Can eME replace my Zapier workflows?', 'How do I move a client over?', 'How is my client\'s system maintained?', 'How much does it cost per client?'],
    faq=[('Is eME a Zapier or Make alternative?', 'For client operations, yes. eME runs the chat, app, dashboard and AI together in one system, which keeps things simple and dependable.'),
         ('How do I move a client over?', 'Start with the workflow that matters most. Describe it to eME, or let our engineers move it in a Custom Sprint.'),
         ('Can eME still connect to other tools?', 'Yes, when a client needs it. The core of the work stays safely inside eME.')],
    related=['fix-it-security-review', 'field-service', 'logistics-dispatch']),

  dict(kind='problem', slug='it-security-review', order=11,
    title='Pass your client\'s IT review with confidence', h1='Pass your client\'s IT security review with confidence',
    market='All markets', roles=['AI consultants', 'Client IT departments'],
    tags=['Security', 'Enterprise Java', 'Open source', 'Self hosted'],
    summary='Clear, simple answers for IT about data, vendors and longevity, from one isolated, open source system.',
    lead='When IT asks where the data goes, which vendors are involved and how long the system will last, eME gives you simple answers: one isolated system the client owns, on enterprise Java, open source under the LGPL.',
    keywords='AI tool IT security review, self hosted AI for enterprise IT approval, open source AI platform LGPL, Java AI platform security',
    why=['Client data stays in one place the client owns.',
         'One vendor and one security review.',
         'Open code IT can read for themselves.',
         'A proven Java foundation IT already knows.'],
    workflow=[('One isolated environment', 'Each client gets its own self contained eME server. Their data stays there.'),
              ('Our own AI models', 'eME runs its own AI models, so the client\'s data stays with the client.'),
              ('Enterprise Java', 'The same proven foundation that banks, universities and institutions already run.'),
              ('Open source, LGPL', 'IT can read the code, and no company can take it over and close it.')],
    compare=[('Where client data goes', 'Several outside AI and automation services', 'The client\'s own isolated eME server'),
             ('Vendors to review', 'One per tool in the chain', 'One'),
             ('Can IT read the code?', 'Varies by vendor', 'Yes, open source under the LGPL'),
             ('Foundation', 'Scripts and connectors', 'Enterprise Java')],
    dash='../gallery/receivables.svg', thumb='it-security-review-thumb.svg',
    prompts=['What do I tell IT about where data is stored?', 'Which AI models does eME use?', 'What does LGPL mean for my client?', 'Can eME run on the client\'s own servers?'],
    faq=[('Where is client data stored?', 'In the client\'s own isolated eME server, together with the AI that works on it.'),
         ('What does the LGPL license mean?', 'The code is open and stays open. Your client can inspect it, and no company can take eME over and close it.'),
         ('Who has trusted this foundation?', 'eME is built by the team behind eME Servers for the United Nations, CBC and Yale University.')],
    related=['fix-broken-automations', 'clinic-front-desk', 'fix-white-label-mobile-app']),

  dict(kind='problem', slug='white-label-mobile-app', order=12,
    title='A branded app for every client', h1='Your own branded app for every client',
    market='All markets', roles=['AI consultants', 'Automation agencies'],
    tags=['Mobile app', 'White label', 'No code', 'Flutter'],
    summary='Give each client their own branded app for web and phones, with custom work at $1,500 a sprint.',
    lead='Clients love having their own app. With eME, each client gets a branded app that runs in the browser and on phones, and custom work is a $1,500 sprint.',
    keywords='white label AI mobile app builder for agencies, no code mobile app for clients, Flutter app builder agency, branded AI app for small business',
    why=['Custom work at about 5% of a typical $30,000 app.',
         'One app for the browser, iPhone and Android.',
         'Your agency\'s brand on every client app.',
         'Long term care by our engineers.'],
    workflow=[('Start from a template', 'Pick the closest template and your client\'s brand colors and logo.'),
              ('Tailor it by chatting', 'Change screens, forms and steps by telling eME what you need.'),
              ('Web and mobile together', 'One Flutter app runs in the browser and on iPhone and Android.'),
              ('Custom Sprint for the rest', 'Anything unique is built by our engineers for $1,500, and maintained.')],
    compare=[('Typical cost', '$30,000 or more', '$1,500 Custom Sprint'),
             ('Web and phones', 'Often two separate apps', 'One Flutter app for both'),
             ('Your client\'s brand', 'Depends on the builder', 'Their logo and colors on every screen'),
             ('Ownership', 'Licensed from the builder', 'Open source under the LGPL, yours for good')],
    phone='product-sales-dashboard-phone.svg', dash='../gallery/sales.svg', thumb='white-label-mobile-app-thumb.svg',
    prompts=['Can I put my client\'s logo on the app?', 'Does it go in the app stores?', 'How long does a Custom Sprint take?', 'How is hosting billed?'],
    faq=[('Is it really one app for web and phones?', 'Yes. eME apps are built with Flutter, so the same app runs in a browser and on iPhone and Android.'),
         ('What does a typical app cost elsewhere?', 'Custom mobile apps typically cost $30,000 or more to build. That is a broad industry estimate and quotes vary.')],
    related=['field-service', 'clinic-front-desk', 'fix-broken-automations']),
]

FOLDER = 'vibe-coded'  # solution recipes live in /vibe-coded/<slug>.html; problem pages stay flat (fix-<slug>.html)
os.makedirs(FOLDER, exist_ok=True)


def up(body):
    """Point a page's ./ links one folder up, for pages written inside FOLDER."""
    return re.sub(r'(href|src|data-url)="\./', r'\1="../', body)


BY = {}
for p in PAGES:
    p['file'] = (FOLDER + '/' if p['kind'] == 'template' else 'fix-') + p['slug'] + '.html'
    BY[p['slug']] = p
    BY[('fix-' if p['kind'] == 'problem' else '') + p['slug']] = p


def xconf(name, title, desc, keywords, navkey='solutions'):
    base = '\n  <property name="sitebase">..</property>' if '/' in name else ''
    open(name.replace('.html', '.xconf'), 'w').write(f'''<?xml version="1.0" encoding="UTF-8"?>

<page>
  <layout>/${{applicationid}}/theme/layouts/sitepage.html</layout>
  <inner-layout />
  <property name="pagetitle">{E(title)}</property>
  <property name="metadescription">{E(desc)}</property>
  <property name="keywords">{E(keywords)}</property>
  <property name="canonical">{SITE}{name}</property>
  <property name="navkey">{navkey}</property>
  <property name="extracss">products.css</property>{base}
</page>
''')


def card(p, extra=''):
    tag = p['market'] if p['kind'] == 'template' else 'Agency win'
    return (f'<li{extra}><a href="./{p["file"]}"><span class="tag">{E(tag)}</span>'
            f'<strong>{E(p["title"])}</strong><span>{E(p["summary"])}</span></a></li>')


def try_section(p):
    prompts = json.dumps(p['prompts'])
    btns = ''.join(f'<li><button type="button" data-chat-open data-prompt="{E(q)}">{E(q)}</button></li>' for q in p['prompts'])
    return f'''
  <section class="band" id="try" aria-labelledby="try-h">
    <div class="wrap">
      <div class="ag-try" data-chat-prompts='{E(prompts, quote=False)}'>
        <div>
          <span class="eyebrow">Try it</span>
          <h2 id="try-h">{"Ask eME about " + E(p["title"]) if p["kind"] == "template" else "Ask eME how this works for your clients"}</h2>
          <p class="lead">Our sales bot runs on eME itself. Ask it how this would work for your clients.</p>
          <ul class="ag-prompts" aria-label="Starter questions">{btns}</ul>
        </div>
        <div class="ag-bot-slot" data-bot-slot>
          <div class="ag-bot-head"><b aria-hidden="true">eCB<img src="./theme/images/echristopher.jpg" alt="" onerror="this.remove()"></b><div><strong>eChristopher B.</strong></div></div>
          <div class="ag-bot-body"><p>Hi, I'm eChristopher, Christopher B.'s Electronic Me. Ask me how this would work for one of your clients.</p></div>
          <a class="btn ag-bot-open" href="/site/app" data-chat-open>Start a chat</a>
        </div>
      </div>
    </div>
  </section>'''


def screens_section(p):
    dash = p['dash']; phone = p.get('phone')
    dash_src = f'./overview/solutions/{dash}?v=2' if not dash.startswith('..') else f'./overview/{dash[3:]}?v=4'
    alt = f'{p["title"]} in a web browser. Sample data.' if p['title'].endswith('Dashboard') else f'{p["title"]} dashboard in a web browser. Sample data.'
    phone_html = (f'<div class="dev-phone"><img src="./overview/solutions/{phone}?v=2" width="360" height="720" loading="lazy" '
                  f'alt="{E(p["title"])} on a phone. Sample data."></div>') if phone else ''
    pair_cls = 'dev-pair' if phone else ''
    return f'''
  <section class="band tint" id="screens" aria-labelledby="screens-h">
    <div class="wrap">
      <span class="eyebrow">Screens</span>
      <h2 id="screens-h">What your client sees</h2>
      <figure class="{pair_cls} sol-shot">
        <a class="dev-browser pro-zoom" href="{dash_src}" aria-label="View larger: {E(alt)}"><img src="{dash_src}" width="640" height="400" loading="lazy" alt="{E(alt)}"></a>
        {phone_html}
      </figure>
      <p class="dev-cap">One Flutter app: the office uses it in the browser, staff use it on their phones. Sample data. Select the dashboard to view it larger.</p>
    </div>
  </section>'''


COPY_JS = """<script>
document.addEventListener('click', function (e) {
  var b = e.target.closest && e.target.closest('[data-copy]');
  if (!b) return;
  var text = document.getElementById(b.getAttribute('data-copy')).innerText;
  navigator.clipboard.writeText(text).then(function () {
    b.textContent = 'Copied';
    setTimeout(function () { b.textContent = 'Copy prompt'; }, 1600);
  });
});
</script>"""


def recipe_section(p):
    r = p['recipe']
    col = lambda h, items: f'<div><h3>{h}</h3><ul>' + ''.join(f'<li>{E(i)}</li>' for i in items) + '</ul></div>'
    return f'''
  <section class="band" id="recipe" aria-labelledby="recipe-h">
    <div class="wrap">
      <span class="eyebrow">The recipe</span>
      <h2 id="recipe-h">What goes into {E(p["title"])}</h2>
      <p class="lead narrow">Every eME solution is a recipe: a set of integrations, skills and plugins configured to work together. Build it with the prompt below, then keep changing it by chatting.</p>
      <div class="sol-recipe">
        {col('Integrations', r['integrations'])}
        {col('Skills', r['skills'])}
        {col('Plugins', r['plugins'])}
      </div>
      <div class="sol-prompt">
        <div class="sol-prompt-head"><strong>Build it with one prompt</strong><span>Paste it into eME, and change the business details for your client.</span></div>
        <p id="build-prompt">{E(p["build_prompt"])}</p>
        <div class="sb-actions">
          <button type="button" class="btn" data-chat-open data-prompt="{E(p["build_prompt"])}">Build it with eME</button>
          <button type="button" class="btn ghost" data-copy="build-prompt">Copy prompt</button>
        </div>
      </div>
    </div>
  </section>
{COPY_JS}'''


def faq_html(p):
    return ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in p['faq'])


def page(p):
    is_t = p['kind'] == 'template'
    crumb_label = p['market'] if is_t else 'Agency wins'
    chips = ''.join(f'<li>{E(t)}</li>' for t in p['tags'])
    steps = ''.join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in p['workflow'])
    related = ''.join(card(BY[r]) for r in p['related'])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Solutions", "item": SITE + 'ai-solutions-for-agencies.html'},
            {"@type": "ListItem", "position": 3, "name": p['title'], "item": SITE + p['file']}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}]}
    hero_art = (f'<div class="dev-phone"><img src="./overview/solutions/{p["phone"]}?v=2" width="360" height="720" '
                f'alt="{E(p["title"])} mobile app. Sample data."></div>') if is_t else ''
    hero_cls = 'sb-hero sol-hero' if is_t else 'sb-hero sol-hero sol-noart'
    if is_t:
        pairs = ''.join(f'<li><div class="ag-who"><span>{a}</span><i>with</i><span>{E(b)}</span></div><p><strong>{E(c)}.</strong> {E(d)}</p></li>' for a, b, c, d in p['pairs'])
        middle = f'''
  <section class="band" id="workflow" aria-labelledby="wf-h">
    <div class="wrap">
      <span class="eyebrow">The workflow</span>
      <h2 id="wf-h">How the day flows</h2>
      <ol class="sb-steps five">{steps}</ol>
    </div>
  </section>
{screens_section(p)}
{recipe_section(p)}
  <section class="band tint" id="people" aria-labelledby="people-h">
    <div class="wrap">
      <span class="eyebrow">Electronic Me</span>
      <h2 id="people-h">Who gets an Electronic Me</h2>
      <p class="lead narrow">Every role keeps doing the work that needs a person. Their eME takes the routine part.</p>
      <ul class="ag-pairs">{pairs}</ul>
    </div>
  </section>'''
    else:
        why = ''.join(f'<li>{E(w)}</li>' for w in p['why'])
        rows = ''.join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td><td class="hl yes">{E(c)}</td></tr>' for a, b, c in p['compare'])
        middle = f'''
  <section class="band" id="why" aria-labelledby="why-h">
    <div class="wrap">
      <span class="eyebrow">What you get</span>
      <h2 id="why-h">What you and your client gain</h2>
      <ul class="sol-problem lead">{why}</ul>
    </div>
  </section>

  <section class="band tint" id="workflow" aria-labelledby="wf-h">
    <div class="wrap">
      <span class="eyebrow">The eME way</span>
      <h2 id="wf-h">How eME solves it</h2>
      <ol class="sb-steps four">{steps}</ol>
      <div class="compare-wrap">
        <table class="compare">
          <thead><tr><th scope="col"><span class="visually-hidden">Question</span></th><th scope="col">Separate tools</th><th scope="col" class="hl">eME</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
      </div>
    </div>
  </section>
{screens_section(p)}'''

    body = f'''<script type="application/ld+json">
{json.dumps(ld, indent=1)}
</script>

<main>

  <section class="{hero_cls}" id="top" aria-labelledby="sol-title">
    <div class="wrap">
      <div>
        <p class="sol-breadcrumb"><a href="./ai-solutions-for-agencies.html">Solutions</a> / {E(crumb_label)}</p>
        <span class="eyebrow">{"Solution: " + E(p["title"]) if is_t else "For AI consultants and agencies"}</span>
        <h1 id="sol-title">{E(p["h1"])}</h1>
        <p class="lead">{E(p["lead"])}</p>
        <div class="sb-actions">
          <a class="btn" href="/site/app" data-chat-open data-prompt="{E(p["prompts"][0])}">Talk to eME</a>
          <a class="btn ghost" href="./#pricing">See agency pricing</a>
        </div>
        <ul class="sb-chips" aria-label="Tags">{chips}</ul>
      </div>
      {hero_art}
    </div>
  </section>
{middle}
{try_section(p)}

  <section class="band soft" id="sell" aria-labelledby="sell-h">
    <div class="wrap">
      <span class="eyebrow">Sell it</span>
      <h2 id="sell-h">What it costs, and how you earn</h2>
      <figure class="ag-price-fig">
        <img src="./overview/eme-price-compare.svg?v=1" width="640" height="250" loading="lazy" alt="Price comparison: a typical custom mobile app costs $30,000 or more. An eME Custom Sprint is $1,500, web and mobile included.">
      </figure>
      <p class="ag-anchor-note">Add your own markup to the Custom Sprint in your client proposal. Hosting is $149 per client per month, billed directly to your client where possible. The typical app cost is a broad industry estimate.</p>
      <p class="more-link"><a href="./#pricing">See all agency pricing</a></p>
    </div>
  </section>

  <section class="band" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <span class="eyebrow">Questions</span>
      <h2 id="faq-h">Common questions</h2>
      <div class="faq">{faq_html(p)}</div>
    </div>
  </section>

  <section class="band tint" id="related" aria-labelledby="rel-h">
    <div class="wrap">
      <span class="eyebrow">Keep exploring</span>
      <h2 id="rel-h">Related solutions</h2>
      <ul class="ag-apps">{related}</ul>
      <p class="more-link"><a href="./ai-solutions-for-agencies.html">Search all solutions</a></p>
    </div>
  </section>

  <section class="band dark sb-cta" aria-labelledby="go-h">
    <div class="wrap">
      <h2 id="go-h">Launch this for your first client</h2>
      <p class="lead">Enterprise best practices, on web and mobile. Our engineers have your back.</p>
      <div class="sb-actions">
        <a class="btn" href="/site/app" data-chat-open data-prompt="{E(p["prompts"][0])}">Talk to eME</a>
        <a class="btn ghost meeting-link" {MEETING}>Request a meeting</a>
      </div>
    </div>
  </section>

</main>
{LIGHTBOX}
'''
    open(p['file'], 'w').write(up(body) if '/' in p['file'] else body)
    title = f'{p["title"]} | eME for AI consultants and agencies | EME World'
    xconf(p['file'], title, p['summary'] + ' ' + p['lead'][:150].rsplit(' ', 1)[0] + '.', p['keywords'])


LIGHTBOX = '''<dialog class="pro-lightbox" aria-label="Larger view">
  <button type="button" aria-label="Close">&times;</button>
  <img src="" alt="">
</dialog>
<script>
  /* Open a dashboard larger; without script the link opens the image itself */
  (function () {
    var box = document.querySelector('dialog.pro-lightbox');
    if (!box || !box.showModal) return;
    var big = box.querySelector('img');
    document.querySelectorAll('a.pro-zoom').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        big.src = a.getAttribute('href');
        big.alt = a.querySelector('img').alt;
        box.showModal();
      });
    });
    box.addEventListener('click', function (e) { if (e.target !== big) box.close(); });
  })();
</script>'''

INDEX_JS = r'''<script>
  /* Featured, one market, or a search: each shows its apps in the same carousel.
     State is kept in the URL (?market= or ?q=) so a view can be shared. */
  (function () {
    var list = document.getElementById('sol-list'); if (!list) return;
    var items = Array.prototype.slice.call(list.children);
    var q = document.getElementById('sol-q'), tags = document.querySelectorAll('.sol-bar [data-tag]'),
        count = document.getElementById('sol-count'), empty = document.getElementById('sol-empty'),
        panel = document.getElementById('sol-panel'), toggle = document.getElementById('sol-toggle'),
        featured = document.getElementById('sol-featured'), feat = document.getElementById('sol-feat'),
        results = document.getElementById('sol-results'), view = document.getElementById('sol-view');
    var market = '', stop = null, drawn = '';
    var p = new URLSearchParams(location.search);
    var wanted = (p.get('market') || '').split(',')[0];
    tags.forEach(function (b) { if (b.dataset.tag === wanted) market = wanted; });
    q.value = p.get('q') || '';
    if (q.value) { market = ''; panel.hidden = false; }
    list.hidden = true;

    function el(tag, text) { var n = document.createElement(tag); if (text) n.textContent = text; return n; }

    function slide(li) {
      var out = el('li'), a = el('a'), from = li.querySelector('img'), img = el('img'), text = el('span'), more = el('a', 'See how it works');
      var name = li.querySelector('strong').textContent, href = li.querySelector('a').getAttribute('href');
      a.href = more.href = href;
      a.setAttribute('aria-label', 'Open ' + name);
      img.setAttribute('data-thumb', from.getAttribute('src'));
      img.src = from.getAttribute('src');
      img.alt = from.alt;
      img.width = 640; img.height = 400;
      img.style.setProperty('--r', '1.6');
      a.appendChild(img);
      text.textContent = li.querySelector('a > span:last-child').textContent + ' ';
      text.appendChild(more);
      out.appendChild(el('strong', name));
      out.appendChild(a);
      out.appendChild(text);
      return out;
    }

    function draw(matches) {
      var key = matches.map(function (li) { return li.dataset.order; }).join();
      if (key === drawn) return;
      drawn = key;
      if (stop) stop();
      view.textContent = '';
      if (!matches.length) return;
      var root = el('div'), slides = el('ul');
      root.className = 'ag-carousel';
      slides.className = 'ag-slides';
      matches.forEach(function (li) { slides.appendChild(slide(li)); });
      root.appendChild(slides);
      view.appendChild(root);
      if (window.emeCarousel) stop = window.emeCarousel(root);
    }

    function apply() {
      var text = q.value.trim().toLowerCase();
      var isFeatured = !market && !text;
      feat.hidden = !isFeatured; results.hidden = isFeatured;
      featured.setAttribute('aria-pressed', isFeatured ? 'true' : 'false');
      tags.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.tag === market ? 'true' : 'false'); });
      toggle.setAttribute('aria-expanded', panel.hidden ? 'false' : 'true');
      var matches = isFeatured ? [] : items.filter(function (li) {
        return text ? li.dataset.search.indexOf(text) >= 0 : li.dataset.tags.split('|').indexOf(market) >= 0;
      });
      draw(matches);
      count.textContent = text ? matches.length + (matches.length === 1 ? ' result' : ' results') : '';
      empty.hidden = isFeatured || matches.length > 0;
      var s = new URLSearchParams();
      if (text) s.set('q', q.value.trim());
      else if (market) s.set('market', market);
      history.replaceState(null, '', location.pathname + (s.toString() ? '?' + s : ''));
    }

    function pick(name) { market = name; q.value = ''; panel.hidden = true; apply(); }

    q.addEventListener('input', function () { market = ''; apply(); });
    tags.forEach(function (b) { b.addEventListener('click', function () { pick(b.dataset.tag); }); });
    featured.addEventListener('click', function () { pick(''); });
    toggle.addEventListener('click', function () {
      panel.hidden = !panel.hidden;
      if (panel.hidden) q.value = '';
      apply();
      if (!panel.hidden) q.focus();
    });
    apply();
  })();
</script>'''

COMING = ['Property management', 'Home services', 'Construction site reports', 'Cleaning crews', 'Dental office', 'Physiotherapy',
          'Veterinary clinic', 'Law firm intake', 'Accounting firm', 'Real estate agents', 'Insurance agency', 'Marketing agency',
          'Recruiting', 'School administration', 'University department', 'Nonprofit volunteers', 'Restaurant operations',
          'Retail store', 'Hotel front desk', 'Event planning', 'Fleet maintenance', 'Warehouse', 'Manufacturing quality checks',
          'Sales coaching and pipeline', 'Customer success']


# the five market buttons on the solutions page, in display order; anything not listed is an Agency win
GROUPS = {
    'Sales and retail': ['SalesBot', 'Product Sales Dashboard'],
    'Field and logistics': ['Field Operations Dashboard', 'Dispatch and Proof of Delivery', 'Ride Share Operations'],
    'Clinics and support': ['Front Desk Assistant', 'Help Desk Tickets'],
    'Finance and media': ['Finance Manager', 'Knowledge and Media Database'],
    'Agency win': [],
}


def group(p):
    if p['kind'] != 'template':
        return 'Agency win'
    found = [g for g, titles in GROUPS.items() if p['title'] in titles]
    assert found, 'add %s to GROUPS' % p['title']
    return found[0]


def index():
    markets = sorted({p['market'] for p in PAGES})
    mk = lambda p: [group(p)]
    alltags = list(GROUPS)
    items = ''
    for p in sorted(PAGES, key=lambda x: x['order']):
        rec = p.get('recipe', {})
        search = ' '.join([p['title'], p['summary'], p['market'], group(p), ' '.join(p['tags']), ' '.join(p['roles'])] + [i for v in rec.values() for i in v]).lower()
        attrs = (f' data-kind="{p["kind"]}" data-market="{E(p["market"])}" data-tags="{E("|".join(mk(p)))}"'
                 f' data-title="{E(p["title"])}" data-order="{p["order"]}" data-search="{E(search)}"')
        cats = f'<em>{E(group(p))}</em>'
        d = p.get('thumb') or p['dash']; shot = f'./overview/solutions/{d}?v=2' if not d.startswith('..') else f'./overview/{d[3:]}?v=4'
        items += (f'<li{attrs}><a href="./{p["file"]}"><span class="sol-head"><strong>{E(p["title"])}</strong><span class="sol-cats">{cats}</span></span>'
                  f'<img class="sol-thumb" src="{shot}" width="640" height="400" loading="lazy" alt="{E(p["title"])} screen, sample data">'
                  f'<span>{E(p["summary"])}</span></a></li>\n        ')
    tbtns = ''.join(f'<button type="button" data-tag="{E(t)}" aria-pressed="false">{E(t)}</button>' for t in alltags)
    coming = ''.join(f'<li>{E(c)}</li>' for c in COMING)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "eME solutions",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + p['file'], "name": p['title']}
                              for i, p in enumerate(sorted(PAGES, key=lambda x: x['order']))]}
    # slides for the Featured view
    carousel = open(os.path.join(os.path.dirname(__file__), 'featured-carousel.html')).read().rstrip('\n')
    body = f'''<script type="application/ld+json">
{json.dumps(ld, indent=1)}
</script>

<main>

  <section class="sb-hero sol-hero sol-noart" id="top" aria-labelledby="idx-title">
    <div class="wrap">
      <div>
        <span class="eyebrow">Solutions</span>
        <h1 id="idx-title">eME apps</h1>
        <p class="lead">Solutions built with eME, and more you can build.</p>
        <div class="sol-bar">
          <button type="button" id="sol-featured" aria-pressed="true">Featured</button>
          {tbtns}
          <button type="button" class="sol-toggle" id="sol-toggle" aria-label="Search solutions" aria-expanded="false" aria-controls="sol-panel"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg></button>
        </div>
      </div>
    </div>
  </section>

  <section class="band sol-index" id="all" aria-labelledby="idx-h">
    <div class="wrap">
      <h2 id="idx-h" class="visually-hidden">All solutions</h2>
      <form class="sol-filters" id="sol-panel" role="search" onsubmit="return false" hidden>
        <label class="sol-search">Search<input type="search" id="sol-q" placeholder="Try clinic, photos or security" autocomplete="off"></label>
        <p class="sol-status"><span id="sol-count" aria-live="polite"></span></p>
      </form>
      <div id="sol-feat">
{carousel}
      </div>
      <div id="sol-results">
        <div id="sol-view"></div>
        <ul class="ag-apps sol-list" id="sol-list">
        {items}</ul>
        <p class="sol-empty" id="sol-empty" hidden>Nothing matches yet. <button type="button" data-chat-open data-prompt="I am looking for a solution for my client">Ask eME</button> and we can build it.</p>
      </div>

      <h3 class="pro-stack">Coming next</h3>
      <ul class="sol-coming">{coming}</ul>
      <p class="ag-soon">Need one of these sooner, or something else? <a href="/site/app" data-chat-open data-prompt="I need a solution for my client's industry">Tell eME what your client needs</a>.</p>
    </div>
  </section>

</main>
<script src="./theme/javascript/featured.js?v=5"></script>
{INDEX_JS}
'''
    open('ai-solutions-for-agencies.html', 'w').write(body)
    xconf('ai-solutions-for-agencies.html', 'AI solutions for agencies and consultants | eME solution recipes | EME World',
          'Vibe coded AI solution recipes by industry and role: integrations, skills and plugins configured together, each with a prompt that builds it. Web and mobile app, dashboard and Electronic Me assistants. Search by market.',
          'AI solution recipes for agencies, vibe coding business apps, no code AI templates by industry, white label AI apps, AI consultant solutions, eME solutions')


if __name__ == '__main__':
    for p in PAGES:
        page(p)
    index()
    # solution data for the proposal builder (costs.html)
    data = [dict(title=p['title'], url=p['file'], market=p['market'], summary=p['summary'],
                 workflow=[w[0] for w in p['workflow']], recipe=p['recipe'])
            for p in sorted(PAGES, key=lambda x: x['order']) if p['kind'] == 'template']
    open('theme/javascript/solutions-data.js', 'w').write('/* Generated by pages.py. Do not edit. */\nwindow.EME_SOLUTIONS = '
                                                         + json.dumps(data, indent=1) + ';\n')
    print('\n'.join(p['file'] for p in PAGES) + '\nai-solutions-for-agencies.html')
