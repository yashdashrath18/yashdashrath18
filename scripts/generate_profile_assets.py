#!/usr/bin/env python3
"""Generate repo-owned ONE TAKE profile assets. No network, no private data."""
import json, math
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".github" / "one-take"
DATA = json.loads((ROOT / "data" / "profile.json").read_text())

THEMES = {
    "day": dict(bg="#F4EFE6", panel="#FFFDF7", ink="#111111", muted="#5B564C", accent="#E5483A", accent2="#146B4A", line="#111111", chip="#111111", chip_text="#F4EFE6", frame="#E7DFD0"),
    "night": dict(bg="#0B0D10", panel="#14181D", ink="#F4EFE6", muted="#A8B0B8", accent="#FF5A4E", accent2="#37D99A", line="#F4EFE6", chip="#F4EFE6", chip_text="#0B0D10", frame="#232A31"),
}
FONT = "Inter, Arial, Helvetica, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

def svg(w,h,body,title,desc):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>
{body}</svg>\n'''

def sprockets(t,x0=28,y=24,n=18,vertical=False):
    out=[]
    for i in range(n):
        x=x0 if vertical else x0+i*64
        y=y+i*28 if vertical else y
        out.append(f'<rect x="{x}" y="{y}" width="30" height="12" rx="6" fill="{t["bg"]}" opacity=".9"/>')
    return ''.join(out)

def aperture(t,cx=940,cy=275,r=150):
    blades=[]
    for i in range(8):
        a=math.radians(i*45)
        x1=cx+math.cos(a)*r; y1=cy+math.sin(a)*r
        x2=cx+math.cos(a+1.15)*r*.48; y2=cy+math.sin(a+1.15)*r*.48
        blades.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{t["ink"]}" stroke-width="3" opacity=".55"/>')
    return f'''<g>
<circle cx="{cx}" cy="{cy}" r="{r+28}" fill="none" stroke="{t['line']}" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="{t['panel']}" stroke="{t['line']}" stroke-width="4"/>
<g>{''.join(blades)}<animateTransform attributeName="transform" type="rotate" from="-16 {cx} {cy}" to="0 {cx} {cy}" dur="2.8s" fill="freeze"/></g>
<circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{t['accent']}" stroke-width="10"/>
<circle cx="{cx}" cy="{cy}" r="38" fill="{t['accent2']}"/>
<text x="{cx}" y="{cy+r+58}" text-anchor="middle" font-family="{MONO}" font-size="24" letter-spacing="4" fill="{t['muted']}">FOCUS LOCKED</text>
</g>'''

def hero(mode):
    t=THEMES[mode]; label="DAY SHOOT" if mode=="day" else "NIGHT SHOOT"
    brackets=''.join([
      f'<path d="M54 150 V84 H128" fill="none" stroke="{t["accent"]}" stroke-width="8"/>',
      f'<path d="M1072 84 H1146 V150" fill="none" stroke="{t["accent"]}" stroke-width="8"/>',
      f'<path d="M54 410 V476 H128" fill="none" stroke="{t["accent"]}" stroke-width="8"/>',
      f'<path d="M1072 476 H1146 V410" fill="none" stroke="{t["accent"]}" stroke-width="8"/>'])
    body=f'''<rect width="1200" height="560" fill="{t['bg']}"/>
<rect x="24" y="24" width="1152" height="512" rx="28" fill="{t['panel']}" stroke="{t['line']}" stroke-width="3"/>
{sprockets(t,52,42,17)}
<g>{brackets}<animateTransform attributeName="transform" type="scale" from="1.035" to="1" dur="2.4s" fill="freeze"/></g>
<circle cx="92" cy="112" r="11" fill="{t['accent']}"/>
<text x="116" y="121" font-family="{MONO}" font-size="25" letter-spacing="4" fill="{t['ink']}">REC · {label}</text>
<text x="690" y="121" text-anchor="end" font-family="{MONO}" font-size="25" fill="{t['muted']}">00:00:04:00</text>
<text x="92" y="218" font-family="{MONO}" font-size="27" letter-spacing="6" fill="{t['accent2']}">ONE TAKE · NO CUTS</text>
<text x="88" y="292" font-family="{FONT}" font-size="82" font-weight="900" letter-spacing="-2" fill="{t['ink']}">YASH</text>
<text x="88" y="372" font-family="{FONT}" font-size="82" font-weight="900" letter-spacing="-2" fill="{t['ink']}">DASHRATH</text>
<text x="92" y="426" font-family="{FONT}" font-size="34" font-weight="700" fill="{t['ink']}">I build offline-first apps &amp; games.</text>
<text x="150" y="472" font-family="{FONT}" font-size="27" fill="{t['muted']}">18 builds · Founder, Yash MediaWorks · Pune</text>
{aperture(t)}
<rect x="24" y="24" width="1152" height="512" rx="28" fill="{t['accent']}" opacity="0"><animate attributeName="opacity" values="0.16;0" dur="1.6s" fill="freeze"/></rect>'''
    return svg(1200,560,body,f"Yash Dashrath, ONE TAKE {label.lower()}","Viewfinder poster. Yash Dashrath builds offline-first apps and games. 18 builds. Founder of Yash MediaWorks, Pune.")

def call_sheet(mode):
    t=THEMES[mode]; now=datetime.now(ZoneInfo("Asia/Kolkata")); date=now.strftime("%d %b %Y").upper()
    rows=[("PRODUCTION","YASH DASHRATH / ONE TAKE"),("DATE",date+" · PUNE, IST"),("CAMERA A","18 OFFLINE-FIRST BUILDS"),("CURRENT FRAME","HARVEST LANE 3D · PRIVATE"),("CAMERA B","YASH MEDIAWORKS"),("STATUS","OPEN TO INTERNSHIPS + CLIENTS")]
    y=150; out=[]
    for k,v in rows:
        out.append(f'<text x="72" y="{y}" font-family="{MONO}" font-size="23" letter-spacing="3" fill="{t["muted"]}">{k}</text><text x="430" y="{y}" font-family="{FONT}" font-size="29" font-weight="800" fill="{t["ink"]}">{escape(v)}</text><line x1="72" y1="{y+24}" x2="1128" y2="{y+24}" stroke="{t["frame"]}" stroke-width="3"/>'); y+=62
    body=f'''<rect width="1200" height="560" fill="{t['bg']}"/><rect x="24" y="24" width="1152" height="512" rx="28" fill="{t['panel']}" stroke="{t['line']}" stroke-width="3"/>
<rect x="72" y="62" width="250" height="48" rx="24" fill="{t['chip']}"/><text x="197" y="94" text-anchor="middle" font-family="{MONO}" font-size="24" letter-spacing="4" fill="{t['chip_text']}">CALL SHEET</text>
<text x="1128" y="94" text-anchor="end" font-family="{MONO}" font-size="24" fill="{t['accent']}">SHOT 01</text>{''.join(out)}'''
    return svg(1200,560,body,"ONE TAKE call sheet",f"Call sheet dated {date}. 18 offline-first builds. Harvest Lane 3D private. Yash MediaWorks is camera B. Open to internships and clients.")

def contact_sheet(mode):
    t=THEMES[mode]; builds=DATA["builds"]; cells=[]
    colors=["#E5483A","#146B4A","#F2B705","#3157D5","#7C3AED","#0E7490"]
    for i,name in enumerate(builds):
        col=i%6; row=i//6; x=56+col*184; y=132+row*150; c=colors[i%len(colors)]
        short=name.replace(" Simulator","").replace("Habit Tracker","Habit").replace("Expense Log","Expense").replace("Art and Design","Art+Design")
        cells.append(f'''<g><rect x="{x}" y="{y}" width="164" height="126" rx="16" fill="{t['frame']}" stroke="{t['line']}" stroke-width="2"/>
<circle cx="{x+82}" cy="{y+48}" r="27" fill="{c}"/><text x="{x+82}" y="{y+58}" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="900" fill="#fff">{escape(name[0])}</text>
<text x="{x+82}" y="{y+102}" text-anchor="middle" font-family="{FONT}" font-size="21" font-weight="800" fill="{t['ink']}">{escape(short)}</text>
<text x="{x+14}" y="{y+24}" font-family="{MONO}" font-size="17" fill="{t['muted']}">{i+1:02d}</text></g>''')
    body=f'''<rect width="1200" height="620" fill="{t['bg']}"/><rect x="24" y="24" width="1152" height="572" rx="28" fill="{t['panel']}" stroke="{t['line']}" stroke-width="3"/>
{sprockets(t,52,42,17)}
<text x="72" y="108" font-family="{MONO}" font-size="27" letter-spacing="5" fill="{t['accent']}">SHOT 02 · CONTACT SHEET</text>
<text x="1128" y="108" text-anchor="end" font-family="{FONT}" font-size="30" font-weight="900" fill="{t['ink']}">18 BUILDS</text>{''.join(cells)}'''
    return svg(1200,620,body,"Contact sheet of 18 builds","Eighteen numbered film frames naming Yash Dashrath's offline-first apps and games.")

POSTERS={
 "Thick":("#111111","#FFD84D","ASMR CALCULATOR","Every key answers."),
 "Xevlo":("#1E1445","#C8F04A","FOCUS TIMER","25:00. Start."),
 "Blobbo":("#2B165F","#B79CFF","CALM NOTES","Text, checks, sketches."),
 "Gathri":("#123524","#F2B705","CAMPUS MARKET","Things cycle. People trade."),
}
def poster(name):
    bg,accent,kicker,line=POSTERS[name]
    body=f'''<rect width="600" height="420" fill="{bg}"/><rect x="22" y="22" width="556" height="376" rx="24" fill="none" stroke="#F4EFE6" stroke-width="3"/>
<circle cx="500" cy="96" r="48" fill="none" stroke="{accent}" stroke-width="12"/><circle cx="500" cy="96" r="16" fill="{accent}"/>
<text x="52" y="92" font-family="{MONO}" font-size="23" letter-spacing="4" fill="{accent}">{kicker}</text>
<text x="48" y="208" font-family="{FONT}" font-size="76" font-weight="900" fill="#F4EFE6">{escape(name.upper())}</text>
<text x="52" y="270" font-family="{FONT}" font-size="31" fill="#F4EFE6">{escape(line)}</text>
<text x="52" y="350" font-family="{MONO}" font-size="21" letter-spacing="3" fill="{accent}">OFFLINE-FIRST · SHOWCASE</text>'''
    return svg(600,420,body,f"{name} poster",f"{name}: {line} Offline-first showcase.")

def slate(mode):
    t=THEMES[mode]
    body=f'''<rect width="1200" height="150" fill="{t['bg']}"/><g><rect x="24" y="34" width="1152" height="82" rx="18" fill="{t['panel']}" stroke="{t['line']}" stroke-width="3"/>
<path d="M24 52 L140 34 L210 116 L94 116 Z M250 34 L360 34 L430 116 L320 116 Z M470 34 L580 34 L650 116 L540 116 Z M690 34 L800 34 L870 116 L760 116 Z M910 34 L1020 34 L1090 116 L980 116 Z" fill="{t['ink']}" opacity=".12"/>
<text x="600" y="88" text-anchor="middle" font-family="{MONO}" font-size="27" letter-spacing="6" fill="{t['ink']}">ONE TAKE · KEEP ROLLING</text>
<animateTransform attributeName="transform" type="rotate" values="-0.4 600 75;0 600 75" dur="0.7s" fill="freeze"/></g>'''
    return svg(1200,150,body,"ONE TAKE slate divider","Clapper slate divider reading One Take, keep rolling.")

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    files={}
    for mode in THEMES:
        files[f"hero-{mode}.svg"]=hero(mode)
        files[f"call-sheet-{mode}.svg"]=call_sheet(mode)
        files[f"contact-sheet-{mode}.svg"]=contact_sheet(mode)
        files[f"slate-{mode}.svg"]=slate(mode)
    for name in DATA["featured"]:
        files[f"poster-{name.lower()}.svg"]=poster(name)
    for name,content in files.items():
        (OUT/name).write_text(content)
    print(f"generated {len(files)} assets, {sum(len(v.encode()) for v in files.values())} bytes")

if __name__=="__main__": main()
