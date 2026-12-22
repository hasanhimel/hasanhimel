#!/usr/bin/env python3
"""Minimal animated profile README (v3).
Project icons = the exact frames of himelmahdi-portfolio's src/lib/dotart.ts, dithered by the exact
DitherCanvas algorithm (Bayer 8x8, dot buckets 0.45/0.65/0.82/1, cell 4, dot 1.75). Frames come from
scripts/src/extract-art.mjs. The closing wave is a line-for-line port of Contact.tsx's horizon().
Run: python3 scripts/build_v3.py"""
import os, sys, json, math, html, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_assets import FACES, OUT
from build_site import TH
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FR = json.load(open(os.path.join(ROOT, "scripts/src/art-frames.json")))
ALPHA = [0.45, 0.65, 0.82, 1.0]
DOT = 1.75 / 4; OFF = (1 - DOT) / 2          # DitherCanvas: d = dot, o = (pitch - d) / 2, in cell units

CSS = """
.ch{fill-opacity:0;animation:chin 1s steps(1,end) forwards}
@keyframes chin{0%{fill-opacity:0}25%{fill-opacity:.35}45%{fill-opacity:0}70%{fill-opacity:.7}100%{fill-opacity:1}}
.blink{animation:blink 1.6s steps(2,end) infinite}@keyframes blink{50%{opacity:.2}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.ch{fill-opacity:1}}
"""
def open_svg(t, W, H, label, extra="", fonts=True):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(label)}">'
            f'<style>{FACES if fonts else ""}{CSS}{extra}text{{fill:{t["ink"]};font-family:"Geist",system-ui,sans-serif}}'
            f'.mono{{font-family:"Geist Mono",ui-monospace,monospace;fill:{t["muted"]};letter-spacing:.14em}}.dot{{fill:{t["dot"]}}}</style>')

def ink(text, x, y, size, delay=0.0, spread=0.8, seed=1, weight=400, fill=None, ls=0, cls="", anchor="start"):
    rnd = random.Random(seed)
    sp = "".join(f'<tspan class="ch" style="animation-delay:{delay + rnd.random()*spread:.2f}s">{html.escape(c)}</tspan>' for c in text)
    f = f' style="fill:{fill}"' if fill else ""
    return f'<text xml:space="preserve" class="{cls}" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" letter-spacing="{ls}" text-anchor="{anchor}"{f}>{sp}</text>'

def dpath(cells, s):
    out, px, py = [], 0, 0
    for c, r in sorted(cells, key=lambda k: (k[1], k[0])):
        out.append(f"m{c-px:g} {r-py:g}h{s:g}v{s:g}h-{s:g}z"); px, py = c, r
    return "M0 0" + "".join(out)

def frames_svg(frames, period, cls):
    """Discrete frame animation: every frame is the 4 DitherCanvas opacity buckets."""
    n = len(frames)
    sets = [{(c[0], c[1], b) for b, cells in enumerate(f) for c in cells} for f in frames]
    static = set.intersection(*sets)
    frames = [[[tuple(c) for c in cells if (c[0], c[1], b) not in static] for b, cells in enumerate(f)] for f in frames]
    st = "".join(f'<path fill-opacity="{ALPHA[b]}" d="{dpath([(x, y) for x, y, bb in static if bb == b], DOT)}"/>' for b in range(4) if any(bb == b for _, _, bb in static))
    css = f".{cls}{{opacity:0;animation:{cls} {period:.2f}s steps(1,end) infinite}}@keyframes {cls}{{0%{{opacity:1}}{100/n:.3f}%{{opacity:0}}100%{{opacity:0}}}}"
    body = ""
    for k, buckets in enumerate(frames):
        paths = "".join(f'<path fill-opacity="{ALPHA[b]}" d="{dpath(cells, DOT)}"/>' for b, cells in enumerate(buckets) if cells)
        body += f'<g class="{cls}" style="animation-delay:{k*period/n - period:.3f}s">{paths}</g>'
    return css, st + body

# ---------------- hero (minimal) ----------------
def hero(theme):
    t = TH[theme]; W, H = 1200, 400; cell = 5.2
    css, body = frames_svg(FR["act"], 3.6, "fa")
    out = open_svg(t, W, H, "Himel Hasan. Full-stack developer and computer-use agent expert. I build software that uses a computer like you do.", css)
    out += f'<rect width="{W}" height="{H}" rx="28" fill="{t["panel"]}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="27.5" fill="none" stroke="{t["line"]}"/>'
    out += f'<g class="dot" transform="translate(788 84) scale({cell}) translate({OFF} {OFF})">{body}</g>'
    out += f'<rect x="64" y="92" width="9" height="9" class="blink" style="fill:{t["ink"]}"/>'
    out += ink("FULL-STACK DEVELOPER · COMPUTER-USE AGENT EXPERT", 84, 101, 13, 0, .6, 2, cls="mono")
    out += ink("Himel Hasan.", 58, 202, 96, .2, .9, 3, ls=-4)
    out += ink("I build software that uses a computer like you do.", 64, 262, 26, .9, .8, 4, weight=600)
    out += ink("Final-year CS at BRAC University · Dhaka · Open to work", 64, 310, 20, 1.3, .8, 5, fill=t["muted"])
    return out + "</svg>"

# ---------------- section header ----------------
def header(theme, kicker, title, lead):
    t = TH[theme]; W, H = 1200, 200
    out = open_svg(t, W, H, f"{title} {lead}")
    out += f'<rect x="64" y="40" width="9" height="9" class="blink" style="fill:{t["ink"]}"/>' + ink(kicker, 84, 49, 13, 0, .4, 11, cls="mono")
    out += ink(title, 58, 124, 64, .2, .8, 12, ls=-2.6)
    out += ink(lead, 64, 170, 22, .7, .7, 13, fill=t["muted"])
    return out + "</svg>"

# ---------------- cards ----------------
CARDS = [
 ("meridius", "meridius", "Meridius", "Flagship", "Remembers what you're working on and does the next step for you, in a hidden virtual display.", "Swift · AppKit · Accessibility API", "macOS", 3.2),
 ("lumina", "lumina", "Lumina", "Thesis", "Flags fake news while you read, in English and Bengali, across 6 browsers.", "SwiftUI · Vision · BanglaBERT", "macOS", 3.55),
 ("scalify", "scalify", "Scalify", "", "Give it a GitHub repo. It plans the launch and posts it to 10+ platforms.", "Electron · Node.js · WebSockets", "Desktop", 3.9),
 ("fazr", "fazr", "Fazr", "", "Plans your day around prayer times, with home-screen widgets.", "SwiftUI · WidgetKit · SwiftData", "iOS", 4.25),
 ("rise", "rise", "Rise", "", "An alarm you set by voice in under 5 seconds.", "SwiftUI · AVFoundation · Speech", "iOS · iPadOS", 4.6),
 ("nexar", "nexar", "Nexar", "", "Turns Discord, Classroom, Gmail and Notion into one study plan.", "Electron · React · SQLite", "Desktop", 4.95),
 ("music", "music", "MusicContextAI", "", "Hears a song and reads its lyrics at once to read the mood.", "PyTorch · GraphSAGE · DistilBERT", "Research", 5.3),
 ("sentra", "verify", "Sentra", "Open source", "Stops scam payments before the money leaves a mobile wallet.", "Python · FastAPI · scikit-learn", "Python", 3.6),
 ("medpass", "medpass", "MedPass", "Open source", "Blocks double doses, and catches notes that disagree with the medicine record.", "Java · Spring Boot · PostgreSQL", "Java", 4.0),
]
def wrap(s, n):
    out, cur = [], ""
    for wd in s.split():
        if len(cur) + len(wd) + 1 > n: out.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    return out + ([cur] if cur else [])

def card(theme, key, art, name, badge, desc, stack, plat, period):
    t = TH[theme]; W, H = 600, 470; cell = 520 / 80
    css, body = frames_svg(FR[art], period, "f" + key[:3])
    out = open_svg(t, W, H, f"{name}: {desc}", css)
    out += f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="24" fill="{t["card"]}" stroke="{t["line"]}"/>'
    out += f'<g class="dot" transform="translate(40 34) scale({cell:.3f}) translate({OFF} {OFF})">{body}</g>'
    out += f'<text x="40" y="318" font-size="32" letter-spacing="-.8">{html.escape(name)}</text>'
    if badge:
        bx = 40 + len(name) * 17.6 + 16; bw = 30 + len(badge) * 8.6
        out += (f'<rect x="{bx:.0f}" y="296" width="{bw:.0f}" height="28" rx="14" fill="none" stroke="{t["line2"]}"/>'
                f'<text class="mono" x="{bx+15:.0f}" y="314" font-size="11.5">{html.escape(badge.upper())}</text>')
    for i, l in enumerate(wrap(desc, 48)[:2]):
        out += f'<text x="40" y="{360 + i*29}" font-size="19.5" style="fill:{t["muted"]}">{html.escape(l)}</text>'
    out += f'<line x1="40" y1="{H-66}" x2="{W-40}" y2="{H-66}" stroke="{t["line"]}"/>'
    out += f'<text class="mono" x="40" y="{H-32}" font-size="12.5" style="letter-spacing:.04em">{html.escape(plat.upper())}</text>'
    out += f'<text class="mono" x="{W-40}" y="{H-32}" font-size="12.5" text-anchor="end" style="letter-spacing:0">{html.escape(stack)}</text>'
    return out + "</svg>"

# ---------------- closing: Contact.tsx horizon(), ported line for line ----------------
BAYER8 = None
def bayer8():
    cur = [[0]]; size = 1
    while size < 8:
        nxt = [[0] * (size * 2) for _ in range(size * 2)]
        for y in range(size):
            for x in range(size):
                v = cur[y][x] * 4
                nxt[y][x] = v; nxt[y][x + size] = v + 2; nxt[y + size][x] = v + 3; nxt[y + size][x + size] = v + 1
        cur = nxt; size *= 2
    return [[(v + 0.5) / 64 for v in r] for r in cur]

def horizon_frame(cols, rows, time, B):
    t = time * 0.35; buckets = [[], [], [], []]
    for x in range(cols):
        nx = x / cols
        ridge = 0.6 + 0.12 * math.sin(nx * 7.1 + 1.3 + t) + 0.06 * math.sin(nx * 17.3 - t * 1.7) + 0.03 * math.sin(nx * 41 + t * 2.3)
        shade = 0.55 + 0.45 * math.sin(nx * 3.1 + 0.4 - t * 0.5) ** 2
        for y in range(rows):
            ny = y / rows
            v = 0.55 + (ny - ridge) * 1.2 if ny > ridge else max(0, 0.5 - (ridge - ny) * 4.5)
            v *= shade
            v = max(0, min(255, v * 255)) // 1 / 255          # canvas stores 8-bit grey
            if v > B[y & 7][x & 7]: buckets[min(3, int(v * 4))].append((x, y))
    return buckets

def closing(theme):
    t = TH[theme]; W, H = 1200, 560; cell = 8; cols, rows = W // cell, 34
    B = bayer8(); nF = 14; span = 6.0
    fr = [horizon_frame(cols, rows, k * span / nF, B) for k in range(nF)]
    order = list(range(nF)) + list(range(nF - 2, 0, -1))           # ping-pong so the drift never jumps
    period = len(order) * span / nF
    dot = 2 / 5; off = (1 - dot) / 2                                 # Contact uses cell 5, dot 2
    defs = "".join(f'<g id="h{k}">' + "".join(f'<path fill-opacity="{ALPHA[b]}" d="{dpath(c, dot)}"/>' for b, c in enumerate(f) if c) + "</g>" for k, f in enumerate(fr))
    n = len(order)
    css = f".hz{{opacity:0;animation:hz {period:.2f}s steps(1,end) infinite}}@keyframes hz{{0%{{opacity:1}}{100/n:.3f}%{{opacity:0}}100%{{opacity:0}}}}"
    slots = "".join(f'<use href="#h{k}" class="hz" style="animation-delay:{i*period/n - period:.3f}s"/>' for i, k in enumerate(order))
    out = open_svg(t, W, H, "Give me the boring part of your job. I'll build the agent that does it.", css)
    out += f'<rect width="{W}" height="{H}" rx="28" fill="{t["card"]}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="27.5" fill="none" stroke="{t["line"]}"/>'
    out += f'<clipPath id="cc"><rect width="{W}" height="{H}" rx="28"/></clipPath>'
    out += f'<g clip-path="url(#cc)"><g class="dot" transform="translate(0 {H - rows*cell}) scale({cell}) translate({off} {off})"><defs>{defs}</defs>{slots}</g></g>'
    out += ink("Give me the boring part of your job.", W/2, 150, 54, 0, 1.0, 21, ls=-2.2, anchor="middle")
    out += ink("I'll build the agent that does it.", W/2, 216, 54, .5, 1.0, 22, ls=-2.2, anchor="middle", fill=t["faint"])
    return out + "</svg>"

if __name__ == "__main__":
    for th in TH:
        Wf = lambda n, s: open(os.path.join(OUT, f"v3-{n}-{th}.svg"), "w").write(s)
        Wf("hero", hero(th))
        Wf("hdr", header(th, "WORK", "Things I've built.", "Agents that operate real apps, native iPhone and Mac apps, and research models."))
        for c in CARDS: Wf(f"card-{c[0]}", card(th, *c))
        Wf("closing", closing(th))
    print("v3 written")
