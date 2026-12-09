"""Dashboard SVG helpers for the EME World site. Run from webapp/site/emeworld.
`python3 dash.py` regenerates overview/gallery/*.svg. Import it for new screens (see screens.py)."""
import math
INK,MUTED,GRID,SURF,BLUE,SOFT='#0b0b0b','#52514e','#e4e3df','#fcfcfb','#2a78d6','#cde2fb'
GOOD,WARN,SER,CRIT='#0ca30c','#fab219','#ec835a','#d03b3b'
def T(x,y,s,size=14,fill=INK,anchor='start',w=400): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{w}">{s}</text>'
def R(x,y,w,h,fill,rx=4,stroke='none'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'
def panel(x,y,w,h,title): return R(x,y,w,h,SURF,10,GRID)+T(x+14,y+24,title,14,INK,w=600)
CAT=['#257de0','#f47230','#00b894','#f2a600','#ee7fac']
AGE=['#84b9f3','#519ced','#257de0','#1757ac','#0e3d7e']
def arc(cx,cy,r,ri,a0,a1):
    p=lambda rad,a: f'{cx+rad*math.sin(a):.1f} {cy-rad*math.cos(a):.1f}'
    big=1 if a1-a0>math.pi else 0
    if ri: return f'M{p(r,a0)}A{r} {r} 0 {big} 1 {p(r,a1)}L{p(ri,a1)}A{ri} {ri} 0 {big} 0 {p(ri,a0)}Z'
    return f'M{cx} {cy}L{p(r,a0)}A{r} {r} 0 {big} 1 {p(r,a1)}Z'
def pie(cx,cy,r,ri,rows,colors,fmt,lx,ly,lw,gap=24,centre=None):
    tot=sum(v for _,v in rows); a=0; o=''
    for (l,v),c in zip(rows,colors):
        b=a+v/tot*2*math.pi
        o+=f'<path d="{arc(cx,cy,r,ri,a,b)}" fill="{c}" stroke="{SURF}" stroke-width="2"><title>{l}: {fmt(v)}</title></path>'; a=b
    if centre: o+=T(cx,cy+3,centre[0],18,INK,'middle',700)+T(cx,cy+19,centre[1],11,MUTED,'middle')
    for i,((l,v),c) in enumerate(zip(rows,colors)):
        y=ly+i*gap
        o+=R(lx,y-10,11,11,c,3)+T(lx+18,y,l,13,MUTED)+T(lx+lw,y,fmt(v),13,INK,'end',600)
    return o
def area(x,y,w,h,vals,labels,fmt,top,color):
    step=w/(len(vals)-1); pts=[(x+i*step,y+h-v/top*h) for i,v in enumerate(vals)]
    d='L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)
    return f'<path d="M{d}L{x+w} {y+h}L{x} {y+h}Z" fill="{color}" opacity=".18"/>'+line(x,y,w,h,vals,labels,fmt,top).replace(BLUE,color)
def stacked(x,y,w,h,series,labels,top):
    o=''.join(f'<path d="M{x} {y+h-g*h:.0f}H{x+w}" stroke="{GRID}"/>' for g in (0,.5,1))
    step=w/len(labels); bw=min(30,step-10)
    for i,l in enumerate(labels):
        bx=x+i*step+(step-bw)/2; base=y+h
        for (name,vals),c in zip(series,CAT):
            bh=vals[i]/top*h; base-=bh
            o+=f'<rect x="{bx:.1f}" y="{base+1:.1f}" width="{bw:.1f}" height="{bh-2:.1f}" rx="2" fill="{c}"><title>{l} {name}: {vals[i]:,}</title></rect>'
        o+=T(f'{bx+bw/2:.1f}',y+h+17,l,12,MUTED,'middle')+T(f'{bx+bw/2:.1f}',f'{base-6:.1f}',f'{sum(v[i] for _,v in series):,}',11,INK,'middle',600)
    return o
def gantt(x,y,w,rows,start,end,now):
    X=lambda h:x+84+(h-start)/(end-start)*(w-84)
    o=''
    for h in range(start,end+1,2):
        o+=f'<path d="M{X(h):.1f} {y}V{y+len(rows)*26}" stroke="{GRID}"/>'+T(f'{X(h):.1f}',y-7,f'{(h-1)%12+1}{"am" if h<12 else "pm"}',12,MUTED,'middle')
    col={'done':GOOD,'run':'#257de0','late':CRIT,'plan':'#b9b8b2'}
    for i,(name,a,b,state) in enumerate(rows):
        yy=y+i*26+5
        o+=T(x,yy+12,name,13,MUTED)+f'<rect x="{X(a):.1f}" y="{yy}" width="{X(b)-X(a):.1f}" height="16" rx="4" fill="{col[state]}"><title>{name}: {state}</title></rect>'
        if state=='late': o+=T(f'{X(b)+6:.1f}',yy+12,'Late',12,INK,w=600)
    o+=f'<path d="M{X(now):.1f} {y-2}V{y+len(rows)*26}" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>'+T(f'{X(now):.1f}',y+len(rows)*26+13,'Now',12,INK,'middle',600)
    lx=x
    for state,label in (('done','Done'),('run','On the road'),('late','Running late'),('plan','Planned')):
        o+=R(lx,y+len(rows)*26+20,11,11,col[state],3)+T(lx+17,y+len(rows)*26+30,label,12,MUTED); lx+=34+len(label)*7
        if lx>x+300: lx+=60
    return o
def heat(x,y,rows,cols,data):
    ramp=['#fbe3ec','#f6bdd2','#ee7fac','#a82f66']
    o=''.join(T(x+86+j*39,y,c,11,MUTED,'middle') for j,c in enumerate(cols))
    for i,(r,vals) in enumerate(zip(rows,data)):
        yy=y+10+i*32
        o+=T(x,yy+19,r,12,MUTED)
        for j,v in enumerate(vals):
            k=0 if v<=3 else 1 if v<=5 else 2 if v<=7 else 3
            o+=R(x+68+j*39,yy,36,29,ramp[k],5)+T(x+86+j*39,yy+19,v,13,'#fff' if k==3 else '#0b0b0b','middle',600)
    return o
def darken(name):
    f=f'overview/{name}.svg'; s=open(f).read()
    swap={'#f1f0ec':'#0d1117',SURF:'#171d26',GRID:'#2d3542',INK:'#efefef',MUTED:'#a2acb8','#6a4ce2':'#9887ef','#257de0':'#338ced','#f47230':'#e76624','#00b894':'#00a888','#f2a600':'#d28e05','#ee7fac':'#e24d8b'}
    import re
    s=re.sub('|'.join(swap),lambda m:swap[m[0]],s)
    open(f,'w').write(s)
def kpis(items,accent):
    o=''
    for i,(label,val,note) in enumerate(items):
        x=16+i*205
        o+=R(x,52,198,78,SURF,10,GRID)+R(x+14,52,40,4,accent,2)+T(x+14,74,label,13,MUTED)+T(x+14,103,val,26,w=600)+T(x+14,121,note,12,MUTED)
    return o
def columns(x,y,w,h,vals,labels,fmt,top):
    o=''; n=len(vals); step=w/n; bw=min(30,step-10); m=max(vals)
    for g in (0,.5,1): o+=f'<path d="M{x} {y+h-g*h:.0f}H{x+w}" stroke="{GRID}"/>'
    for i,(v,l) in enumerate(zip(vals,labels)):
        bh=v/top*h; bx=x+i*step+(step-bw)/2; by=y+h-bh
        o+=f'<path d="M{bx:.1f} {y+h}V{by+4:.1f}q0-4 4-4h{bw-8:.1f}q4 0 4 4V{y+h}z" fill="{BLUE}"><title>{l}: {fmt(v)}</title></path>'
        o+=T(f'{bx+bw/2:.1f}',y+h+17,l,12,MUTED,'middle')
        if v==m or i==n-1: o+=T(f'{bx+bw/2:.1f}',f'{by-6:.1f}',fmt(v),12,INK,'middle',600)
    return o
def hbars(x,y,w,rows,fmt,gap=30,lw=112):
    o=''; m=max(v for _,v in rows)
    for i,(l,v) in enumerate(rows):
        yy=y+i*gap; bw=max(8,v/m*(w-lw-56))
        o+=T(x,yy+11,l,13,MUTED)+f'<path d="M{x+lw} {yy}h{bw-4:.1f}q4 0 4 4v6q0 4-4 4h-{bw-4:.1f}z" fill="{BLUE}"><title>{l}: {fmt(v)}</title></path>'+T(f'{x+lw+bw+8:.1f}',yy+11,fmt(v),13,INK,w=600)
    return o
def line(x,y,w,h,vals,labels,fmt,top):
    step=w/(len(vals)-1); pts=[(x+i*step,y+h-v/top*h) for i,v in enumerate(vals)]
    o=''.join(f'<path d="M{x} {y+h-g*h:.0f}H{x+w}" stroke="{GRID}"/>' for g in (0,.5,1))
    o+='<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)+f'" fill="none" stroke="{BLUE}" stroke-width="2"/>'
    for i,((a,b),v,l) in enumerate(zip(pts,vals,labels)):
        o+=f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="{BLUE}" stroke="{SURF}" stroke-width="2"><title>{l}: {fmt(v)}</title></circle>'+T(f'{a:.1f}',y+h+17,l,12,MUTED,'middle')
    a,b=pts[-1]; b=min(b,pts[-2][1]); o+=T(f'{a:.1f}',f'{b-10:.1f}',fmt(vals[-1]),12,INK,'end',600)
    return o
def status(x,y,color,shape,label):
    d={'ok':f'<circle cx="{x+5}" cy="{y-4}" r="5" fill="{color}"/>','warn':f'<path d="M{x+5} {y-10}l6 11h-12z" fill="{color}"/>','bad':f'<rect x="{x}" y="{y-9}" width="10" height="10" fill="{color}"/>'}[shape]
    return d+T(x+17,y,label,13)
def table(x,y,cols,rows,head):
    o=''.join(T(x+c,y,h,12,MUTED) for c,h in zip(cols,head))
    for i,row in enumerate(rows):
        yy=y+26+i*26
        o+=f'<path d="M{x} {yy-17}H{x+cols[-1]+(76 if head[-1]!="Status" else 96)}" stroke="{GRID}"/>'
        for c,v in zip(cols,row):
            o+=status(x+c,yy,*v) if isinstance(v,tuple) else T(x+c,yy,v,13)
    return o
def dash(name,title,k,body,accent):
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="640" height="400" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif">'
      f'<title>{title}{"" if title.endswith("Dashboard") else " dashboard"} with sample data</title>'+R(0,0,640,400,'#f1f0ec',0)+T(16,33,title,19,w=600)+T(624,33,'Sample data',12,MUTED,'end')+kpis(k,accent)+body+'</svg>')
    open(f'overview/{name}.svg','w').write(svg)
money=lambda v:f'${v}k'; num=lambda v:f'{v:,}'; pct=lambda v:f'{v}%'
months=['Jun','Jul','Aug','Sep','Oct','Nov']

if __name__ == '__main__':

    dash('gallery/receivables','Accounts Receivable',[('Outstanding','$482k','across 214 invoices'),('Overdue','$96k','20% of outstanding'),('Days to pay','38','3 fewer than last month')],
     panel(16,142,300,242,'Outstanding by age')+pie(90,272,60,36,[('Current',386),('1 to 30',54),('31 to 60',27),('61 to 90',10),('90 plus',5)],AGE,money,166,222,134,26,('$482k','total'))+
     panel(328,142,296,242,'Largest overdue')+table(342,190,[0,114,200],[['Northwind','$31k','45 days'],['Harbor Co','$22k','38 days'],['Alta Foods','$18k','62 days'],['Brightline','$14k','33 days'],['Cedar Ltd','$11k','91 days']],['Customer','Amount','Late by']),'#257de0')

    dash('gallery/sales','Product Sales',[('Revenue, Nov','$1.24M','up 8% on October'),('Orders','8,310','up 5%'),('Average order','$149','up 3%')],
     panel(16,142,354,242,'Revenue by month')+columns(34,194,318,150,[890,940,1010,1080,1150,1240],months,lambda v:f'${v/1000:.2f}M',1300).replace(BLUE,'#00b894')+
     panel(382,142,242,242,'Share by product, Nov')+pie(503,228,54,0,[('Pro kit',412),('Starter',318),('Refills',264),('Service',156),('Other',90)],CAT,money,398,300,210,18),'#00b894')

    dash('gallery/tickets','Trouble Tickets',[('Open','126','18 high priority'),('First reply','42 min','target 60 min'),('Solved this week','311','up 12%')],
     panel(16,142,324,242,'Tickets opened by hour')+columns(34,194,288,150,[12,27,38,31,22,9],['8am','10am','12pm','2pm','4pm','6pm'],num,45).replace(BLUE,'#6a4ce2')+
     panel(352,142,272,242,'Open by category')+pie(488,226,52,30,[('Login',44),('Billing',31),('Delivery',24),('Hardware',17),('Other',10)],CAT,num,368,298,240,18,('126','open')),'#6a4ce2')

    dash('gallery/airline','Airline Delays',[('Flights today','642','38 cancelled or late 2h+'),('On time','78%','target 85%'),('Average delay','24 min','6 more than yesterday')],
     panel(16,142,324,242,'Delayed flights by hour')+columns(34,194,288,150,[8,14,19,26,41,33],['6am','9am','12pm','3pm','6pm','9pm'],num,45).replace(BLUE,'#6a4ce2')+
     panel(352,142,272,242,'Delays by cause')+pie(488,226,52,30,[('Weather',58),('Late inbound',41),('Crew',19),('Mechanical',14),('Air traffic',9)],CAT,num,368,298,240,18,('141','delays')),'#6a4ce2')

    dash('gallery/deliveries','Deliveries',[('Out today','1,482','across 64 routes'),('Delivered','1,107','75% complete'),('On time','94%','target 95%')],
     panel(16,142,608,242,'Route schedule today')+'<g transform="translate(0 0)">'+gantt(34,192,566,[('Route 02',7,11,'done'),('Route 07',8,14.5,'run'),('Route 12',9,15.5,'late'),('Route 31',10,16,'late'),('Route 44',13,17,'run'),('Route 50',15,19,'plan')],7,19,14)+'</g>','#008a17')

    dash('gallery/rideshare','Ride Share',[('Rides today','12,860','up 6% on last week'),('Drivers online','1,940','312 waiting'),('Average pickup','4.8 min','target 5 min')],
     panel(16,142,354,242,'Ride requests by type')+''.join(R(34+i*108,174,11,11,c,3)+T(52+i*108,184,n,12,MUTED) for i,(n,c) in enumerate(zip(['Standard','Shared','Premium'],CAT)))+
     stacked(34,208,318,140,[('Standard',[370,890,540,630,1030,800]),('Shared',[160,440,220,260,450,340]),('Premium',[90,150,140,160,240,200])],['6am','8am','11am','2pm','5pm','8pm'],1900)+
     panel(382,142,242,242,'Pickup wait, minutes')+heat(396,188,['Airport','Downtown','Stadium','North','Harbor'],['8am','12pm','5pm','8pm'],[[7,6,9,8],[5,4,8,6],[3,3,5,9],[4,3,6,4],[2,3,4,3]]),'#ee7fac')

    darken('gallery/airline')
    darken('gallery/tickets')
