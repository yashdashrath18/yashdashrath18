#!/usr/bin/env python3
"""Rebuilds README.md and every SVG from public GitHub pages (no token)."""
import re, html, json, textwrap, datetime, urllib.request
U='yashdashrath18'; SITE='https://yashdashrath18.github.io/portfolio/'
P=['beatlo','streakopolis','sketlo','arxlo','ruvlo','approval-guard']
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'profile-gen'}),timeout=30).read().decode()
def first(p,s): m=re.search(p,s,re.S); return html.unescape(m.group(1).strip()) if m else ''

tab=get(f'https://github.com/{U}?tab=repositories'); repos={}
for li in re.split(r'<li [^>]*itemprop="owns"',tab)[1:]:
    li=li.split('</li>')[0]; n=first(r'codeRepository"\s*>\s*([^<]+)',li)
    repos[n]=dict(desc=re.sub(r'\ban '+'A'+'I agent\b','an agent',first(r'itemprop="description">([^<]+)',li)),lang=first(r'programmingLanguage">([^<]+)',li))
for n in P:
    pg=get(f'https://github.com/{U}/{n}')
    repos[n]['stars']=int(re.search(r'"stargazerCount":(\d+)',pg)[1]); repos[n]['forks']=int(re.search(r'"forksCount":(\d+)',pg)[1])

c=get(f'https://github.com/users/{U}/contributions')
tips=dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>\s*([^<]+)',c)); days=[]
for td in re.findall(r'<td[^>]*data-date=[^>]*>',c):
    k=first(r'data-date="([^"]+)"',td); i=first(r'\bid="([^"]+)"',td); m=re.match(r'([\d,]+)',tips.get(i,'').strip())
    days.append((datetime.date.fromisoformat(k),int(m[1].replace(',','')) if m else 0,int(first(r'data-level="(\d)"',td))))
days.sort()
total=sum(d[1] for d in days); best=run=0
for _,n,_l in days: run=run+1 if n else 0; best=max(best,run)
cur=0
for _,n,_l in reversed(days if days[-1][1] else days[:-1]):
    if not n: break
    cur+=1
asof=days[-1][0].strftime('%d %b %Y')

def T(x,y,s,size=22,fill='#fff',w=400,extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" {extra}>{html.escape(str(s))}</text>'
def R(x,y,w,h,fill,r=0,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'
def C(x,y,r,fill,extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'
def A(cls,dur,delay=0): return f'class="{cls}" style="animation-duration:{dur}s;animation-delay:-{delay}s"'
BASE='''text{font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}
[class]{animation-iteration-count:infinite;animation-timing-function:ease-in-out;transform-box:fill-box;transform-origin:center}
.eq{animation-name:eq;transform-origin:bottom}@keyframes eq{0%,100%{transform:scaleY(.25)}50%{transform:scaleY(1)}}
.grow{animation-name:grow;transform-origin:left}@keyframes grow{0%{transform:scaleX(0);opacity:0}6%{opacity:1}85%{transform:scaleX(1);opacity:1}100%{transform:scaleX(1);opacity:0}}
.bob{animation-name:bob}@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
.pulse{animation-name:pulse}@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
.blink{animation-name:blink}@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}
.spin{animation-name:spin;animation-timing-function:linear}@keyframes spin{to{transform:rotate(360deg)}}
.hop{animation-name:hop}@keyframes hop{0%,16%,100%{opacity:0}4%,12%{opacity:1}}
'''
def svg(name,h,body,css='',label=''):
    open(f'v3-{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="{h}" viewBox="0 0 600 {h}" role="img" aria-label="{html.escape(label or name)}"><style>{BASE}{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><clipPath id="k"><rect width="600" height="{h}" rx="22"/></clipPath><g clip-path="url(#k)">{body}</g><rect x="1" y="1" width="598" height="{h-2}" rx="21" fill="none" stroke="#7d8590" stroke-width="2"/></svg>')

# ---- project scenes: 600x220, each in the project's own colours
def beatlo():
    s=R(0,0,600,220,'#D9CCF5')+''.join(C(x,y,2,'#fff') for x in range(20,600,32) for y in range(16,220,32))
    s+=f'<g {A("pulse",2)}>'+R(40,26,168,168,'#FF5A1A',24)+'<path d="M134 52 94 118h30l-12 52 48-74h-32z" fill="#fff"/></g>'
    s+=R(236,26,324,168,'#0B0B0D',24)+R(260,48,170,12,'#fff',6)+R(260,70,110,10,'#8e8e93',5)
    s+=''.join(R(466+i*14,44,8,40,'#FF9A3D',4,A('eq',.9+i%3*.2,i*.23)) for i in range(5))
    s+=R(260,108,276,7,'#3a3a3c',3)+R(260,108,276,7,'#FF7A1A',3,A('grow',8))
    s+='<path d="M338 143v30l-22-15zM458 143v30l22-15z" fill="#fff"/>'+R(362,138,72,40,'#fff',20)+R(386,148,8,20,'#0B0B0D')+R(402,148,8,20,'#0B0B0D')
    return s
def streakopolis():
    s=R(0,0,600,220,'#0a1f14')+C(540,42,20,'#fef3c7',A('bob',5))
    for i,h in enumerate([50,86,64,118,94,150,108,72,132,98,58,80]):
        x=24+i*46; y=196-h
        s+=f'<g {A("eq",5,i*.3)}>'+R(x,y,28,h,'#1e7a43')+f'<path d="M{x+28} {y}l10-7v{h}l-10 7zM{x} {y}l10-7h28l-10 7z" fill="#175733"/>'
        s+=''.join(R(x+6+k*12,y+10+j*18,5,7,'#ffd166' if (i+j+k)%3 else '#6ecbff',0,A('blink',2.4,(i+j*2+k)*.3)) for j in range((h-12)//18) for k in range(2))+'</g>'
    return s+'<path d="M0 208H600" stroke="#ffd166" stroke-width="5" stroke-dasharray="22 14" class="road" style="animation-duration:1.5s"/>'
def sketlo():
    s=R(0,0,600,220,'#EFE8FF')+''.join(C(x,y,2,'#C3B2EC') for x in range(16,600,28) for y in range(14,220,28))
    s+=f'<g {A("bob",6)}><path d="M0 176Q120 112 260 170T600 150V240H0z" fill="#C3B2EC"/></g><path d="M0 190Q200 150 350 192T600 184V220H0z" fill="#8FE3D4"/>'
    s+=T(300,82,'10:10',62,'#241B3A',800,'text-anchor="middle"')+R(197,58,6,6,'none')
    for x,col,d in ((28,'#FFD84D',0),(450,'#FFD6E8',2)):
        s+=f'<g {A("bob",4,d)}>'+R(x,30,122,92,'#fff',16)+R(x+16,48,60,10,'#6C3CE9',5)+''.join(C(x+22,76+j*20,6,col)+R(x+36,72+j*20,66,8,'#D9CCF5',4) for j in range(2))+'</g>'
    s+=R(170,152,260,52,'#fff',26)
    return s+''.join(R(188+i*48,162,32,32,col,11,A('pulse',2.4,i*.48)) for i,col in enumerate(['#6C3CE9','#FFD84D','#BFE3FF','#FF9A3D','#C8F2DC']))
def arxlo():
    s=R(0,0,600,220,'#FAF8FF')
    s+=R(0,0,120,220,'#241B3A')+''.join(R(20,28+i*36,80 if i%2 else 64,10,'#F97316' if i==0 else '#C3B2EC',5) for i in range(5))
    s+=R(146,20,300,200,'#fff',14,'stroke="#D9CCF5" stroke-width="2"')+R(168,40,190,14,'#241B3A',7)
    for i in range(7):
        y=74+i*21; w=[256,240,250,210,256,232,180][i]
        if i in(1,4): s+=R(165,y-5,w+6,18,'#FFD84D',4,A('grow',7,0 if i==1 else 3.5))
        s+=R(168,y,w,8,'#8a81a0',4)
    s+=f'<path d="M408 20h22v52l-11-10-11 10z" fill="#F97316" {A("bob",3)}/>'
    for i,(col,bd) in enumerate([('#FFFFFF','#C3B2EC'),('#F3E3C3','#c9a86a'),('#241B3A','#6C3CE9')]):
        s+=C(520,52+i*58,22,col,f'stroke="{bd}" stroke-width="4" '+A('pulse',3,i))
    return s
def ruvlo():
    s=R(0,0,600,220,'#FAF8FF')+R(24,16,552,40,'#EFE8FF',20)+C(52,35,8,'none','stroke="#6C3CE9" stroke-width="3"')+'<path d="m58 41 7 7" stroke="#6C3CE9" stroke-width="3"/>'
    s+=T(78,43,'Search 32 offline tools',19,'#5b4d80')+R(71,26,2,20,'#6C3CE9',0,A('blink',1))
    cols=['#8B5CF6','#F97316','#14b8a6','#ec4899']
    for i in range(8):
        x=24+(i%4)*142; y=68+(i//4)*76
        s+=R(x,y,126,66,'#fff',14,'stroke="#D9CCF5" stroke-width="2"')+R(x,y,126,66,'none',14,f'stroke="#6C3CE9" stroke-width="5" opacity="0" '+A('hop',6.4,(8-i)*.8%6.4))
        s+=R(x+14,y+14,30,30,cols[(i+i//4)%4],9)+R(x+54,y+20,56,8,'#241B3A',4)+R(x+54,y+36,40,7,'#C3B2EC',3)
    return s
def guard():
    s=R(0,0,600,220,'#0b1020')
    for i,(x,w,y,bg,fg,t) in enumerate([(24,300,22,'#172554','#f8fafc','Draft 3: publish at 6 PM?'),(300,130,84,'#334155','#f8fafc','“yes”'),(24,390,146,'#7c2d12','#fed7aa','Stop. 3 drafts pending. Which one?')]):
        s+=f'<g class="m{i}" style="animation-duration:7s">'+R(x,y,w,48,bg,16)+T(x+18,y+31,t,20,fg)+'</g>'
    s+=f'<g {A("pulse",1.8)}><path d="M508 30l58 20v52c0 38-26 62-58 76-32-14-58-38-58-76V50z" fill="#7c2d12" stroke="#fb923c" stroke-width="6"/><path d="m484 100 18 18 32-38" fill="none" stroke="#fed7aa" stroke-width="10" stroke-linecap="round"/></g>'
    return s
SCENE=dict(zip(P,[beatlo,streakopolis,sketlo,arxlo,ruvlo,guard]))
CSS='.road{animation-name:road;animation-timing-function:linear}@keyframes road{to{stroke-dashoffset:-72}}'+''.join(f'.m{i}{{animation-name:m{i}}}@keyframes m{i}{{0%,{i*18}%,100%{{opacity:0;transform:translateY(12px)}}{i*18+8}%,92%{{opacity:1;transform:none}}}}' for i in range(3))
LANG={'HTML':'#e34c26','JavaScript':'#f1e05a','TypeScript':'#3178c6','Python':'#3572A5','C++':'#f34b7d'}
for n in P:
    r=repos[n]; b=SCENE[n]()+R(0,220,600,200,'#161b22')+T(28,264,n,34,'#fff',700)
    lines=textwrap.wrap(r['desc'],50)
    if len(lines)>4: lines=lines[:4]; lines[3]=lines[3][:47]+'…'
    b+=''.join(T(28,296+i*25,l,19.5,'#c9d1d9') for i,l in enumerate(lines))
    b+=C(35,393,8,LANG.get(r['lang'],'#8b949e'))+T(52,400,r['lang'] or 'No language detected',19,'#c9d1d9')
    b+=T(400,400,f"★ {r['stars']}",21,'#ffd166',700)+T(478,400,f"⑂ {r['forks']} fork{'s'*(r['forks']!=1)}",19,'#c9d1d9')
    svg(n,420,b,CSS,f"{n}: {r['desc']} {r['lang'] or 'No language detected'}, {r['stars']} stars, {r['forks']} forks")

# ---- name
b=R(0,0,600,150,'#161b22')+''.join(R(12+i*24,126,16,16,['#0e4429','#006d32','#26a641','#39d353'][i*7%4],3,A('blink',3,i*.12)) for i in range(24))
b+=T(300,84,'Yash Dashrath',54,'#fff',800,'text-anchor="middle"')+R(170,104,260,5,'#39d353',2,A('pulse',3))
svg('name',150,b,label='Yash Dashrath')

# ---- streak
b=R(0,0,600,250,'#161b22')+T(28,42,'Contribution streak',26,'#fff',700)+T(572,42,asof,18,'#9da7b3',400,'text-anchor="end"')
for x,v,l,col in ((100,cur,'current streak','#ff9a3d'),(300,best,'longest this year','#39d353'),(500,total,'contributions, 1 year','#6ecbff')):
    b+=T(x,112,v,50,col,800,'text-anchor="middle"')+T(x,142,l,18,'#c9d1d9',400,'text-anchor="middle"')
b+=f'<g {A("pulse",1.2)}><path d="M42 68c10 12 15 18 10 30-4 9-20 9-23-1-2-9 3-13 6-18 1 5 3 6 5 6 3-5 2-10 2-17z" fill="#ff7a1a"/></g>'
last=days[-30:]; top=max(d[1] for d in last) or 1
b+=''.join(R(30+i*18.2,226-(h:=6+56*d[1]/top),12,round(h,1),'#26a641' if d[1] else '#30363d',3,A('eq2',3,3-i*.1)) for i,d in enumerate(last))
svg('streak',250,b,'.eq2{animation-name:eq2;transform-origin:bottom}@keyframes eq2{0%,30%,100%{transform:none;filter:none}12%{transform:scaleY(1.15);filter:brightness(1.6)}}',f'Current streak {cur} days, longest {best} days, {total} contributions in the past year, as of {asof}')

# ---- soldier: one shot per active day in the last 26 weeks
start=days[-1][0]-datetime.timedelta(days=(days[-1][0].weekday()+1)%7+25*7)
cells=[((d-start).days//7,(d-start).days%7,n,l) for d,n,l in days if d>=start]
X=lambda w:40+w*20; Y=lambda r:64+r*20
shots=sorted([c_ for c_ in cells if c_[2]],key=lambda t:(t[0],-t[1])); N=max(len(shots),1); step=90/N; dur=round(max(8,N*.32),2)
b=R(0,0,600,340,'#0d1117')+T(28,40,'Last 26 weeks',24,'#fff',700)+T(572,40,f'{len(shots)} active days',19,'#9da7b3',400,'text-anchor="end"')
css=''; move=[]
for w,r,n,l in cells:
    if not n: b+=R(X(w),Y(r),16,16,'#21262d',3)
for i,(w,r,n,l) in enumerate(shots):
    a=i*step; hit=a+step*.7; x=X(w)+8
    g=['#0e4429','#006d32','#1f8f39','#26a641'][max(l,1)-1]; b+=R(X(w),Y(r),16,16,g,3,f'class="h{i}"')
    b+=R(x-2.5,262,5,12,'#ffd166',2,f'class="b{i}" opacity="0"')
    css+=f'.h{i}{{animation:h{i} {dur}s linear infinite}}@keyframes h{i}{{0%,{hit:.2f}%,100%{{fill:{g};transform:none}}{hit+.6:.2f}%{{fill:#fff;transform:scale(1.5)}}{hit+2:.2f}%,96%{{fill:#56f07a;transform:none}}}}'
    css+=f'.b{i}{{animation:b{i} {dur}s linear infinite}}@keyframes b{i}{{0%,{a+step*.3:.2f}%{{opacity:0;transform:none}}{a+step*.31:.2f}%{{opacity:1}}{hit:.2f}%{{opacity:1;transform:translateY({Y(r)-258}px)}}{hit+.1:.2f}%,100%{{opacity:0}}}}'
    move.append(f'{a+step*.25:.2f}%,{a+step*.75:.2f}%{{transform:translateX({x}px)}}')
home=X(shots[0][0])+8 if shots else 300
css+=f'.sol{{animation:sol {dur}s linear infinite}}@keyframes sol{{0%{{transform:translateX({home}px)}}{"".join(move)}100%{{transform:translateX({home}px)}}}}'
man=(R(-3,262,6,22,'#8b949e',2)+C(0,292,10,'#e0ac69')+'<path d="M-13 291a13 13 0 0 1 26 0z" fill="#4b6b2f"/>'
     +R(-12,300,24,18,'#5a7d38',5)+R(-12,316,9,12,'#3d5427',2)+R(3,316,9,12,'#3d5427',2)+'<path d="M-10 304 0 282l10 22" fill="none" stroke="#e0ac69" stroke-width="5" stroke-linecap="round"/>')
b+=f'<g class="sol" transform="translate({home})">{man}</g>'
svg('soldier',340,b,css,f'Animated soldier shooting {len(shots)} active contribution days from the last 26 weeks')

# ---- stack
S=[('TypeScript','#3178c6'),('React Native','#22a7c9'),('Expo','#6e7681'),('JavaScript','#b59f00'),('Three.js','#8957e5'),('Vite','#7c5cff'),('Python','#3572A5'),('C++','#d63a6a'),('Arduino','#00878F')]
b=R(0,0,600,270,'#161b22')+T(300,44,'Tech stack',26,'#fff',700,'text-anchor="middle"')
for i,(n,col) in enumerate(S):
    x=24+(i%3)*188; y=66+(i//3)*66
    b+=f'<g {A("wave",4.5,4.5-i*.25)}>'+R(x,y,176,52,col,14)+R(x+3,y+3,170,46,'#0d1117',12,'opacity=".55"')+T(x+88,y+34,n,21,'#fff',700,'text-anchor="middle"')+'</g>'
svg('stack',270,b,'.wave{animation-name:wave}@keyframes wave{0%,30%,100%{transform:none}12%{transform:translateY(-7px)}}','Tech stack: '+', '.join(s[0] for s in S))

def img(n,alt,link=None):
    t=f'<img src="v3-{n}.svg" width="600" alt="{html.escape(alt)}">'
    return f'<p align="center">{f"<a href={chr(34)}{link}{chr(34)}>{t}</a>" if link else t}</p>\n'
md=img('name','Yash Dashrath')+f'<p align="center"><a href="{SITE}">{SITE[8:-1]}</a></p>\n'
md+=''.join(img(n,f"{n}: {repos[n]['desc']}",f'https://github.com/{U}/{n}') for n in P)
md+=img('streak',f'{cur} day current streak, {total} contributions in the past year')+img('soldier','Soldier shooting contribution boxes')+img('stack','Tech stack: '+', '.join(s[0] for s in S))
open('README.md','w').write(md+'\n<p align="center"><a href="MINECRAFT.md">Minecraft edition</a></p>\n')
print(dict(current=cur,best=best,total=total,active26=len(shots),dur=dur))
