"""Card screenshots for ai-solutions-for-agencies.html (640x400), so the index shows a variety of screens and not only dashboards.
Run from webapp/site/emeworld:   python3 <skill>/scripts/thumbs.py
Writes overview/solutions/<slug>-thumb.svg. Set thumb='<slug>-thumb.svg' on the page dict in pages.py.
All names, figures and messages are invented sample data."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from dash import T, R  # noqa: E402

NAVY, INK, MUTE, LINE, PAPER, SURF = '#0a1a33', '#111b21', '#5d6a82', '#d3d6dc', '#f1f0ec', '#ffffff'
GREEN, AMBER, RED, BLUE, GREY = '#0ca30c', '#f2a600', '#d03b3b', '#257de0', '#9aa6bf'
FONT = 'font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif"'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def frame(title, sub, accent=NAVY):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="640" height="400" {FONT}>',
            f'<title>{esc(title)}, sample screen</title>',
            R(0, 0, 640, 400, PAPER, 0), R(0, 0, 640, 52, SURF, 0), f'<path d="M0 52H640" stroke="{LINE}"/>',
            R(16, 14, 24, 24, accent, 6), T(50, 31, esc(title), 16, INK, w=600), T(50 + len(title) * 9.8 + 14, 31, esc(sub), 12, MUTE),
            R(566, 15, 58, 22, PAPER, 11), T(595, 30, 'Sample', 11, MUTE, 'middle')]


def save(slug, o):
    open(f'overview/solutions/{slug}-thumb.svg', 'w').write(''.join(o + ['</svg>']))


def clinic():
    o = frame('Appointments', 'Tuesday', '#00b894')
    cols = ['Dr. Lee', 'Dr. Patel', 'Hygiene']
    x0, y0, cw, hh = 76, 92, 180, 60
    for i, c in enumerate(cols):
        o += [T(x0 + i * cw + 8, 78, c, 13, INK, w=600)]
    for h in range(5):
        y = y0 + h * hh
        o += [f'<path d="M{x0} {y}H624" stroke="{LINE}"/>', T(62, y + 14, f'{8 + h}:00', 11, MUTE, 'end')]
    st = {'ok': ('#e3f6e3', GREEN, 'Confirmed'), 'rem': ('#fff4d6', AMBER, 'Reminder sent'), 'mov': ('#e3eefc', BLUE, 'Moved by chat')}
    appts = [(0, 0, 1, 'Ana R.', 'Check up', 'ok'), (0, 1.5, 1, 'Tom B.', 'Follow up', 'rem'), (0, 3, 1.5, 'Mia K.', 'New patient', 'ok'),
             (1, .5, 1, 'Leo M.', 'Same day', 'mov'), (1, 2, 1, 'Sofia P.', 'Check up', 'ok'), (1, 3.5, 1, 'Ivan D.', 'Follow up', 'rem'),
             (2, 0, 1.5, 'Grace H.', 'Cleaning', 'ok'), (2, 2, 1, 'Noah S.', 'Cleaning', 'mov'), (2, 3.2, 1, 'Emma W.', 'Cleaning', 'rem')]
    for c, start, dur, who, why, s in appts:
        x, y, h = x0 + c * cw + 4, y0 + start * hh + 3, dur * hh - 6
        fill, edge, _ = st[s]
        o += [R(x, round(y), cw - 12, round(h), fill, 6), R(x, round(y), 4, round(h), edge, 2),
              T(x + 12, round(y) + 18, who, 12.5, INK, w=600), T(x + 12, round(y) + 34, why, 11, MUTE)]
    for i, (k, (fill, edge, lab)) in enumerate(st.items()):
        o += [R(76 + i * 150, 380, 10, 10, edge, 3), T(92 + i * 150, 389, lab, 11, MUTE)]
    save('clinic-front-desk', o)


def dispatch():
    o = frame('Route 07', 'Mike R.  ·  12 stops', '#008a17')
    o += [R(0, 52, 420, 348, '#e8eef0', 0)]
    for d in ('M0 140H420', 'M0 260C120 250 200 300 420 290', 'M90 52V400', 'M250 52C240 160 280 260 260 400', 'M0 340L420 200'):
        o.append(f'<path d="{d}" stroke="#fff" stroke-width="9" fill="none"/>')
    o.append('<path d="M330 52C350 120 400 160 420 170V52z" fill="#cfe3d3"/>')
    o.append('<path d="M0 380C80 360 140 400 160 400H0z" fill="#c9dcef"/>')
    stops = [(60, 330, 'done'), (90, 250, 'done'), (160, 260, 'done'), (250, 220, 'next'), (330, 250, 'plan'), (360, 140, 'plan')]
    o.append('<path d="M' + ' L'.join(f'{x} {y}' for x, y, _ in stops) + f'" stroke="{NAVY}" stroke-width="3" fill="none" stroke-dasharray="1 0"/>')
    col = {'done': GREEN, 'next': AMBER, 'plan': GREY}
    for i, (x, y, s) in enumerate(stops):
        o += [f'<circle cx="{x}" cy="{y}" r="11" fill="{col[s]}" stroke="#fff" stroke-width="2.5"/>', T(x, y + 4, str(i + 3), 10, '#fff', 'middle', 700)]
    o += [R(198, 196, 34, 18, NAVY, 5), T(215, 209, 'Van', 10, '#fff', 'middle', 600)]
    o += [R(420, 52, 220, 348, SURF, 0), f'<path d="M420 52V400" stroke="{LINE}"/>', T(436, 80, 'Next stops', 13, INK, w=600)]
    rows = [('6  Alta Market', '10:40  ·  dock B', 'next'), ('7  Cedar Clinic', '11:15  ·  front desk', 'plan'), ('8  Harbor Foods', '2:00pm window', 'plan'),
            ('5  Pine Bakery', 'Delivered 10:12  ·  photo', 'done')]
    for i, (n, sub, s) in enumerate(rows):
        y = 96 + i * 62
        o += [R(432, y, 196, 52, PAPER, 8), f'<circle cx="450" cy="{y+26}" r="6" fill="{col[s]}"/>', T(464, y + 22, n, 12.5, INK, w=600), T(464, y + 39, sub, 11, MUTE)]
    o += [R(432, 352, 196, 34, NAVY, 8), T(530, 374, 'Proof of delivery', 12.5, '#fff', 'middle', 600)]
    save('logistics-dispatch', o)


def media():
    o = frame('Media Library', '18,420 files', BLUE)
    o += [R(16, 66, 608, 36, SURF, 18, LINE), f'<circle cx="38" cy="84" r="7" fill="none" stroke="{MUTE}" stroke-width="2"/>',
          f'<path d="M43 89l5 5" stroke="{MUTE}" stroke-width="2"/>', T(56, 89, 'photos of the spring open house', 13.5, INK),
          T(608, 89, '24 results', 11.5, MUTE, 'end')]
    for i, c in enumerate(['Photos', 'Approved', 'Campus', '2026']):
        o += [R(16 + i * 92, 112, 84, 24, '#e3eefc' if i < 2 else SURF, 12, LINE), T(58 + i * 92, 128, c, 11.5, INK, 'middle')]
    tiles = [('#7fb3e8', 'photo', 'Campus tour', 'Approved'), ('#f2b56b', 'photo', 'Welcome talk', 'Approved'), ('#8fd1b5', 'video', 'Open house video', 'Rights note'),
             ('#c7a6e6', 'photo', 'Student panel', 'Approved'), ('#f19a9a', 'photo', 'Lab visit', 'Approved'), ('#a4c8a0', 'doc', 'Event program', 'Draft'),
             ('#e8c46b', 'photo', 'Family lunch', 'Approved'), ('#94b8d8', 'photo', 'Library steps', 'Approved')]
    for i, (c, kind, cap, st) in enumerate(tiles):
        x, y = 16 + (i % 4) * 154, 148 + (i // 4) * 124
        o += [R(x, y, 146, 86, c, 8)]
        if kind == 'photo':
            o += [f'<path d="M{x+14} {y+74}l34-36 24 24 16-14 46 26z" fill="#fff" opacity=".55"/>', f'<circle cx="{x+112}" cy="{y+24}" r="10" fill="#fff" opacity=".6"/>']
        elif kind == 'video':
            o += [f'<circle cx="{x+73}" cy="{y+43}" r="20" fill="#fff" opacity=".7"/>', f'<path d="M{x+67} {y+33}l16 10-16 10z" fill="{c}"/>']
        else:
            o += [R(x + 48, y + 12, 50, 62, '#fff', 4)] + [R(x + 56, y + 24 + k * 10, 34 - (k % 2) * 10, 4, '#cfd6e2', 2) for k in range(4)]
        o += [T(x + 2, y + 102, cap, 12, INK, w=600), T(x + 2, y + 117, ('eME tagged  ·  ' + st), 10.5, AMBER if st != 'Approved' else MUTE)]
    save('knowledge-media-database', o)


def invoice():
    o = frame('Invoice 1047', 'Alta Foods', '#008a17')
    o += [R(16, 66, 360, 320, SURF, 10, LINE), T(36, 100, 'INVOICE', 18, INK, w=700), T(36, 120, 'Green Leaf Landscaping', 12, MUTE),
          R(266, 82, 92, 26, '#fde8e8', 13), T(312, 100, '5 days late', 11.5, RED, 'middle', 600),
          T(36, 152, 'Bill to', 11, MUTE), T(36, 170, 'Alta Foods, 22 Main Street', 12.5, INK), T(250, 152, 'Due', 11, MUTE), T(250, 170, 'Nov 25, 2026', 12.5, INK),
          f'<path d="M36 190H356" stroke="{LINE}"/>']
    lines = [('Weekly lawn care, November', '4', '880.00'), ('Hedge trimming', '1', '420.00'), ('Leaf removal', '2', '360.00'), ('Mulch and planting', '1', '240.00')]
    for i, (d, q, a) in enumerate(lines):
        y = 212 + i * 26
        o += [T(36, y, d, 12.5, INK), T(270, y, q, 12.5, MUTE, 'end'), T(356, y, a, 12.5, INK, 'end')]
    o += [f'<path d="M36 312H356" stroke="{LINE}"/>', T(36, 340, 'Total', 14, INK, w=600), T(356, 340, '1,900.00', 16, INK, 'end', 700),
          T(36, 366, 'Pay online with the link in your email', 11, MUTE)]
    o += [R(392, 66, 232, 320, SURF, 10, LINE), f'<circle cx="416" cy="92" r="12" fill="{NAVY}"/>', T(416, 96, 'eME', 8, '#fff', 'middle', 700),
          T(436, 90, 'e-Sara', 13, INK, w=600), T(436, 106, 'Payment follow up', 11, MUTE)]
    steps = [('Invoice sent', 'Nov 11', GREEN), ('Viewed by customer', 'Nov 12', GREEN), ('Friendly reminder', 'Nov 26', GREEN), ('Second reminder', 'Dec 1, 9am', AMBER)]
    for i, (lab, d, c) in enumerate(steps):
        y = 136 + i * 40
        o += [f'<circle cx="414" cy="{y}" r="6" fill="{c}"/>', T(430, y + 4, lab, 12.5, INK), T(612, y + 4, d, 11, MUTE, 'end')]
        if i < 3: o.append(f'<path d="M414 {y+7}V{y+33}" stroke="{LINE}" stroke-width="2"/>')
    o += [R(404, 300, 208, 72, '#d9fdd3', 8), T(416, 320, 'Hi Alta Foods, a friendly', 11.5, INK), T(416, 337, 'reminder that invoice 1047', 11.5, INK), T(416, 354, 'is ready to pay online.', 11.5, INK)]
    save('finance-manager', o)


def tickets():
    o = frame('Help Desk', '126 open', '#6a4ce2')
    o += [R(0, 52, 240, 348, SURF, 0), f'<path d="M240 52V400" stroke="{LINE}"/>']
    rows = [('#4419  Billing question', 'Priya S.  ·  20 min', RED, True), ('#4421  Delivery status', 'Draft reply ready', AMBER, False),
            ('#4423  Password reset', 'Solved by eME', GREEN, False), ('#4424  Change my plan', 'Waiting for customer', GREY, False), ('#4426  Invoice copy', 'Solved by eME', GREEN, False)]
    for i, (t, s, c, on) in enumerate(rows):
        y = 52 + i * 62
        if on: o += [R(0, y, 240, 62, '#ece8fb', 0), R(0, y, 4, 62, '#6a4ce2', 0)]
        o += [f'<circle cx="22" cy="{y+24}" r="5" fill="{c}"/>', T(36, y + 28, t, 12.5, INK, w=600), T(36, y + 46, s, 11, MUTE), f'<path d="M0 {y+62}H240" stroke="{LINE}"/>']
    o += [T(260, 82, '#4419  Billing question', 15, INK, w=600), R(456, 68, 74, 22, '#fde8e8', 11), T(493, 83, 'High', 11, RED, 'middle', 600),
          T(260, 102, 'Priya S.  ·  Website chat  ·  Billing', 11.5, MUTE)]
    o += [R(260, 118, 300, 62, SURF, 10, LINE), T(274, 140, 'I was charged twice this month.', 12.5, INK), T(274, 158, 'Can you refund one of them?', 12.5, INK), T(548, 172, '10:02', 10, MUTE, 'end')]
    o += [R(304, 194, 320, 108, '#f3f0fd', 10, '#c9bdf3'), T(318, 214, 'Draft reply by e-Christopher', 11.5, '#6a4ce2', w=600),
          T(318, 236, 'Sorry about that, Priya. I can see two', 12.5, INK), T(318, 254, 'charges on Nov 3. The second one is', 12.5, INK), T(318, 272, 'refunded today, within 3 to 5 days.', 12.5, INK),
          R(304, 314, 96, 32, NAVY, 8), T(352, 335, 'Send', 12.5, '#fff', 'middle', 600), R(410, 314, 96, 32, SURF, 8, LINE), T(458, 335, 'Edit', 12.5, INK, 'middle')]
    o += [T(260, 378, 'Refund checked against invoice 2207', 11, MUTE)]
    save('help-desk-tickets', o)


def summary():
    o = frame('Weekly sales summary', 'from e-Pat', '#00b894')
    o += [R(16, 66, 608, 320, SURF, 10, LINE), T(36, 94, 'To: Pat O.', 12, MUTE), T(36, 112, 'Monday, November 30', 12, MUTE), f'<path d="M36 126H604" stroke="{LINE}"/>',
          T(36, 154, 'Good morning Pat, here is your week in short.', 15, INK, w=600)]
    kp = [('Revenue', '$312k', 'up 8%'), ('Orders', '2,104', 'up 5%'), ('Average order', '$148', 'up 3%')]
    for i, (k, v, d) in enumerate(kp):
        x = 36 + i * 190
        o += [R(x, 172, 178, 64, PAPER, 8), T(x + 14, 194, k, 11.5, MUTE), T(x + 14, 222, v, 20, INK, w=700), T(x + 164, 222, d, 11.5, GREEN, 'end', 600)]
    pts = [('Pro kits sold best, 42 more than last week.', GREEN), ('Refill packs slowed by 9%. A bundle offer could help.', AMBER),
           ('Saturday was the busiest day, from 11am to 2pm.', BLUE)]
    for i, (t, c) in enumerate(pts):
        y = 268 + i * 30
        o += [f'<circle cx="44" cy="{y-4}" r="4.5" fill="{c}"/>', T(58, y, t, 13, INK)]
    o += [T(36, 368, 'Reply to ask e-Pat a question about these numbers.', 11.5, MUTE)]
    save('product-sales-dashboard', o)


def one_system():
    o = frame('One eME system', 'everything connected', NAVY)
    cx, cy = 320, 226
    parts = [(120, 120, 'Website chat'), (520, 120, 'WhatsApp'), (90, 226, 'Staff app'), (550, 226, 'Dashboard'), (120, 332, 'Invoices'), (520, 332, 'Calendar')]
    for x, y, lab in parts:
        o += [f'<path d="M{x} {y}L{cx} {cy}" stroke="#9fb0cf" stroke-width="2.5"/>']
    for x, y, lab in parts:
        o += [R(x - 64, y - 20, 128, 40, SURF, 20, LINE), f'<circle cx="{x-44}" cy="{y}" r="6" fill="{GREEN}"/>', T(x - 32, y + 5, lab, 12.5, INK, w=600)]
    o += [f'<circle cx="{cx}" cy="{cy}" r="62" fill="{NAVY}"/>', T(cx, cy - 4, 'eME', 22, '#fff', 'middle', 700), T(cx, cy + 18, 'one server', 11.5, '#c9d3e6', 'middle')]
    o += [R(222, 366, 196, 24, '#e3f6e3', 12), T(320, 382, 'All 6 connections running', 11.5, GREEN, 'middle', 600)]
    save('broken-automations', o)


def checklist():
    o = frame('IT review checklist', 'Harbor Health', NAVY)
    items = [('Data stays on the client\'s own server', 'Self contained eME server'), ('Single sign on', 'Microsoft, Google or OAuth 2'),
             ('Open source license', 'LGPL, code on GitHub'), ('Runs on approved stack', 'Java, Docker, Linux'), ('People approve key actions', 'Approvals built in'),
             ('Backups and history', 'Files versioned in Git')]
    for i, (a, b) in enumerate(items):
        y = 70 + i * 50
        o += [R(16, y, 608, 42, SURF, 8, LINE), f'<circle cx="40" cy="{y+21}" r="10" fill="{GREEN}"/>',
              f'<path d="M35 {y+21}l4 4 7-8" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
              T(60, y + 26, esc(a), 13, INK, w=600), T(608, y + 26, b, 12, MUTE, 'end')]
    o += [R(16, 372, 160, 22, '#e3f6e3', 11), T(96, 387, '6 of 6 ready', 11.5, GREEN, 'middle', 600)]
    save('it-security-review', o)


def phones():
    o = frame('Branded apps', 'one per client', NAVY)
    brands = [('Harbor Coffee', '#7a4a2b', 'Orders today', '31'), ('Green Leaf', '#2f7d32', 'Jobs today', '12'), ('Cedar Clinic', '#00838f', 'Visits today', '64')]
    for i, (n, c, k, v) in enumerate(brands):
        x = 70 + i * 180
        o += [R(x, 66, 140, 318, '#0a1a33', 20), R(x + 6, 72, 128, 306, '#fff', 15), R(x + 6, 72, 128, 70, c, 15), R(x + 6, 120, 128, 22, c, 0),
              T(x + 70, 104, n, 13, '#fff', 'middle', 600), T(x + 70, 124, 'by your agency', 9.5, '#e8edf5', 'middle'),
              R(x + 16, 154, 108, 54, PAPER, 8), T(x + 26, 174, k, 10, MUTE), T(x + 26, 198, v, 19, INK, w=700)]
        for k2 in range(3):
            o += [R(x + 16, 220 + k2 * 40, 108, 32, PAPER, 6), f'<circle cx="{x+30}" cy="{236+k2*40}" r="5" fill="{c}"/>', R(x + 42, 232 + k2 * 40, 70 - k2 * 12, 7, '#cfd6e2', 3)]
        o += [R(x + 16, 344, 108, 24, c, 12), T(x + 70, 360, 'Ask eME', 10.5, '#fff', 'middle', 600)]
    save('white-label-mobile-app', o)


for f in (clinic, dispatch, media, invoice, tickets, summary, one_system, checklist, phones):
    f()
