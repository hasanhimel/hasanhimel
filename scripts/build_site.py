#!/usr/bin/env python3
"""Profile README visuals, built to match himelmahdi.vercel.app: dithered portrait hero, pixel-art project
cards, 'smaller ones' list, contact panel with a dither landscape, dithered italic wordmark footer.
Dark + light variants. Fonts embedded (OFL). Run: python3 scripts/build_site.py"""
import os, sys, math, html, random, base64, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageOps, ImageFilter
from build_assets import FACES, SERIF, BAYER, OUT, font

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ITALIC = f"@font-face{{font-family:'Instrument Serif';font-style:italic;font-weight:400;src:url(data:font/woff2;base64,{font('instrument-serif-latin-400-italic.woff2')}) format('woff2')}}"
TH = {
 "dark":  dict(page="#0d1117", panel="#08090a", card="#0f1012", ink="#f3f4f6", ink2="#d1d5db", muted="#9ca3af", faint="#6b7280", line="#222427", line2="#33363a", dot="#e6e9f0", btn="#f3f4f6", btnink="#0b1220", chip="#131416"),
 "light": dict(page="#ffffff", panel="#f4f5f7", card="#ffffff", ink="#0b1220", ink2="#374151", muted="#6b7280", faint="#9ca3af", line="#e5e7eb", line2="#d1d5db", dot="#0b1220", btn="#0b1220", btnink="#ffffff", chip="#f6f7f9"),
}
CSS = """
.in{opacity:0;animation:inn .8s steps(6,end) forwards}@keyframes inn{to{opacity:1}}
.p{animation:pulse 5.2s ease-in-out infinite}.p1{animation-delay:-1.3s}.p2{animation-delay:-2.6s}.p3{animation-delay:-3.9s}
@keyframes pulse{0%,100%{opacity:.55}50%{opacity:1}}
.caret{animation:blink 1s steps(1,end) infinite}@keyframes blink{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){.in,.p,.caret{animation:none!important;opacity:1}}
"""
def head(t, extra="", fonts=True):
    return (f"<style>{FACES if fonts else ''}{CSS}{extra}"
            f"text{{fill:{t['ink']};font-family:'Geist',system-ui,sans-serif}}"
            f".mono{{font-family:'Geist Mono',ui-monospace,monospace;fill:{t['muted']};letter-spacing:.14em}}"
            f".mut{{fill:{t['muted']}}}.dot{{fill:{t['dot']}}}</style>")

def cells_to_markup(cells, pitch, size, bands=8, groups=4, w=None):
    """cells: iterable of (col,row). Grouped by column band (reveal delay) and pulse group."""
    ncol = max(c for c, _ in cells) + 1 if cells else 1
    paths = {}
    for c, r in cells:
        b = min(bands - 1, c * bands // ncol); g = (c * 3 + r * 5) % groups
        paths.setdefault((b, g), []).append(f"M{c*pitch} {r*pitch}h{size}v{size}h-{size}z")
    out = []
    for b in range(bands):
        inner = "".join(f'<path class="p p{g}" d="{"".join(paths[(b,g)])}"/>' for g in range(groups) if (b, g) in paths)
        if inner: out.append(f'<g class="in" style="animation-delay:{b*0.18:.2f}s">{inner}</g>')
    return "".join(out)

def bayer_on(c, r, v): return v * 64 > BAYER[r % 8][c % 8]

# ---------------- hero ----------------
def portrait_cells(theme, cols=118, rows=100):
    im = Image.open(os.path.join(ROOT, "scripts/src/portrait.jpg")).convert("L")
    im = im.crop((110, 0, 380, 229)).resize((cols, rows), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=2)
    cells = []
    for r in range(rows):
        for c in range(cols):
            v = im.getpixel((c, r)) / 255.0
            if theme == "light": v = 1 - v
            v = max(0.0, min(1.0, (v - 0.05) * 1.25)) ** 1.1
            # fade the left edge so the art melts into the panel
            fade = min(1.0, c / 18.0) * min(1.0, (cols - c) / 8.0) * min(1.0, (rows - r) / 8.0) * min(1.0, r / 5.0)
            if bayer_on(c, r, v * fade): cells.append((c, r))
    return cells

def hero(theme):
    t = TH[theme]; W, H = 1200, 640
    art = cells_to_markup(portrait_cells(theme), 4, 2.9, bands=10)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Himel Hasan. Full-stack developer and computer-use agent expert. I build computer-use agents that do real work on your computer.">
{head(t)}
<rect width="{W}" height="{H}" rx="30" fill="{t['panel']}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="29.5" fill="none" stroke="{t['line']}"/>
<g class="dot" transform="translate(706 92)">{art}</g>
<text class="mono" x="64" y="186" font-size="14">FULL-STACK DEVELOPER · COMPUTER-USE AGENT EXPERT</text>
<text x="60" y="284" font-size="100" font-weight="400" letter-spacing="-4.4">Himel Hasan<tspan class="caret">.</tspan></text>
<text x="64" y="352" font-size="25" style="fill:{t['ink2']}">I build computer-use agents that do real</text>
<text x="64" y="386" font-size="25" style="fill:{t['ink2']}">work on your computer. Final-year CS student</text>
<text x="64" y="420" font-size="25" style="fill:{t['ink2']}">at BRAC University, open to tech roles in</text>
<text x="64" y="454" font-size="25" style="fill:{t['ink2']}">Bangladesh and remote.</text>
<rect x="64" y="486" width="206" height="58" rx="14" fill="{t['btn']}"/><text x="92" y="522" font-size="21" font-weight="600" style="fill:{t['btnink']}">See the work  →</text>
<rect x="290.5" y="486.5" width="196" height="57" rx="28.5" fill="none" stroke="{t['line2']}"/><text x="322" y="522" font-size="21">Email me</text>
<text class="mono" x="64" y="600" font-size="12">DHAKA, BANGLADESH · GRADUATING JANUARY 2027</text>
</svg>"""

# ---------------- section header ----------------
def header(theme, kicker, title, lead, name):
    t = TH[theme]; W, H = 1200, 220
    lines = "".join(f'<text x="64" y="{176+i*34}" font-size="24" style="fill:{t["muted"]}">{html.escape(l)}</text>' for i, l in enumerate(lead))
    H = 150 + 34 * len(lead) + 40
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(title)}">
{head(t)}<text class="mono" x="64" y="46" font-size="13">{html.escape(kicker)}</text>
<text x="60" y="130" font-size="76" letter-spacing="-3.2">{html.escape(title)}</text>{lines}</svg>"""

# ---------------- pixel-art icons (grid cells) ----------------
def rect(c0, r0, c1, r1, fill=False):
    s = set()
    for c in range(c0, c1 + 1):
        for r in range(r0, r1 + 1):
            if fill or c in (c0, c1) or r in (r0, r1): s.add((c, r))
    return s
def line(c0, r0, c1, r1):
    n = max(abs(c1 - c0), abs(r1 - r0), 1); return {(round(c0 + (c1 - c0) * i / n), round(r0 + (r1 - r0) * i / n)) for i in range(n + 1)}
def circle(cx, cy, rad, fill=False):
    s = set()
    for c in range(int(cx - rad - 1), int(cx + rad + 2)):
        for r in range(int(cy - rad - 1), int(cy + rad + 2)):
            d = math.hypot(c - cx, r - cy)
            if (d <= rad if fill else abs(d - rad) < 0.62): s.add((c, r))
    return s
def dither_fill(c0, r0, c1, r1, density=0.45, seed=0):
    return {(c, r) for c in range(c0, c1 + 1) for r in range(r0, r1 + 1) if bayer_on(c + seed, r, density)}

def icon_cells(name):
    s = set()
    if name == "meridius":   # monitor with a cursor
        s |= rect(1, 0, 20, 12) | rect(2, 1, 19, 11) & set() | line(10, 13, 11, 13) | line(7, 14, 14, 14) | dither_fill(3, 2, 18, 10, .22)
        s |= line(9, 4, 9, 10) | line(9, 4, 15, 8) | line(15, 8, 12, 8) | line(12, 8, 14, 11) | line(9, 10, 11, 8)
    elif name == "lumina":   # browser window + magnifier
        s |= rect(1, 0, 20, 13) | line(1, 3, 20, 3) | {(3, 1), (5, 1), (7, 1)} | dither_fill(3, 5, 18, 12, .2)
        s |= circle(9, 8, 3.2) | line(11, 10, 14, 13) | line(14, 6, 18, 6) | line(14, 8, 17, 8)
    elif name == "scalify":  # rising ramp / bars
        for i in range(8):
            x = 2 + i * 2; h = 2 + i; s |= line(x, 13, x, 13 - h) | {(x + 1, 13 - h)}
        s |= line(1, 14, 20, 14) | dither_fill(2, 7, 18, 13, .15)
    elif name == "fazr":     # phone + two side blobs
        s |= rect(8, 0, 14, 14) | line(10, 1, 12, 1) | circle(11, 7, 3) | line(11, 7, 11, 5) | line(11, 7, 13, 8) | line(10, 13, 12, 13)
        s |= dither_fill(1, 4, 5, 9, .6) | dither_fill(17, 6, 21, 10, .6)
    elif name == "rise":     # alarm clock
        s |= circle(11, 8, 6) | line(11, 8, 11, 4) | line(11, 8, 14, 9) | circle(5, 2, 2) | circle(17, 2, 2) | line(7, 14, 5, 16) | line(15, 14, 17, 16)
        s |= dither_fill(7, 4, 15, 12, .15)
    elif name == "nexar":    # stacked windows
        s |= rect(1, 1, 13, 8) | rect(5, 4, 17, 11) | rect(9, 7, 21, 14) | dither_fill(10, 8, 20, 13, .4)
    elif name == "music":    # waveform bars
        hs = [2, 4, 7, 5, 9, 12, 8, 5, 10, 6, 3, 5, 2]
        for i, h in enumerate(hs):
            x = 1 + i * 1.6; s |= {(round(x), 8 - h // 2 + k) for k in range(h)}
        s |= dither_fill(0, 0, 21, 2, .3) | dither_fill(0, 14, 21, 16, .3, 3)
    elif name == "sentra":   # shield + check
        s |= line(11, 0, 19, 2) | line(11, 0, 3, 2) | line(19, 2, 19, 9) | line(3, 2, 3, 9) | line(19, 9, 11, 15) | line(3, 9, 11, 15)
        s |= line(7, 8, 10, 11) | line(10, 11, 15, 5) | dither_fill(5, 3, 17, 10, .22)
    return {(c, r) for c, r in s if c >= 0 and r >= 0}

# ---------------- cards ----------------
CARDS = {
 "meridius": ("Meridius", "PROJECT", "A proactive assistant for macOS. It remembers your work and acts on it in its own virtual display, so your cursor stays yours.", ["Swift + AppKit", "Accessibility + SkyLight", "Gemini Live"], "macOS", "Building now"),
 "lumina": ("Lumina", "THESIS", "My final-year thesis app. It spots fake news in English and Bengali while you read, right inside your browser.", ["SwiftUI", "Accessibility API", "Vision", "XGBoost + BanglaBERT"], "macOS", "Thesis app"),
 "scalify": ("Scalify", "", "Give it a GitHub repo and it plans a launch campaign, then posts it across 10+ platforms.", ["Electron", "OpenClaw", "WebSockets", "Three.js"], "Desktop", "Desktop app"),
 "fazr": ("Fazr", "", "Plans the day around prayer times. Location-aware schedules, home-screen widgets and a productivity score.", ["SwiftUI", "SwiftData", "WidgetKit", "CoreLocation"], "iOS", "iOS app"),
 "rise": ("Rise", "", "An alarm clock for iPhone and iPad that you set by just saying when.", ["SwiftUI", "AVFoundation", "Speech", "Live Activities"], "iOS · iPadOS", "iOS app"),
 "nexar": ("Nexar", "", "One study app for everything uni throws at you. It reads Discord, Classroom, Gmail and Notion, and turns it all into a plan.", ["Electron", "React", "TypeScript", "SQLite"], "Desktop", "Desktop app"),
 "music": ("MusicContextAI", "", "A model that listens to a song and reads its lyrics at the same time, to work out the mood.", ["PyTorch", "GraphSAGE", "DistilBERT"], "Machine learning", "Research project"),
 "sentra": ("Sentra", "OPEN SOURCE", "Stops scam payments before the money leaves a mobile wallet, and explains every reason in Bangla and English.", ["Python", "FastAPI", "scikit-learn", "NetworkX"], "Python", "Open source · MIT"),
}
def wrap(s, n):
    out, cur = [], ""
    for wd in s.split():
        if len(cur) + len(wd) + 1 > n: out.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    return out + ([cur] if cur else [])

def card(theme, key):
    t = TH[theme]; name, badge, desc, chips, plat, status = CARDS[key]; W, H = 600, 700
    ic = cells_to_markup(icon_cells(key), 10, 6, bands=6, groups=4)
    # chips, wrapped
    nl = len(wrap(desc, 40)[:4]); x, y, chips_svg = 40, 378 + 33 * (nl - 1) + 44, ""
    for ch in chips:
        w = 16 + len(ch) * 8.1 + 16
        if x + w > W - 40: x = 40; y += 46
        chips_svg += f'<rect x="{x}" y="{y}" width="{w:.0f}" height="36" rx="9" fill="{t["chip"]}" stroke="{t["line"]}"/><text class="mono" x="{x+16}" y="{y+23}" font-size="13.5" style="letter-spacing:0;fill:{t["ink2"]}">{html.escape(ch)}</text>'
        x += w + 10
    lines = "".join(f'<tspan x="40" dy="{0 if i==0 else 33}">{html.escape(l)}</tspan>' for i, l in enumerate(wrap(desc, 40)[:4]))
    bw = 36 + len(badge) * 10.2
    badge_svg = (f'<rect x="{40+len(name)*20.5+18:.0f}" y="298" width="{bw:.0f}" height="34" rx="17" fill="none" stroke="{t["line2"]}"/>'
                 f'<circle cx="{40+len(name)*20.5+38:.0f}" cy="315" r="3.5" style="fill:{t["ink"]}"/>'
                 f'<text class="mono" x="{40+len(name)*20.5+50:.0f}" y="320" font-size="12.5">{badge}</text>') if badge else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(name)}: {html.escape(desc)}">
{head(t)}
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="26" fill="{t['card']}" stroke="{t['line']}"/>
<g class="dot" transform="translate(190 68)">{ic}</g>
<text x="40" y="324" font-size="38" letter-spacing="-1">{html.escape(name)}</text>{badge_svg}
<text x="40" y="378" font-size="22" style="fill:{t['muted']}">{lines}</text>
{chips_svg}
<text x="40" y="{H-38}" font-size="19">{html.escape(plat)}<tspan style="fill:{t['faint']}"> · {html.escape(status)}</tspan></text>
<text x="{W-82}" y="{H-38}" font-size="19" text-anchor="end" style="fill:{t['muted']}">Details</text>
<circle cx="{W-48}" cy="{H-45}" r="17" fill="none" stroke="{t['line2']}"/><path d="M{W-48} {H-52}v14M{W-55} {H-45}h14" stroke="{t['ink2']}" stroke-width="1.6" fill="none"/>
</svg>"""

SMALL = [("Obesity Level Classification", "scikit-learn", "Six ML models on a 2,111-sample health dataset. An MLP got to 99% accuracy."),
         ("Mini-Minecraft", "Three.js", "A 3D survival game with two teammates. I owned the game logic."),
         ("Agro-Consultation", "MERN", "Connects farmers with experts, with separate roles and logins."),
         ("Hotel Management", "PHP + MySQL", "Bookings, rooms and services for admins, staff and guests.")]
def small(theme):
    t = TH[theme]; W, H = 1200, 470
    items = ""
    for i, (n, tech, d) in enumerate(SMALL):
        x = 48 + (i % 2) * 570; y = 124 + (i // 2) * 170
        dl = "".join(f'<tspan x="{x}" dy="{0 if j==0 else 26}">{html.escape(l)}</tspan>' for j, l in enumerate(wrap(d, 50)[:2]))
        items += (f'<text x="{x}" y="{y}" font-size="25">{html.escape(n)}</text><text class="mono" x="{x+510}" y="{y-3}" font-size="13" text-anchor="end" style="letter-spacing:0">{html.escape(tech)}</text>'
                  f'<text x="{x}" y="{y+38}" font-size="19" style="fill:{t["muted"]}">{dl}</text><line x1="{x}" y1="{y+100}" x2="{x+510}" y2="{y+100}" stroke="{t["line"]}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="And some smaller projects: {', '.join(n for n,_,_ in SMALL)}">
{head(t)}<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="26" fill="{t['card']}" stroke="{t['line']}"/>
<text class="mono" x="48" y="62" font-size="13.5">AND SOME SMALLER ONES</text>{items}</svg>"""

# ---------------- contact ----------------
def landscape_cells(w_cells, h_cells):
    random.seed(7); cells = []
    prof = [0.55 + 0.3 * math.sin(c / 9.0) * math.cos(c / 23.0) + 0.12 * math.sin(c / 3.3) for c in range(w_cells)]
    for c in range(w_cells):
        top = h_cells * (1 - max(0.12, min(0.95, prof[c])))
        for r in range(int(top), h_cells):
            depth = (r - top) / max(1, h_cells - top)
            v = 0.18 + 0.75 * depth
            if bayer_on(c, r, v): cells.append((c, r))
    return cells
def contact(theme):
    t = TH[theme]; W, H = 1200, 800
    land = cells_to_markup(landscape_cells(150, 28), 8, 5, bands=10)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Hiring, or just want to chat? Say hi. himelmahdihasan@gmail.com">
{head(t)}<rect width="{W}" height="{H}" rx="30" fill="{t['panel']}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="29.5" fill="none" stroke="{t['line']}"/>
<clipPath id="cp"><rect width="{W}" height="{H}" rx="30"/></clipPath><g class="dot" clip-path="url(#cp)"><g transform="translate(0 {H-228})">{land}</g></g>
<text x="{W/2}" y="170" font-size="62" letter-spacing="-2.6" text-anchor="middle">Hiring, or just want</text>
<text x="{W/2}" y="236" font-size="62" letter-spacing="-2.6" text-anchor="middle">to chat?</text>
<text x="{W/2}" y="330" font-size="62" letter-spacing="-2.6" text-anchor="middle" style="fill:{t['faint']}">Say hi.</text>
<rect x="{W/2-215}" y="386" width="176" height="60" rx="14" fill="{t['btn']}"/><text x="{W/2-127}" y="424" font-size="21" font-weight="600" text-anchor="middle" style="fill:{t['btnink']}">Email me  →</text>
<rect x="{W/2-20.5}" y="386.5" width="235" height="59" rx="29.5" fill="none" stroke="{t['line2']}"/><text x="{W/2+97}" y="424" font-size="21" text-anchor="middle">LinkedIn  ↗</text>
<text class="mono" x="{W/2}" y="494" font-size="17" text-anchor="middle" style="letter-spacing:0;fill:{t['muted']}">himelmahdihasan@gmail.com</text>
<text x="{W/2}" y="548" font-size="20" text-anchor="middle" style="fill:{t['muted']}">GitHub ↗     Portfolio ↗     X ↗     Meridius ↗</text>
</svg>"""

# ---------------- footer wordmark ----------------
def footer(theme):
    t = TH[theme]; W, H = 1200, 360
    png = os.path.join(ROOT, "scripts/src/himel.png")
    if not os.path.exists(png):
        subprocess.run(["node", os.path.join(ROOT, "scripts/footer_text.mjs"), os.path.join(ROOT, "scripts/fonts/instrument-serif-latin-400-italic.woff2"), png],
                       check=True, env={**os.environ, "PLAYWRIGHT": os.environ.get("PLAYWRIGHT", "playwright")})
    im = Image.open(png).convert("L").filter(ImageFilter.GaussianBlur(1.2))
    pitch = 7; cols, rows = W // pitch, 330 // pitch
    im = im.resize((cols, rows), Image.LANCZOS)
    cells = [(c, r) for r in range(rows) for c in range(cols) if bayer_on(c, r, (im.getpixel((c, r)) / 255.0) * 1.15)]
    art = cells_to_markup(cells, pitch, 4, bands=10)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="himel">
{head(t, fonts=False)}<g class="dot" transform="translate(0 14)">{art}</g></svg>"""

if __name__ == "__main__":
    for th in TH:
        W = lambda n, s: open(os.path.join(OUT, f"{n}-{th}.svg"), "w").write(s)
        W("site-hero", hero(th))
        W("site-hdr-work", header(th, "WORK", "Things I've built.", ["A stack of apps for macOS, iOS and the desktop, a thesis, and a few", "research projects. Open any card for the details."], "work"))
        W("site-hdr-demo", header(th, "COMPUTER USE", "How an agent uses a computer.", ["Watch the loop: observe, plan, act, verify."], "demo"))
        for k in CARDS: W(f"site-card-{k}", card(th, k))
        W("site-small", small(th)); W("site-contact", contact(th)); W("site-footer", footer(th))
    print("site assets written")
