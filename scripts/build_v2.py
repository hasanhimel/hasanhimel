#!/usr/bin/env python3
"""Animated profile README (v2). Dither philosophy from himelmahdi.vercel.app, redesigned with hooks.
Pure SVG + CSS animation (no scripts), dark + light. Run: python3 scripts/build_v2.py"""
import os, sys, math, html, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageOps, ImageFilter
from build_assets import FACES, BAYER, OUT
from build_site import TH, bayer_on, rect, line, circle, dither_fill
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BASE = """
.ch{fill-opacity:0;animation:chin 1.1s steps(1,end) forwards}
@keyframes chin{0%{fill-opacity:0}25%{fill-opacity:.35}45%{fill-opacity:0}70%{fill-opacity:.7}100%{fill-opacity:1}}
.rv{opacity:0;animation:rv .9s steps(6,end) forwards}@keyframes rv{to{opacity:1}}
.pz{animation:pz 4.6s ease-in-out infinite}.pz1{animation-delay:-1.15s}.pz2{animation-delay:-2.3s}.pz3{animation-delay:-3.45s}
@keyframes pz{0%,100%{opacity:.5}50%{opacity:1}}
.live{animation:live 1.6s steps(2,end) infinite}@keyframes live{50%{opacity:.25}}
.mv{transform-box:fill-box}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.ch{fill-opacity:1}.rv{opacity:1}}
"""
def svg_open(t, W, H, label, extra="", fonts=True):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(label)}">'
            f'<style>{FACES if fonts else ""}{BASE}{extra}'
            f'text{{fill:{t["ink"]};font-family:"Geist",system-ui,sans-serif}}'
            f'.mono{{font-family:"Geist Mono",ui-monospace,monospace;fill:{t["muted"]};letter-spacing:.14em}}'
            f'.dot{{fill:{t["dot"]}}}</style>')

def ink(text, x, y, size, delay=0.0, spread=0.9, seed=1, weight=400, fill=None, ls=0, cls="", anchor="start"):
    """Text that prints in one character at a time, in a scattered (dithered) order."""
    rnd = random.Random(seed)
    sp = "".join(f'<tspan class="ch" style="animation-delay:{delay + rnd.random()*spread:.2f}s">{html.escape(ch)}</tspan>' for ch in text)
    f = f' style="fill:{fill}"' if fill else ""
    return (f'<text xml:space="preserve" class="{cls}" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{ls}" text-anchor="{anchor}"{f}>{sp}</text>')

def dpath(cells, s=0.62):
    """Compact path for unit-grid dots (draw inside a scale() transform)."""
    out, px, py = [], 0, 0
    for c, r in sorted(cells, key=lambda k: (k[1], k[0])):
        out.append(f"m{c-px:g} {r-py:g}h{s}v{s}h-{s}z"); px, py = c, r
    return "M0 0" + "".join(out)

def groups(cells, n=4, key=lambda c, r: (c*3 + r*5)):
    g = [[] for _ in range(n)]
    for c, r in cells: g[int(key(c, r)) % n].append((c, r))
    return g

def pulse_dots(cells, s=0.62, n=4):
    return "".join(f'<path class="pz pz{i}" d="{dpath(g, s)}"/>' for i, g in enumerate(groups(cells, n)) if g)

def reveal_bands(cells, s, bands=8, step=0.14, n=4):
    if not cells: return ""
    ncol = max(c for c, _ in cells) + 1; by = [[] for _ in range(bands)]
    for c, r in cells: by[min(bands-1, c*bands//ncol)].append((c, r))
    return "".join(f'<g class="rv" style="animation-delay:{b*step:.2f}s">{pulse_dots(by[b], s, n)}</g>' for b in range(bands) if by[b])

# ---------------- HERO ----------------
FRAMES = [0, 8, 16, 24, 32, 40, 48, 56]
def portrait(theme, fidx, cols=86, rows=74):
    im = Image.open(os.path.join(ROOT, f"scripts/src/f{fidx}.jpg")).convert("L")
    im = ImageOps.autocontrast(im.crop((110, 0, 380, 229)).resize((cols, rows), Image.LANCZOS), cutoff=2)
    cells = []
    for r in range(rows):
        for c in range(cols):
            v = im.getpixel((c, r)) / 255.0
            if theme == "light": v = 1 - v
            v = max(0.0, min(1.0, (v - 0.05) * 1.25)) ** 1.1
            fade = min(1, c/16) * min(1, (cols-c)/7) * min(1, (rows-r)/7) * min(1, r/4)
            if bayer_on(c, r, v*fade): cells.append((c, r))
    return cells

def hero(theme):
    t = TH[theme]; W, H = 1200, 660; P = 5.2
    order = FRAMES + FRAMES[-2:0:-1]          # ping-pong
    n = len(order); dur = n * 0.22
    defs = "".join(f'<path id="f{i}" d="{dpath(portrait(theme, f), 0.66)}"/>' for i, f in enumerate(FRAMES))
    slots = "".join(f'<use href="#f{FRAMES.index(f)}" class="fr" style="animation-delay:{k*dur/n - dur:.3f}s"/>' for k, f in enumerate(order))
    extra = f"""
.fr{{opacity:0;animation:fr {dur:.2f}s steps(1,end) infinite}}
@keyframes fr{{0%{{opacity:1}}{100/n:.3f}%{{opacity:0}}100%{{opacity:0}}}}
.scan{{animation:scan 5.5s linear infinite}}@keyframes scan{{0%{{transform:translateY(-10px);opacity:0}}8%{{opacity:.9}}92%{{opacity:.9}}100%{{transform:translateY(390px);opacity:0}}}}
.h1,.h2,.h3{{opacity:0;animation:cyc 12s infinite}}.h2{{animation-delay:4s}}.h3{{animation-delay:8s}}
@keyframes cyc{{0%{{opacity:0}}3%{{opacity:1}}31%{{opacity:1}}34%{{opacity:0}}100%{{opacity:0}}}}
.h1{{animation-name:cyc1}}@keyframes cyc1{{0%,31%{{opacity:1}}34%,97%{{opacity:0}}100%{{opacity:1}}}}
"""
    scan = "".join(f'<rect x="{c*P}" y="0" width="{P*0.66:.2f}" height="{P*0.66:.2f}"/>' for c in range(0, 86, 2))
    hook = lambda cls, s: f'<text class="{cls}" x="64" y="368" font-size="28" font-weight="600">{html.escape(s)}<tspan class="live">_</tspan></text>'
    return (svg_open(t, W, H, "Himel Hasan. Full-stack developer and computer-use agent expert. I teach software to use a computer like you do.", extra)
      + f'<rect width="{W}" height="{H}" rx="30" fill="{t["panel"]}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="29.5" fill="none" stroke="{t["line"]}"/>'
      + f'<defs>{defs}</defs><g class="dot rv" transform="translate(712 108) scale({P})">{slots}</g>'
      + f'<g class="dot" transform="translate(712 108)" opacity=".55"><g class="scan">{scan}</g></g>'
      + f'<rect x="64" y="146" width="10" height="10" class="live" style="fill:{t["ink"]}"/>'
      + ink("OPEN TO WORK · DHAKA OR REMOTE", 86, 156, 13, 0.1, 0.6, 3, cls="mono")
      + ink("Himel Hasan.", 58, 262, 104, 0.3, 1.0, 5, ls=-4.5)
      + f'<g>{hook("h1","I teach software to use a computer like you do.")}{hook("h2","Agents that click, type and finish the job.")}{hook("h3","90% task success on 29 real tasks. Built solo.")}</g>'
      + ink("Full-stack developer and computer-use agent expert.", 64, 420, 22, 1.2, 0.8, 7, fill=t["muted"])
      + ink("Final-year CS at BRAC University, graduating January 2027.", 64, 452, 22, 1.4, 0.8, 8, fill=t["muted"])
      + f'<line x1="64" y1="508" x2="640" y2="508" stroke="{t["line2"]}"/>'
      + ink("FULL-STACK · COMPUTER-USE AGENTS · iOS + macOS · ML", 64, 548, 13, 1.8, 0.8, 9, cls="mono")
      + ink("SWIFT · TYPESCRIPT · PYTHON · REACT · FASTAPI · PYTORCH", 64, 578, 13, 2.0, 0.8, 10, cls="mono")
      + "</svg>")

# ---------------- STACK TICKER ----------------
def ticker(theme):
    t = TH[theme]; W, H = 1200, 116
    rows = [["Swift","SwiftUI","AppKit","Accessibility API","TypeScript","React","Next.js","Node.js","Electron","Three.js","WebSockets"],
            ["Python","FastAPI","PyTorch","Transformers","scikit-learn","PostgreSQL","SQLite","Supabase","Gemini Live","GitHub Actions","Figma"]]
    body = ""
    for i, items in enumerate(rows):
        s = "   ■   ".join(items) + "   ■   "
        w = round(len(s) * 9.6)
        y = 46 + i * 44; dirn = -1 if i == 0 else 1; dur = 38 + i * 6
        name = f"tk{i}"
        start, end = (0, -w) if dirn < 0 else (-w, 0)
        body += (f'<style>@keyframes {name}{{from{{transform:translateX({start}px)}}to{{transform:translateX({end}px)}}}}.{name}{{animation:{name} {dur}s linear infinite}}</style>'
                 f'<g class="{name}"><text class="mono" xml:space="preserve" x="0" y="{y}" font-size="16" textLength="{w}" style="letter-spacing:0;fill:{t["ink2"] if i==0 else t["muted"]}">{html.escape(s)}</text>'
                 f'<text class="mono" xml:space="preserve" x="{w}" y="{y}" font-size="16" textLength="{w}" style="letter-spacing:0;fill:{t["ink2"] if i==0 else t["muted"]}">{html.escape(s)}</text>'
                 f'<text class="mono" xml:space="preserve" x="{2*w}" y="{y}" font-size="16" textLength="{w}" style="letter-spacing:0;fill:{t["ink2"] if i==0 else t["muted"]}">{html.escape(s)}</text></g>')
    fade = (f'<defs><linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="{t["page"]}"/><stop offset=".08" stop-color="{t["page"]}" stop-opacity="0"/>'
            f'<stop offset=".92" stop-color="{t["page"]}" stop-opacity="0"/><stop offset="1" stop-color="{t["page"]}"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#fd)"/>')
    return svg_open(t, W, H, "Stack: Swift, SwiftUI, TypeScript, React, Next.js, Node.js, Electron, Python, FastAPI, PyTorch, PostgreSQL and more.") + f'<clipPath id="ck"><rect width="{W}" height="{H}"/></clipPath><g clip-path="url(#ck)">{body}{fade}</g></svg>'

# ---------------- SECTION HEADER ----------------
def header(theme, kicker, title, lead):
    t = TH[theme]; W = 1200; H = 170 + 34 * len(lead)
    out = svg_open(t, W, H, title + " " + " ".join(lead))
    out += f'<rect x="64" y="36" width="9" height="9" class="live" style="fill:{t["ink"]}"/>' + ink(kicker, 84, 45, 13, 0, .5, 11, cls="mono")
    out += ink(title, 58, 128, 76, 0.2, 0.9, 12, ls=-3.2)
    for i, l in enumerate(lead): out += ink(l, 64, 176 + i*34, 24, 0.8 + i*.2, 0.7, 13+i, fill=t["muted"])
    return out + "</svg>"

# ---------------- CARD ICONS (animated) ----------------
ICON_CSS = """
.cur{animation:cur 4.8s ease-in-out infinite}@keyframes cur{0%,100%{transform:translate(0,0)}25%{transform:translate(50px,-30px)}45%{transform:translate(50px,-30px)}70%{transform:translate(-20px,10px)}85%{transform:translate(-20px,10px)}}
.clk{opacity:0;animation:clk 4.8s infinite}@keyframes clk{0%,24%{opacity:0}27%{opacity:1}36%{opacity:0}100%{opacity:0}}
.mag{animation:mag 3.6s ease-in-out infinite alternate}@keyframes mag{from{transform:translateX(-40px)}to{transform:translateX(60px)}}
.bar{transform-origin:bottom;animation:bar 2.4s ease-in-out infinite alternate}@keyframes bar{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
.hand{transform-origin:0 0;animation:hand 6s steps(12,end) infinite}@keyframes hand{to{transform:rotate(360deg)}}
.wob{transform-origin:center;animation:wob 3s infinite}@keyframes wob{0%,70%,100%{transform:rotate(0)}74%{transform:rotate(-7deg)}78%{transform:rotate(7deg)}82%{transform:rotate(-6deg)}86%{transform:rotate(5deg)}90%{transform:rotate(0)}}
.win{animation:win 4s ease-in-out infinite}@keyframes win{0%,100%{transform:translate(0,0)}50%{transform:translate(18px,-12px)}}
.win2{animation:win2 4s ease-in-out infinite}@keyframes win2{0%,100%{transform:translate(0,0)}50%{transform:translate(-14px,10px)}}
.eq{transform-origin:center;animation:eq 1.2s ease-in-out infinite alternate}@keyframes eq{from{transform:scaleY(.3)}to{transform:scaleY(1)}}
.sweep{animation:sweep 3.2s linear infinite}@keyframes sweep{0%{transform:translateY(0);opacity:0}10%{opacity:1}80%{opacity:1}100%{transform:translateY(130px);opacity:0}}
.chk{opacity:0;animation:chk 3.2s infinite}@keyframes chk{0%,78%{opacity:0}82%,100%{opacity:1}}
"""
U = 10  # px per cell
def g(cells, cls="", style="", s=0.6):
    return f'<g class="mv {cls}" style="{style}"><g transform="scale({U})">{pulse_dots(cells, s)}</g></g>' if cells else ""

def icon(name):
    if name == "meridius":
        base = rect(1, 0, 22, 13) | line(11, 14, 12, 14) | line(8, 15, 15, 15) | dither_fill(3, 2, 20, 11, .18)
        cur = line(0, 0, 0, 6) | line(0, 0, 4, 4) | line(4, 4, 2, 4) | line(2, 4, 3, 6) | {(1, 1), (1, 2), (1, 3), (2, 3)}
        ring = circle(1, 1, 1.6)
        return g(base) + f'<g class="mv cur" transform="translate(100 60)">{g(cur)}<g class="clk" transform="translate(-10 -10)">{g(ring)}</g></g>'
    if name == "lumina":
        base = rect(1, 0, 22, 14) | line(1, 3, 22, 3) | {(3, 1), (5, 1), (7, 1)} | line(4, 6, 19, 6) | line(4, 8, 16, 8) | line(4, 10, 18, 10) | line(4, 12, 13, 12)
        mag = circle(3, 3, 2.6) | line(5, 5, 7, 7) | dither_fill(2, 2, 4, 4, .5)
        return g(base) + f'<g class="mv mag" transform="translate(80 40)">{g(mag)}</g>'
    if name == "scalify":
        out = g(line(0, 15, 23, 15))
        for i in range(8):
            x = 1 + i * 3; h = 3 + i * 1.5
            out += f'<g class="mv bar" style="animation-delay:{-i*0.25:.2f}s">{g(rect(x, int(15 - h), x + 1, 14, True))}</g>'
        return out
    if name == "fazr":
        base = rect(8, 0, 15, 15) | line(10, 1, 13, 1) | circle(11.5, 8, 3.2) | line(10, 14, 13, 14)
        blobs = dither_fill(1, 5, 5, 10, .6) | dither_fill(18, 6, 22, 11, .6)
        hand = line(0, 0, 0, -2)
        return g(base) + f'<g class="pz">{g(blobs)}</g><g transform="translate(118 83)"><g class="mv hand">{g(hand)}</g></g>'
    if name == "rise":
        body = circle(11, 9, 6) | circle(5, 2, 2) | circle(17, 2, 2) | line(7, 15, 5, 17) | line(15, 15, 17, 17) | line(11, 9, 11, 5) | line(11, 9, 14, 10)
        return f'<g class="mv wob">{g(body)}</g>'
    if name == "nexar":
        return (f'<g class="mv win2">{g(rect(1, 1, 13, 8) | dither_fill(2, 2, 12, 7, .2))}</g>' + g(rect(5, 4, 17, 11))
                + f'<g class="mv win">{g(rect(9, 7, 22, 15) | dither_fill(10, 8, 21, 14, .4))}</g>')
    if name == "music":
        out = ""
        hs = [3, 5, 8, 6, 10, 13, 9, 6, 11, 7, 4, 6, 3, 5]
        for i, h in enumerate(hs):
            out += f'<g class="mv eq" style="animation-delay:{-(i*0.17)%1.2:.2f}s">{g({(i*1.7, 8 - h//2 + k) for k in range(h)})}</g>'
        return out
    if name == "sentra":
        base = line(11, 0, 20, 2) | line(11, 0, 2, 2) | line(20, 2, 20, 9) | line(2, 2, 2, 9) | line(20, 9, 11, 16) | line(2, 9, 11, 16)
        sweep = line(4, 2, 18, 2)
        chk = line(7, 8, 10, 11) | line(10, 11, 15, 5)
        return g(base) + f'<g class="mv sweep">{g(sweep)}</g><g class="chk">{g(chk)}</g>'
    return ""

CARDS = {
 "meridius": ("Meridius", "FLAGSHIP", "It watches what you're working on, remembers it, and does the next step in a hidden virtual display. Your cursor stays yours.", ["Swift + AppKit", "Accessibility + SkyLight", "Gemini Live"], "macOS", "90% on a 29-task suite"),
 "lumina": ("Lumina", "THESIS", "Fake news gets flagged while you read, in English and Bengali, across 6 browsers. No extension needed.", ["SwiftUI", "Accessibility API", "Vision", "XGBoost + BanglaBERT"], "macOS", "Thesis app"),
 "scalify": ("Scalify", "", "Drop in a GitHub repo. It plans the launch, writes the posts, and ships them to 10+ platforms by itself.", ["Electron", "OpenClaw", "WebSockets", "Three.js"], "Desktop", "9-step pipeline"),
 "fazr": ("Fazr", "", "Your day, planned around prayer times. Home-screen widgets, offline schedules and a productivity score.", ["SwiftUI", "SwiftData", "WidgetKit", "CoreLocation"], "iOS", "getfazr.vercel.app"),
 "rise": ("Rise", "", "An alarm you set by just saying when, in under 5 seconds. Built so it never fails silently.", ["SwiftUI", "AVFoundation", "Speech", "Live Activities"], "iOS · iPadOS", "Voice alarm"),
 "nexar": ("Nexar", "", "Discord, Classroom, Gmail and Notion go in. One clear study plan comes out.", ["Electron", "React", "TypeScript", "SQLite"], "Desktop", "Study assistant"),
 "music": ("MusicContextAI", "", "It hears the song and reads the lyrics at the same time to work out the mood. +50% Macro-F1 over CNN baselines.", ["PyTorch", "GraphSAGE", "DistilBERT"], "Research", "Multimodal model"),
 "sentra": ("Sentra", "OPEN SOURCE", "Stops a scam payment before the money leaves the wallet, in about 2.3 ms, and explains why in Bangla.", ["Python", "FastAPI", "scikit-learn", "NetworkX"], "Python", "MIT licence"),
}
def wrap(s, n):
    out, cur = [], ""
    for wd in s.split():
        if len(cur) + len(wd) + 1 > n: out.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    return out + ([cur] if cur else [])

def card(theme, key, seed):
    t = TH[theme]; name, badge, desc, chips, plat, status = CARDS[key]; W, H = 600, 640
    lines = wrap(desc, 42)[:4]
    out = svg_open(t, W, H, f"{name}: {desc}", ICON_CSS)
    out += f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="26" fill="{t["card"]}" stroke="{t["line"]}"/>'
    out += f'<g class="dot rv" transform="translate(182 56)">{icon(key)}</g>'
    out += ink(name, 40, 316, 38, 0.2, 0.6, seed, ls=-1)
    if badge:
        bx = 40 + len(name) * 20.5 + 18; bw = 38 + len(badge) * 9.6
        out += (f'<rect x="{bx:.0f}" y="290" width="{bw:.0f}" height="34" rx="17" fill="none" stroke="{t["line2"]}"/>'
                f'<rect x="{bx+15:.0f}" y="303" width="7" height="7" class="live" style="fill:{t["ink"]}"/>'
                f'<text class="mono" x="{bx+30:.0f}" y="312" font-size="12">{badge}</text>')
    for i, l in enumerate(lines):
        out += ink(l, 40, 366 + i*32, 21, 0.5 + i*0.12, 0.6, seed*7 + i, fill=t["muted"])
    x, y = 40, 366 + 32 * (len(lines) - 1) + 42
    for ch in chips:
        w = 32 + len(ch) * 8.1
        if x + w > W - 40: x = 40; y += 46
        out += (f'<g class="rv" style="animation-delay:{1.0 + chips.index(ch)*0.12:.2f}s"><rect x="{x}" y="{y}" width="{w:.0f}" height="36" rx="9" fill="{t["chip"]}" stroke="{t["line"]}"/>'
                f'<text class="mono" x="{x+16}" y="{y+23}" font-size="13.5" style="letter-spacing:0;fill:{t["ink2"]}">{html.escape(ch)}</text></g>')
        x += w + 10
    out += f'<line x1="40" y1="{H-74}" x2="{W-40}" y2="{H-74}" stroke="{t["line"]}"/>'
    out += f'<text x="40" y="{H-38}" font-size="19">{html.escape(plat)}<tspan style="fill:{t["faint"]}"> · {html.escape(status)}</tspan></text>'
    out += f'<rect x="{W-52}" y="{H-50}" width="10" height="10" class="live" style="fill:{t["ink"]}"/>'
    return out + "</svg>"

# ---------------- SIDE QUESTS ----------------
SMALL = [("Obesity Level Classification", "scikit-learn", "Six ML models on a 2,111-sample health dataset. The MLP hit 99% accuracy."),
         ("Mini-Minecraft", "Three.js", "A 3D survival game built with two teammates. I owned the game logic."),
         ("Agro-Consultation", "MERN", "Farmers meet experts in minutes, with separate roles and logins."),
         ("Hotel Management", "PHP + MySQL", "Bookings, rooms and services for admins, staff and guests.")]
def side(theme):
    t = TH[theme]; W, H = 1200, 480
    out = svg_open(t, W, H, "Side quests: " + ", ".join(n for n, _, _ in SMALL))
    out += f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="26" fill="{t["card"]}" stroke="{t["line"]}"/>'
    out += f'<rect x="48" y="52" width="9" height="9" class="live" style="fill:{t["ink"]}"/>' + ink("SIDE QUESTS", 68, 61, 13.5, 0, .4, 21, cls="mono")
    for i, (n, tech, d) in enumerate(SMALL):
        x = 48 + (i % 2) * 570; y = 130 + (i // 2) * 170; dl = wrap(d, 50)[:2]
        out += ink(n, x, y, 25, 0.2 + i*.15, .5, 30+i)
        out += f'<text class="mono rv" x="{x+510}" y="{y-3}" font-size="13" text-anchor="end" style="letter-spacing:0;animation-delay:{.6+i*.15:.2f}s">{html.escape(tech)}</text>'
        for j, l in enumerate(dl): out += ink(l, x, y + 38 + j*26, 19, 0.5 + i*.15, .5, 40+i*3+j, fill=t["muted"])
        out += f'<line class="rv" style="animation-delay:{.8+i*.15:.2f}s" x1="{x}" y1="{y+100}" x2="{x+510}" y2="{y+100}" stroke="{t["line"]}"/>'
    return out + "</svg>"

# ---------------- HONORS ----------------
HON = [("2024", "Aspire Leaders Program", "Aspire Institute, with Harvard Business School faculty"),
       ("2024", "Duke of Edinburgh's International Award", "Bronze Medal and Best Camp Leader"),
       ("2020", "National Merit Scholarship", "HSC Board, after the SSC Board award in 2018"),
       ("2018", "National Topper, SSC Board Exams", "Subject Excellence in Mathematics")]
def honors(theme):
    t = TH[theme]; W, H = 1200, 600
    out = svg_open(t, W, H, "Honors: " + "; ".join(f"{h[1]} ({h[0]})" for h in HON))
    out += f'<rect x="64" y="36" width="9" height="9" class="live" style="fill:{t["ink"]}"/>' + ink("HONORS", 84, 45, 13, 0, .4, 51, cls="mono")
    out += ink("Proof, not promises.", 58, 128, 76, 0.2, 0.9, 52, ls=-3.2)
    for i, (yr, ti, no) in enumerate(HON):
        y = 230 + i * 92
        out += f'<line class="rv" style="animation-delay:{.4+i*.15:.2f}s" x1="64" y1="{y-40}" x2="{W-64}" y2="{y-40}" stroke="{t["line"]}"/>'
        out += ink(yr, 64, y + 4, 15, .5 + i*.15, .4, 60+i, cls="mono")
        out += ink(ti, 190, y, 27, .55 + i*.15, .6, 70+i)
        out += ink(no, 190, y + 32, 19, .7 + i*.15, .6, 80+i, fill=t["muted"])
        cells = dither_fill(0, 0, 5, 5, .55, i)
        out += f'<g class="dot rv" style="animation-delay:{.6+i*.15:.2f}s" transform="translate({W-120} {y-24}) scale(7)">{pulse_dots(cells, .62)}</g>'
    return out + "</svg>"

# ---------------- CLOSING (wave) ----------------
def wave_layer(P, rows, seed, density):
    rnd = random.Random(seed); ph = [rnd.random() * 6.28 for _ in range(4)]
    prof = [0.5 + 0.22*math.sin(2*math.pi*c/P + ph[0]) + 0.13*math.sin(2*math.pi*3*c/P + ph[1]) + 0.07*math.sin(2*math.pi*7*c/P + ph[2]) for c in range(P)]
    cells = []
    for rep in range(2):
        for c in range(P):
            top = rows * (1 - max(0.1, min(0.95, prof[c])))
            for r in range(int(top), rows):
                v = density[0] + density[1] * (r - top) / max(1, rows - top)
                if bayer_on(c + rep*P, r, v): cells.append((c + rep*P, r))
    return cells
def closing(theme):
    t = TH[theme]; W, H = 1200, 640; PITCH = 8; P = W // PITCH
    back = wave_layer(P, 34, 3, (0.10, 0.45)); front = wave_layer(P, 26, 9, (0.20, 0.80))
    extra = (f".wb{{animation:wv {48}s linear infinite}}.wf{{animation:wv {26}s linear infinite}}"
             f"@keyframes wv{{from{{transform:translateX(0)}}to{{transform:translateX(-{W}px)}}}}")
    out = svg_open(t, W, H, "Give me the boring part of your job. I'll build the agent that does it.", extra)
    out += f'<rect width="{W}" height="{H}" rx="30" fill="{t["panel"]}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="29.5" fill="none" stroke="{t["line"]}"/>'
    out += f'<clipPath id="cw"><rect width="{W}" height="{H}" rx="30"/></clipPath><g clip-path="url(#cw)" class="dot">'
    out += f'<g transform="translate(0 {H-34*PITCH})" opacity=".55"><g class="wb"><g transform="scale({PITCH})"><path d="{dpath(back, .55)}"/></g></g></g>'
    out += f'<g transform="translate(0 {H-26*PITCH})"><g class="wf"><g transform="scale({PITCH})">{pulse_dots(front, .62)}</g></g></g></g>'
    out += f'<rect x="{W/2-62}" y="86" width="9" height="9" class="live" style="fill:{t["ink"]}"/>' + ink("LET'S BUILD", W/2+8, 95, 13, 0, .4, 91, cls="mono", anchor="middle")
    out += ink("Give me the boring part", W/2, 196, 66, 0.2, 1.0, 92, ls=-2.8, anchor="middle")
    out += ink("of your job.", W/2, 268, 66, 0.4, 1.0, 93, ls=-2.8, anchor="middle")
    out += ink("I'll build the agent that does it.", W/2, 346, 40, 1.1, 1.0, 94, ls=-1.4, anchor="middle", fill=t["faint"])
    return out + "</svg>"

# ---------------- FOOTER WORDMARK ----------------
def footer(theme):
    t = TH[theme]; W, H = 1200, 360; pitch = 7
    im = Image.open(os.path.join(ROOT, "scripts/src/himel.png")).convert("L").filter(ImageFilter.GaussianBlur(1.2))
    cols, rows = W // pitch, 330 // pitch
    im = im.resize((cols, rows), Image.LANCZOS)
    cells = [(c, r) for r in range(rows) for c in range(cols) if bayer_on(c, r, (im.getpixel((c, r)) / 255.0) * 1.15)]
    bands = 14; by = [[] for _ in range(bands)]
    for c, r in cells: by[min(bands-1, c*bands//cols)].append((c, r))
    extra = ".sh{animation:sh 4.2s ease-in-out infinite}@keyframes sh{0%,100%{opacity:.45}12%{opacity:1}30%{opacity:.45}}"
    body = "".join(f'<path class="sh" style="animation-delay:{b*0.12:.2f}s" d="{dpath(by[b], .6)}"/>' for b in range(bands) if by[b])
    return svg_open(t, W, H, "himel", extra, fonts=False) + f'<g class="dot rv" transform="translate(0 14) scale({pitch})">{body}</g></svg>'

if __name__ == "__main__":
    for th in TH:
        Wf = lambda n, s: open(os.path.join(OUT, f"v2-{n}-{th}.svg"), "w").write(s)
        Wf("hero", hero(th)); Wf("ticker", ticker(th))
        Wf("hdr-work", header(th, "WORK", "Built. Shipped. Measured.", ["Agents that operate real apps, native apps for iPhone and Mac,", "and a model that listens to music."]))
        for i, k in enumerate(CARDS): Wf(f"card-{k}", card(th, k, 100 + i))
        Wf("side", side(th)); Wf("honors", honors(th)); Wf("closing", closing(th)); Wf("footer", footer(th))
    print("v2 written")
