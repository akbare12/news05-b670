from PIL import Image, ImageDraw, ImageFont
import textwrap, math, random
W=1024; img=Image.new('RGB',(W,W),(246,241,230)); d=ImageDraw.Draw(img)
F=lambda s,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def wrap(t,x,y,w,f,fill,lh=None,maxl=9):
    lh=lh or f.size+3; words=t.split(); lines=[]; cur=''
    for wd in words:
        s=(cur+' '+wd).strip()
        if d.textlength(s,font=f)<=w: cur=s
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    for i,l in enumerate(lines[:maxl]): d.text((x,y+i*lh),l,font=f,fill=fill)
    return y+min(len(lines),maxl)*lh
def pill(x,y,t,c):
    w=d.textlength(t,font=FB(9))+12; d.rounded_rectangle([x,y,x+w,y+16],8,fill=c); d.text((x+6,y+3),t,font=FB(9),fill=(255,255,255)); return x+w
# masthead dark teal (distinct macro)
d.rectangle([0,0,W,94],fill=(13,42,54)); d.rectangle([0,94,W,114],fill=(178,34,34))
d.text((18,8),'THE DAILY RECORD',font=F(34,True),fill=(255,244,214))
d.text((18,50),'Saturday 5 December 2026',font=F(27,True),fill=(255,255,255))
d.text((700,14),'WORLD EDITION',font=FB(16),fill=(255,209,102)); d.text((700,40),'31 stories  •  13 pictured',font=FB(14),fill=(220,235,240))
d.text((14,98),'LIVE WIRE  •  GAMBIA VOTES  •  KYIV BARRAGE  •  HORMUZ INCIDENTS  •  FUJIAN TUNNEL FIRE',font=FB(12),fill=(255,255,255))
# KPI vertical right column
d.rectangle([872,114,1024,884],fill=(24,58,72))
d.text((884,122),'KEY',font=FB(15),fill=(255,209,102)); d.text((884,142),'NUMBERS',font=FB(15),fill=(255,209,102))
kpis=[('1.15M','Gambia voters'),('26','Fujian deaths'),('123','drones over Kyiv'),('25','cruise missiles'),('4','killed Kyiv/Kaniv'),('5 + ~30','Reko Diq dead/hostages'),('1961','last US military execution'),('3rd','night over Riyadh')]
y=172
for v,l in kpis:
    d.text((884,y),v,font=FB(24),fill=(255,255,255)); y=wrap(l,884,y+28,128,FB(11),(200,225,232),13,2)+10
    d.line([884,y-4,1010,y-4],fill=(90,140,155),width=1)
def scene(x,y,w,h,i):
    cols=[(240,140,60),(70,150,90),(80,90,140),(190,80,70),(120,110,160),(60,140,170),(170,120,60),(240,180,40),(90,90,90),(150,90,140),(60,120,180),(200,90,90),(80,160,140)]
    c=cols[i%len(cols)]; d.rectangle([x,y,x+w,y+h],fill=c)
    random.seed(i*7+3)
    d.ellipse([x+w-52,y+8,x+w-18,y+42],fill=(255,230,150))
    for k in range(5):
        bx=x+10+k*(w//5); bh=random.randint(h//3,h-18)
        d.rectangle([bx,y+h-bh,bx+w//7,y+h],fill=(30,40,55))
        for wy in range(y+h-bh+6,y+h-6,12): d.rectangle([bx+4,wy,bx+10,wy+5],fill=(255,225,130))
    d.polygon([(x,y+h),(x+w//2,y+h-22),(x+w,y+h)],fill=(20,30,40))
heroes=[
 ('1','CHINA • DISASTER','Fujian tunnel truck fire kills 26','A truck fire inside a tunnel left 26 people dead.','CONFIRMED',(178,34,34)),
 ('2','GAMBIA • ELECTION','Gambia votes as Barrow seeks third term','1.15M voters cast marbles among 7 candidates.','CONFIRMED',(178,34,34)),
 ('3','UKRAINE • WAR','Russian barrage hits Kyiv and Kaniv','123 drones and 25 cruise missiles; 4 killed overnight.','CONFIRMED',(178,34,34))]
x=12
for i,(n,k,h,b,lab,c) in enumerate(heroes):
    d.rectangle([x,122,x+276,362],fill=(255,255,255),outline=(180,170,150))
    scene(x+6,128,264,92,i)
    d.ellipse([x+10,226,x+38,254],fill=(178,34,34)); d.text((x+18,231),n,font=FB(15),fill=(255,255,255))
    d.text((x+44,230),k,font=FB(10),fill=(120,90,40)); pill(x+190,228,lab,c)
    yy=wrap(h,x+10,258,256,FB(19),(20,25,35),22,3)
    wrap('WHY: '+b,x+10,yy+2,256,F(12),(70,70,70),15,3)
    x+=284
small=[
 ('4','SAUDI • DEFENCE','Houthi missile downed over Riyadh','Third night of attacks reported.','REPORTED'),
 ('5','USA • MILITARY','Fort Hood execution set for 1pm CST','Hasan firing squad scheduled today.','CONFIRMED'),
 ('6','HORMUZ • AIR','US F-16 down off Oman','Pilot ejected, rescued by drone boat.','CLAIM'),
 ('7','PAKISTAN • ATTACK','Reko Diq mine attack','5 killed; ~24–30 hostages reported.','REPORTED'),
 ('8','MARKETS • CRYPTO','Bitcoin falls below $50k','Intraday range about $41–45k.','REPORTED'),
 ('9','UKRAINE • POWER','All-day power cuts across Ukraine','Grid strikes forced nationwide cuts.','CONFIRMED'),
 ('10','QATAR • DIPLOMACY','Doha Forum opens','Iran–US stalemate in focus.','REPORTED'),
 ('11','UAE • SHIPPING','Tankers hit off Fujairah','Fires reported near Hormuz.','REPORTED'),
 ('12','RUSSIA • BLAST','Sarov explosion kills 5','Radiation reported normal.','REPORTED'),
 ('13','USA • POLITICS','Waltz named press secretary','White House role reported.','REPORTED')]
for i,(n,k,h,b,lab) in enumerate(small):
    cx=12+(i%5)*172; cy=370+(i//5)*132
    d.rectangle([cx,cy,cx+164,cy+124],fill=(255,255,255),outline=(190,180,160))
    scene(cx+4,cy+4,156,36,i+3)
    d.ellipse([cx+5,cy+43,cx+27,cy+65],fill=(13,42,54)); d.text((cx+9 if len(n)<2 else cx+7,cy+47),n,font=FB(11),fill=(255,255,255))
    d.text((cx+30,cy+46),k,font=FB(8),fill=(130,95,40))
    yy=wrap(h,cx+7,cy+67,150,FB(11),(20,25,35),13,2)
    wrap(b,cx+7,yy+1,150,F(9),(80,80,80),11,1)
    pill(cx+7,cy+105,lab,(178,34,34) if lab=='CONFIRMED' else (190,120,30) if lab=='REPORTED' else (110,80,160))
# map bottom-left + ALSO light right
d.rectangle([12,642,428,884],fill=(214,232,238),outline=(150,170,180))
d.text((22,650),'WORLD MAP — PIN = STORY NUMBER',font=FB(12),fill=(13,42,54))
for (mx,my,mw,mh) in [(35,700,110,55),(160,690,90,45),(255,695,130,60),(285,765,70,45),(70,775,55,60),(180,760,60,40)]:
    d.ellipse([mx,my,mx+mw,my+mh],fill=(120,175,120))
pins=[(330,715,'1'),(165,755,'2'),(238,708,'3'),(262,738,'4'),(65,718,'5'),(292,752,'6'),(312,730,'7'),(205,800,'8'),(222,700,'9'),(275,760,'10'),(300,770,'11'),(255,695,'12'),(100,712,'13')]
for px,py,n in pins:
    d.ellipse([px-10,py-10,px+10,py+10],fill=(178,34,34),outline=(255,255,255)); d.text((px-(7 if len(n)>1 else 3),py-6),n,font=FB(10),fill=(255,255,255))
d.text((22,852),'Pins match numbered cards above.',font=F(11),fill=(60,80,90))
d.rectangle([436,642,864,884],fill=(255,250,235),outline=(190,180,160))
d.text((446,650),'ALSO TODAY',font=FB(15),fill=(13,42,54))
also=['14 Hezbollah protest campaign — REPORTED','15 Artex hackers claim; China denies — CLAIM','16 Farasan pier hit, limited damage — REPORTED','17 Kaniv dam hit, traffic closed — CLAIM','18 Gambia votes cast with marbles — CONFIRMED','19 Seven candidates on Gambia ballot — CONFIRMED','20 Drone boat rescued F-16 pilot — REPORTED','21 950+ secured at Reko Diq — REPORTED','22 Quantum/AI fears hit Bitcoin — REPORTED','23 Araghchi at Doha Forum — REPORTED','24 Sarov radiation normal — REPORTED','25 Hormuz cause disputed — CLAIM','26 First US military execution since 1961 — CONFIRMED','27 Hasan killed 13 in 2009 — CONFIRMED','28 Barrow seeks third term — CONFIRMED','29 Bolton 6 months prison, 4 Dec — CONFIRMED','30 US jobs −6,000 in Nov, 4 Dec — CONFIRMED','31 Tunisia migrants 23 dead, 4 Dec — CONFIRMED']
for i,t in enumerate(also):
    cx=446+(i//9)*214; cy=674+(i%9)*23
    wrap(t,cx,cy,206,F(10),(40,45,55),11,2)
d.rectangle([12,892,864,1012],fill=(13,42,54))
d.text((22,900),'DATE CHECK',font=FB(14),fill=(255,209,102))
wrap('Bolton sentence, US jobs −6,000 and Tunisia 23 dead are 4 December finals — kept out of today’s leads.',22,922,820,FB(13),(255,255,255),16,2)
wrap('Hormuz F-16 cause and Kaniv dam damage remain CLAIM, not settled fact. Sources: wire reports and cross-checked aggregators, 5 Dec.',22,956,820,F(12),(210,228,235),15,2)
d.text((22,990),'Legend: red = CONFIRMED  •  amber = REPORTED  •  purple = CLAIM',font=FB(11),fill=(255,209,102))
d.rectangle([872,892,1024,1012],fill=(178,34,34)); wrap('5 DEC 2026',884,910,128,FB(18),(255,255,255),21,2); wrap('Saturday edition',884,958,128,F(12),(255,230,220),15,2)
img.save('entry.png'); print('saved')
