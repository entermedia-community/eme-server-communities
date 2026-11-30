"""Phone and dashboard screens for template pages. Run from webapp/site/emeworld:
    python3 <skill>/scripts/screens.py
Writes overview/solutions/<slug>-phone.svg and <slug>-dash.svg. All figures are invented sample data.
Add a new template by adding an entry to SCREENS (phone) and a dash(...) call (dashboard)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from dash import *  # noqa: F401,F403  (T, R, panel, columns, pie, gantt, hbars, table, kpis, dash, darken, CAT, ...)

os.makedirs('overview/solutions', exist_ok=True)
NAVY, PAPER, LINE_C, MUTE = '#0a1a33', '#f7f6f4', '#d3d6dc', '#5d6a82'
DOT = {'ok': GOOD, 'warn': WARN, 'late': CRIT, 'plan': '#9aa6bf'}


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def phone(slug, app, who, eme_note, heading, rows, action, ask):
    """A 360x720 phone screen: app bar, the person's e-assistant note, a task list, a big action, a chat bar."""
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 720" width="360" height="720" '
         f'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">',
         f'<title>{esc(app)} mobile app, sample screen</title>',
         R(0, 0, 360, 720, PAPER, 0), R(0, 0, 360, 104, NAVY, 0),
         T(22, 28, '9:41', 13, '#fff', w=600), T(338, 28, 'Sample', 11, '#b4bfd3', 'end'),
         T(22, 66, esc(app), 21, '#fff', w=600), T(22, 88, esc(who), 13, '#b4bfd3')]
    # e-assistant note
    o += [R(16, 120, 328, 92, '#fff', 14, LINE_C),
          f'<circle cx="44" cy="148" r="16" fill="{NAVY}"/>', T(44, 152, 'eME', 10, '#fff', 'middle', 600),
          T(70, 145, esc(eme_note[0]), 13, NAVY, w=600)]
    for i, line_ in enumerate(eme_note[1:3]):
        o.append(T(70, 166 + i * 18, esc(line_), 13, MUTE))
    o.append(T(22, 244, esc(heading), 15, NAVY, w=600))
    y = 258
    for title, sub, state in rows:
        o += [R(16, y, 328, 62, '#fff', 12, LINE_C), f'<circle cx="38" cy="{y+31}" r="6" fill="{DOT[state]}"/>',
              T(56, y + 27, esc(title), 14, NAVY, w=600), T(56, y + 46, esc(sub), 12, MUTE)]
        y += 72
    o += [R(16, y + 8, 328, 52, NAVY, 12), T(180, y + 40, esc(action), 15, '#fff', 'middle', 600)]
    # chat bar
    o += [R(0, 648, 360, 72, '#fff', 0), f'<path d="M0 648H360" stroke="{LINE_C}"/>',
          R(16, 662, 280, 42, PAPER, 21, LINE_C), T(36, 688, esc(ask), 13, MUTE),
          f'<circle cx="322" cy="683" r="21" fill="{NAVY}"/>',
          '<path d="M314 683h15M323 677l6 6-6 6" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
          '</svg>']
    open(f'overview/solutions/{slug}-phone.svg', 'w').write(''.join(o))


SCREENS = {
    'field-service': dict(app='Field Dashboard', who='Christopher B., technician',
        eme_note=('e-Christopher', 'Parts for job 2 are on van 4.', 'Customer at job 3 asked for 2pm.'),
        heading="Today's jobs",
        rows=[('Job 1  Boiler service', 'Done 8:40  ·  photo and notes sent', 'ok'),
              ('Job 2  AC not cooling', 'On site now  ·  started 9:55', 'warn'),
              ('Job 3  Annual inspection', '2:00pm  ·  14 Oak Street', 'plan')],
        action='Check in at job 2', ask='Ask e-Christopher'),
    'clinic-front-desk': dict(app='Front Desk', who='Sara L., reception',
        eme_note=('e-Sara', '12 reminders sent for tomorrow.', '2 people asked to move their visit.'),
        heading='Arriving next',
        rows=[('9:30  New patient', 'Forms done  ·  insurance card on file', 'ok'),
              ('9:45  Follow up visit', 'Running 10 min late, texted at 9:20', 'warn'),
              ('10:00  Check up', 'Forms not started yet', 'plan')],
        action='Check in 9:30 patient', ask='Ask e-Sara'),
    'logistics-dispatch': dict(app='Dispatch', who='Mike R., driver  ·  Route 07',
        eme_note=('e-Mike', 'Stop 6 asked for a 2pm window.', 'Traffic on 5th, new order is ready.'),
        heading='Next stops',
        rows=[('Stop 4  Harbor Foods', 'Delivered 10:12  ·  signed', 'ok'),
              ('Stop 5  Cedar Clinic', 'Arriving 10:40  ·  dock B', 'warn'),
              ('Stop 6  Alta Market', '2:00pm window  ·  12 boxes', 'plan')],
        action='Take proof of delivery photo', ask='Ask e-Mike'),
    'salesbot': dict(app='SalesBot', who='Mike R., sales',
        eme_note=('e-Mike', '3 orders drafted from chats today.', '1 customer asked for a call at 4pm.'),
        heading='New from the chat',
        rows=[('Two gift boxes', 'Order drafted  ·  WhatsApp', 'ok'),
              ('Wholesale price list?', 'Ticket  ·  waiting for you', 'warn'),
              ('Tasting on Saturday', 'Booked 11:00  ·  website', 'plan')],
        action='Confirm the gift box order', ask='Ask e-Mike'),
    'knowledge-media-database': dict(app='Media Library', who='Sara L., marketing',
        eme_note=('e-Sara', '48 new photos tagged this morning.', '6 files need a rights note.'),
        heading='Spring open house',
        rows=[('Campus tour, group photo', 'Approved  ·  web and social', 'ok'),
              ('Welcome talk video', 'Waiting for rights note', 'warn'),
              ('Event program PDF', 'Draft  ·  shared with Jordan', 'plan')],
        action='Share approved files', ask='Ask e-Sara'),
    'finance-manager': dict(app='Finance', who='Sara L., bookkeeper',
        eme_note=('e-Sara', '4 payments matched overnight.', '2 reminders go out at 9am.'),
        heading='Due this week',
        rows=[('Invoice 1042  Harbor Co', 'Paid today  ·  matched', 'ok'),
              ('Invoice 1047  Alta Foods', '5 days late  ·  reminder sent', 'late'),
              ('Invoice 1051  Cedar Ltd', 'Due Friday', 'plan')],
        action='Photo a receipt', ask='Ask e-Sara'),
    'help-desk-tickets': dict(app='Help Desk', who='Christopher B., support',
        eme_note=('e-Christopher', '18 tickets answered overnight.', '2 high priority need you.'),
        heading='Your tickets',
        rows=[('Login reset  #4412', 'Solved by eME  ·  confirmed', 'ok'),
              ('Billing question  #4419', 'High priority  ·  waiting 20 min', 'late'),
              ('Delivery status  #4421', 'Draft reply ready', 'warn')],
        action='Reply to #4419', ask='Ask e-Christopher'),
    'ride-share-operations': dict(app='Driver', who='Mike R., driver',
        eme_note=('e-Mike', 'Stadium is busy after 5pm.', '9 rides so far today.'),
        heading='Next rides',
        rows=[('Pickup  Harbor Station', 'Arriving in 3 min', 'warn'),
              ('Drop off  Cedar Clinic', 'Rider confirmed', 'plan'),
              ('Airport run', 'Done 11:20  ·  rated 5', 'ok')],
        action='Start pickup', ask='Ask e-Mike'),
    'product-sales-dashboard': dict(app='Sales', who='Pat O., owner',
        eme_note=('e-Pat', 'Revenue is up 8% this month.', 'Refills are slowing, try a promo?'),
        heading='Best sellers today',
        rows=[('Pro kit', '42 sold  ·  up 12%', 'ok'),
              ('Starter set', '31 sold  ·  steady', 'plan'),
              ('Refill pack', '18 sold  ·  down 9%', 'warn')],
        action='Read the weekly summary', ask='Ask e-Pat'),
}
for slug, s in SCREENS.items():
    phone(slug, **s)

num = lambda v: f'{v:,}'

dash('solutions/field-service-dash', 'Field Operations Dashboard',
     [('Jobs today', '86', 'across 14 crews'), ('On site now', '23', '5 running late'), ('First time fix', '91%', 'target 90%')],
     panel(16, 142, 608, 242, 'Crew schedule today') +
     gantt(34, 192, 566, [('Crew 02', 7, 11, 'done'), ('Crew 05', 8, 13.5, 'run'), ('Crew 09', 9, 15.5, 'late'),
                          ('Crew 11', 10, 16, 'run'), ('Crew 14', 12, 17, 'late'), ('Crew 17', 15, 19, 'plan')], 7, 19, 13),
     '#008a17')

dash('solutions/clinic-front-desk-dash', 'Clinic Front Desk',
     [('Visits today', '64', '6 new patients'), ('No shows', '3', 'down from 7 last month'), ('Average wait', '11 min', 'target 15 min')],
     panel(16, 142, 324, 242, 'Check ins by hour') +
     columns(34, 194, 288, 150, [9, 14, 11, 6, 13, 8], ['8am', '10am', '12pm', '2pm', '4pm', '6pm'], num, 16).replace(BLUE, '#00b894') +
     panel(352, 142, 272, 242, 'Reason for visit') +
     pie(488, 226, 52, 30, [('Check up', 24), ('Follow up', 18), ('New patient', 6), ('Same day', 10), ('Other', 6)],
         CAT, num, 368, 298, 240, 18, ('64', 'visits')),
     '#00b894')

dash('solutions/salesbot-dash', 'SalesBot',
     [('Chats today', '142', '86% answered by eME'), ('Orders taken', '31', 'up 12% on last week'), ('Meetings booked', '9', '4 for tomorrow')],
     panel(16, 142, 324, 242, 'Chats by hour') +
     columns(34, 194, 288, 150, [9, 18, 27, 22, 31, 14], ['8am', '10am', '12pm', '2pm', '4pm', '6pm'], num, 36).replace(BLUE, '#3d5078') +
     panel(352, 142, 272, 242, 'What customers asked') +
     hbars(366, 192, 244, [('Prices', 48), ('Orders', 31), ('Delivery', 26), ('Opening hours', 19), ('Bookings', 9)], num, 34, 100).replace(BLUE, '#3d5078'),
     '#3d5078')

dash('solutions/knowledge-media-database-dash', 'Knowledge and Media Database',
     [('Files', '18,420', '312 added this week'), ('Searches', '1,206', 'this week'), ('Tagged by eME', '97%', 'of new files')],
     panel(16, 142, 324, 242, 'Files by type') +
     pie(110, 262, 60, 36, [('Photos', 11240), ('Documents', 4310), ('Videos', 1980), ('Audio', 890)], CAT, num, 190, 222, 140, 26, ('18.4k', 'files')) +
     panel(352, 142, 272, 242, 'Most searched this week') +
     hbars(366, 192, 244, [('Open house', 84), ('Campus', 61), ('Graduation', 47), ('Logos', 38), ('Faculty', 22)], num, 34, 100).replace(BLUE, '#257de0'),
     '#257de0')

dash('solutions/finance-manager-dash', 'Finance Manager',
     [('Money in, Nov', '$64k', 'up 9% on October'), ('Owed to you', '$18k', 'across 23 invoices'), ('Overdue', '$4.2k', '3 reminders sent')],
     panel(16, 142, 354, 242, 'Money in by month') +
     columns(34, 194, 318, 150, [48, 52, 55, 51, 59, 64], ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'], lambda v: f'${v}k', 70).replace(BLUE, '#008a17') +
     panel(382, 142, 242, 242, 'Largest overdue') +
     table(396, 190, [0, 104, 170], [['Alta Foods', '$1.9k', '5 days'], ['Northwind', '$1.1k', '12 days'], ['Brightline', '$0.8k', '3 days'], ['Cedar Ltd', '$0.4k', '9 days']], ['Customer', 'Amount', 'Late by']),
     '#008a17')


def whatsapp_chat(slug):
    """640x400 WhatsApp style chat window: a customer asks, books and orders with the business's eME. Sample data."""
    G, BG, ME, THEM, INK2 = '#008069', '#efeae2', '#d9fdd3', '#ffffff', '#111b21'
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="640" height="400" '
         'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">',
         '<title>SalesBot answering a customer in a WhatsApp chat, sample conversation</title>',
         R(0, 0, 640, 400, '#d1d7db', 0),
         # chat list
         R(0, 0, 210, 400, '#fff', 0), R(0, 0, 210, 56, '#f0f2f5', 0),
         T(16, 34, 'Chats', 17, INK2, w=600), f'<path d="M210 0V400" stroke="#d1d7db"/>']
    chats = [('Harbor Coffee', 'Your order is confirmed', '10:42', True), ('Alta Market', 'Thanks, see you Friday', '9:15', False),
             ('Cedar Clinic', 'Booked for 2pm', 'Mon', False), ('Northwind', 'Invoice sent', 'Sun', False)]
    for i, (n, m, t, on) in enumerate(chats):
        y = 56 + i * 64
        if on: o.append(R(0, y, 210, 64, '#f0f2f5', 0))
        o += [f'<circle cx="36" cy="{y+32}" r="20" fill="{G if on else "#dfe5e7"}"/>',
              T(36, y + 37, n[0], 15, '#fff' if on else '#54656f', 'middle', 600),
              T(66, y + 28, esc(n), 12.5, INK2, w=600), T(66, y + 47, esc(m), 12, '#667781'),
              T(200, y + 28, t, 10, G if on else '#667781', 'end'), f'<path d="M66 {y+64}H210" stroke="#e9edef"/>']
    # conversation
    o += [R(210, 0, 430, 400, BG, 0), R(210, 0, 430, 56, '#f0f2f5', 0),
          f'<circle cx="240" cy="28" r="18" fill="{G}"/>', T(240, 33, 'H', 15, '#fff', 'middle', 600),
          T(268, 25, 'Harbor Coffee', 15, INK2, w=600), T(268, 43, 'Answered by SalesBot', 11.5, '#667781'),
          R(560, 16, 66, 22, '#fff', 11), T(593, 31, 'Sample', 11, '#667781', 'middle')]
    msgs = [('me', ['Do you deliver on Saturdays?'], '10:38'),
            ('them', ['Yes, from 9 to 1 in town.', 'Would you like to order?'], '10:38'),
            ('me', ['Two gift boxes, please.'], '10:40'),
            ('them', ['Done: 2 gift boxes, 64.00.', 'Delivery Saturday at 10am.'], '10:41')]
    y = 68
    for who, lines, t in msgs:
        w = max(len(l) for l in lines) * 7.1 + 58
        h = 22 + 18 * len(lines)
        x = 624 - w if who == 'me' else 226
        o.append(R(round(x), y, round(w), h, ME if who == 'me' else THEM, 8))
        for j, l in enumerate(lines):
            o.append(T(round(x) + 12, y + 22 + j * 18, esc(l), 13, INK2))
        o.append(T(round(x + w) - 10, y + h - 7, t, 10, '#667781', 'end'))
        y += h + 8
    # order card
    o += [R(226, y, 236, 50, THEM, 8), R(234, y + 8, 34, 34, '#f2a600', 6), T(251, y + 31, '2', 15, '#fff', 'middle', 600),
          T(278, y + 22, 'Order 1042  ·  Gift boxes', 12.5, INK2, w=600), T(278, y + 39, 'Tap to pay  ·  64.00', 12, G, w=600)]
    # input
    o += [R(210, 352, 430, 48, '#f0f2f5', 0), R(222, 360, 368, 32, '#fff', 16), T(240, 381, 'Type a message', 13, '#8696a0'),
          f'<circle cx="614" cy="376" r="15" fill="{G}"/>',
          '<path d="M608 376h12M615 371l5 5-5 5" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
          '</svg>']
    open(f'overview/solutions/{slug}.svg', 'w').write(''.join(o))


whatsapp_chat('salesbot-whatsapp')


def whatsapp_phone(slug, business, msgs, action):
    """360x720 WhatsApp style phone chat used on the home page. msgs: (who, [lines], time); 'me' is the customer."""
    G, BG, ME, INK2 = '#008069', '#efeae2', '#d9fdd3', '#111b21'
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 720" width="360" height="720" '
         'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">',
         f'<title>{esc(business)} WhatsApp chat, sample conversation</title>',
         R(0, 0, 360, 720, BG, 0), R(0, 0, 360, 104, G, 0),
         T(22, 28, '9:41', 13, '#fff', w=600), T(338, 28, 'Sample', 11, '#cfe9e4', 'end'),
         '<path d="M26 70l-9 9 9 9" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
         '<circle cx="56" cy="79" r="19" fill="#dfe5e7"/>', T(56, 85, business[0], 17, '#54656f', 'middle', 600),
         T(86, 75, esc(business), 17, '#fff', w=600), T(86, 94, 'online', 12, '#cfe9e4')]
    y = 124
    for who, lines, t in msgs:
        w = min(300, max(len(l) for l in lines) * 8 + 52)
        h = 26 + 21 * len(lines)
        x = round(344 - w) if who == 'me' else 16
        o.append(R(x, y, round(w), h, ME if who == 'me' else '#fff', 10))
        for j, l in enumerate(lines):
            o.append(T(x + 14, y + 25 + j * 21, esc(l), 15, INK2))
        o.append(T(x + round(w) - 10, y + h - 8, t, 10.5, '#667781', 'end'))
        y += h + 12
    o += [R(16, y + 2, 270, 44, '#fff', 10), T(151, y + 30, esc(action), 14.5, G, 'middle', 600),
          R(12, 662, 284, 44, '#fff', 22), T(34, 689, 'Message', 14, '#8696a0'), f'<circle cx="326" cy="684" r="22" fill="{G}"/>',
          '<path d="M318 684h15M327 678l6 6-6 6" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
          '</svg>']
    open(f'overview/solutions/{slug}.svg', 'w').write(''.join(o))


whatsapp_phone('field-service-whatsapp', 'Harbor Heating',
               [('me', ['Our AC is not cooling.'], '9:02'),
                ('them', ['Sorry to hear that. We can', 'send Christopher today.', 'Does 10am work?'], '9:02'),
                ('me', ['Yes, 10 is great.'], '9:03'),
                ('them', ['Booked for 10am.', 'You will get a message', 'when he is on the way.'], '9:03'),
                ('them', ['Christopher is on the way.'], '9:40')],
               'View visit details')
