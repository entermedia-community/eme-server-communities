"""Visitors -> Operations Dashboard -> Employees graphic (overview/eme-salesbot-connect.svg). Run from webapp/site/emeworld. Bump ?v= on the <img> in index.html after changes."""
import re
logo=open('overview/eme-logo-circle.svg').read()
inner=logo[logo.index('<defs>'):logo.rindex('</svg>')]
inner=re.sub(r'id="(\w+)"',r'id="lg-\1"',inner).replace('url(#','url(#lg-')
o=[]
a=o.append
def t(x,y,s,size=14,fill='#0a1a33',anchor='start',weight=400):
    a(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def r(x,y,w,h,rx=8,fill='#fff',stroke='none',sw=1.5):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def line(d,start=False):
    s=' marker-start="url(#ah)"' if start else ''
    a(f'<path d="{d}" fill="none" stroke="#3d5078" stroke-width="2.5" stroke-dasharray="7 6" marker-end="url(#ah)"{s}/>')
W=1120
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 620" width="{W}" height="620" role="img" aria-labelledby="ct cd" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">')
a('<title id="ct">Visitors reach your employees through the operations dashboard</title>')
a('<desc id="cd">Visitors on WhatsApp or a website chat pop up flow into the operations dashboard, a live inbox showing each chat, who it went to and what eME did. Work goes to employees by role: Mike in Sales, Christopher in Support and Sara in Accounting, each with their own eME.</desc>')
a('<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#3d5078"/></marker></defs>')
r(0,0,W,620,20,'#f7f6f4')
t(150,40,'Visitors',20,anchor='middle',weight=600); t(612,40,'Operations Dashboard',20,anchor='middle',weight=600); t(1000,40,'Employees',20,anchor='middle',weight=600)
# phone with WhatsApp chat
r(62,60,176,300,28,'#0a1a33'); r(70,68,160,284,21,'#efeae2')
a('<path d="M70 118V89a21 21 0 0 1 21-21h118a21 21 0 0 1 21 21v29z" fill="#008069"/>')
a('<circle cx="94" cy="95" r="12" fill="#dfe5e7"/>'); t(114,100,'WhatsApp',14,'#fff',weight=600)
r(90,132,130,46,9,'#d9fdd3'); t(100,151,'Do you deliver',12); t(100,168,'on Saturdays?',12)
r(80,188,130,46,9,'#fff'); t(90,207,'Yes, from 9',12); t(90,224,'to 1.',12)
r(90,244,130,46,9,'#d9fdd3'); t(100,263,'Two gift boxes,',12); t(100,280,'please.',12)
r(80,310,140,28,14,'#fff'); t(94,329,'Message',12,'#8696a0')
t(150,384,'WhatsApp',14,'#5d6a82','middle')
# browser with pop up chat
r(24,404,252,172,12,'#fff','#d3d6dc'); a('<path d="M24 432H276" stroke="#d3d6dc"/>')
for x in (40,54,68): a(f'<circle cx="{x}" cy="418" r="4" fill="#b4bfd3"/>')
r(84,411,176,14,7,'#e7e6e3')
for y,w in ((450,90),(466,70),(482,82),(498,56)): r(40,y,w,7,3.5,'#e1e6ef')
r(146,444,118,120,10,'#fff','#0a1a33')
a('<path d="M146 468V454a10 10 0 0 1 10-10h98a10 10 0 0 1 10 10v14z" fill="#0a1a33"/>'); t(156,461,'Ask us anything',11,'#fff')
r(154,476,84,22,9,'#e1e6ef'); t(162,491,'Hi! Need help?',10)
r(172,504,84,22,9,'#0a1a33'); t(180,519,'Book a time',10,'#fff')
r(154,536,102,20,10,'#fff','#d3d6dc'); t(164,550,'Message',10,'#8696a0')
t(150,598,'Website chat pop up',14,'#5d6a82','middle')
# visitors straight to the dashboard
line('M246 210C320 210 330 262 392 268')
line('M282 490C350 490 340 330 392 326')
# tablet running the operations dashboard: a live inbox of the chats coming in
X=400
WA,WEB,GO,MUTE='#008069','#3d5078','#3C5B00','#5d6a82'
r(X,130,424,336,28,'#0a1a33'); r(X+14,144,396,308,14,'#fff')
a(f'<circle cx="{X+7}" cy="298" r="3" fill="{MUTE}"/>')
a(f'<svg x="{X+28}" y="156" width="28" height="26" viewBox="0 0 740 680">{inner}</svg>')
t(X+64,175,'Live chats',16,weight=600)
r(X+330,160,62,22,11,GO); a(f'<circle cx="{X+344}" cy="171" r="4" fill="#b8e986"/>'); t(X+369,175,'Live',11,'#fff','middle',600)
a(f'<path d="M{X+14} 192H{X+410}" stroke="#e1e6ef"/>')
for i,(v,lab) in enumerate((('12','Open chats'),('1m 40s','Avg first reply'),('86%','Answered by eME'))):
    x=X+30+i*124
    r(x,202,116,44,9,'#f3f5f9'); t(x+12,222,v,16,weight=700); t(x+12,238,lab,10,MUTE)
def badge(cx,cy,c):
    a(f'<circle cx="{cx}" cy="{cy}" r="10" fill="{c}"/><path d="M{cx-5} {cy-4}h10v6h-6l-4 3z" fill="#fff"/>')
rows=(('Do you deliver on Saturdays?',WA,'WhatsApp  ·  Support','eME replied',GO),
      ('Two gift boxes, please.',WA,'WhatsApp  ·  Sales','Order drafted',WEB),
      ('Book a time',WEB,'Website  ·  Sales','Booked 2pm',WEB),
      ('Is invoice 1042 paid?',WEB,'Website  ·  Accounting','Paid',GO))
for i,(q,c,src,st,sc) in enumerate(rows):
    y=256+i*47
    r(X+30,y,214,41,8,'#eef7f3' if i==0 else '#f3f5f9')
    badge(X+46,y+20,c)
    t(X+62,y+17,q,11,weight=600); t(X+62,y+33,src,9.5,MUTE)
    t(X+236,y+33,st,9.5,sc,'end',600)
# chats per hour (single series, title names it)
t(X+262,268,'CHATS TODAY',10,MUTE,weight=600)
vals=[3,5,9,12,8,10,14,11,7]; x0,w,base,h=X+262,130,344,58
pts=[(x0+i*w/(len(vals)-1), base-v/14*h) for i,v in enumerate(vals)]
d='M'+' L'.join(f'{px:.1f} {py:.1f}' for px,py in pts)
a(f'<path d="{d} L{x0+w} {base} L{x0} {base}Z" fill="{WEB}" fill-opacity=".14"/>')
a(f'<path d="{d}" fill="none" stroke="{WEB}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
a(f'<circle cx="{pts[6][0]:.1f}" cy="{pts[6][1]:.1f}" r="4" fill="{WEB}" stroke="#fff" stroke-width="2"/>')
a(f'<path d="M{x0} {base}H{x0+w}" stroke="#d3d6dc"/>'); t(x0,358,'8am',9,MUTE); t(x0+w,358,'6pm',9,MUTE,'end')
# chats by channel
t(X+262,382,'BY CHANNEL',10,MUTE,weight=600)
r(X+262,392,82,10,4,WA); r(X+346,392,46,10,4,WEB)
a(f'<circle cx="{X+266}" cy="420" r="4" fill="{WA}"/>'); t(X+276,424,'WhatsApp  64%',10)
a(f'<circle cx="{X+266}" cy="438" r="4" fill="{WEB}"/>'); t(X+276,442,'Website  36%',10)
t(612,494,'In the browser and on tablets',14,'#5d6a82','middle')
# employees by role, each with their eME listening (arrows and curves face left)
for y,role,who in ((170,'Sales','Mike R. with eMike'),(298,'Support','Christopher B. with eChristopher'),(426,'Accounting','Sara L. with eSara')):
    cx=1000
    line(f'M{cx-62} {y}L830 {298+(y-298)*0.35:.0f}')
    a(f'<circle cx="{cx}" cy="{y}" r="32" fill="#e1e6ef"/>')
    a(f'<g fill="none" stroke="#0a1a33" stroke-width="2.5" stroke-linecap="round"><circle cx="{cx}" cy="{y-5}" r="10"/><path d="M{cx-17} {y+22}a17 15 0 0 1 34 0"/></g>')
    a(f'<g fill="none" stroke="#3C5B00" stroke-width="2.5" stroke-linecap="round"><path d="M{cx-36} {y-14}q-8 12 0 24"/><path d="M{cx-44} {y-20}q-13 18 0 36"/></g>')
    t(cx,y+54,role,15,anchor='middle',weight=600); t(cx,y+71,who,11,'#5d6a82','middle')
a('</svg>')
open('overview/eme-salesbot-connect.svg','w').write('\n'.join(o)+'\n')
