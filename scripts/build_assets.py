#!/usr/bin/env python3
"""Builds the animated SVGs for the profile README (hero, project cards, divider).
Design follows himelmahdi.vercel.app: square Bayer-dither dots, Geist + Geist Mono,
Instrument Serif for the wordmark, hairline cards. Fonts are embedded (OFL), so the
SVGs render the same inside GitHub's image sandbox. Run: python3 scripts/build_assets.py
"""
import base64, os, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.environ.get("FONT_DIR", os.path.join(ROOT, "scripts", "fonts"))
OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)

def font(name):
    return base64.b64encode(open(os.path.join(FONTS, name), "rb").read()).decode()

FACES = f"""
@font-face{{font-family:'Geist';font-weight:400;src:url(data:font/woff2;base64,{font('geist-latin-400-normal.woff2')}) format('woff2')}}
@font-face{{font-family:'Geist';font-weight:600;src:url(data:font/woff2;base64,{font('geist-latin-600-normal.woff2')}) format('woff2')}}
@font-face{{font-family:'Geist Mono';font-weight:400;src:url(data:font/woff2;base64,{font('geist-mono-latin-400-normal.woff2')}) format('woff2')}}
"""
SERIF = f"""@font-face{{font-family:'Instrument Serif';font-weight:400;src:url(data:font/woff2;base64,{font('instrument-serif-latin-400-normal.woff2')}) format('woff2')}}"""
THEMES = {
  "dark":  dict(bg="#08090a", card="#0c0d0f", ink="#f3f4f6", ink2="#d1d5db", muted="#9ca3af", line="#2a2c30", dot="#dce0eb", tag="#16181b"),
  "light": dict(bg="#f4f5f7", card="#ffffff", ink="#0b1220", ink2="#374151", muted="#6b7280", line="#d1d5db", dot="#0b1220", tag="#eceef1"),
}
BAYER = [[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],
         [3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]]

def dots(w, h, density, pitch=10, size=6, bands=8, groups=4):
    """Return {(band, group): path-d} of ON squares from a Bayer-dithered density field."""
    paths = {}
    cols, rows = w // pitch, h // pitch
    for r in range(rows):
        for c in range(cols):
            d = density(c * pitch / w, r * pitch / h)
            if d * 64 > BAYER[r % 8][c % 8]:
                band = min(bands - 1, int(c * bands / cols))
                g = (c * 3 + r * 5) % groups
                x, y = c * pitch, r * pitch
                paths.setdefault((band, g), []).append(f"M{x} {y}h{size}v{size}h-{size}z")
    return paths

def dot_markup(paths, bands=8, groups=4):
    out = []
    for b in range(bands):
        inner = "".join(f'<path class="p p{g}" d="{"".join(paths[(b,g)])}"/>' for g in range(groups) if (b, g) in paths)
        if inner:
            out.append(f'<g class="in" style="animation-delay:{b*0.16:.2f}s">{inner}</g>')
    return "".join(out)

CSS_BASE = """
.in{opacity:0;animation:inn .7s steps(5,end) forwards}
@keyframes inn{to{opacity:1}}
.p{animation:pulse 4.8s ease-in-out infinite}
.p1{animation-delay:-1.2s}.p2{animation-delay:-2.4s}.p3{animation-delay:-3.6s}
@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
.caret{animation:blink 1s steps(1,end) infinite}
@keyframes blink{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){.in,.p,.caret,.t1,.t2,.t3{animation:none!important;opacity:1}.t2,.t3{opacity:0}}
"""

def hero(theme):
    t = THEMES[theme]; W, H = 1200, 420
    def dens(x, y):
        right = max(0.0, (x - 0.45) / 0.55) ** 1.2
        wave = 0.5 + 0.5 * __import__("math").sin(x * 9 + y * 4)
        blob = right * (0.55 + 0.45 * wave) * (1 - 0.45 * abs(y - 0.5) * 2 + 0.1)
        edge = 0.55 if y > 0.93 else 0.0
        return max(0.0, min(1.0, max(blob, edge * (0.6 + 0.4 * x))))
    d = dot_markup(dots(W, H, dens))
    css = FACES + SERIF + CSS_BASE + f"""
.t1,.t2,.t3{{opacity:0;animation:cyc 9s infinite}}
.t2{{animation-delay:3s}}.t3{{animation-delay:6s}}
@keyframes cyc{{0%{{opacity:0}}4%{{opacity:1}}30%{{opacity:1}}34%{{opacity:0}}100%{{opacity:0}}}}
.t1{{animation-name:cyc1}}
@keyframes cyc1{{0%,30%{{opacity:1}}34%,96%{{opacity:0}}100%{{opacity:1}}}}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Himel Hasan, full-stack developer. I build web, mobile and desktop apps end to end, including computer-use agents.">
<style>{css}
text{{fill:{t['ink']}}} .mono{{font-family:'Geist Mono',ui-monospace,monospace;fill:{t['muted']};letter-spacing:.14em}}
.dots{{fill:{t['dot']}}}
</style>
<rect width="{W}" height="{H}" rx="14" fill="{t['bg']}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="13.5" fill="none" stroke="{t['line']}"/>
<g class="dots">{d}</g>
<text class="mono" x="64" y="104" font-size="13">FULL-STACK DEVELOPER · FINAL-YEAR CS · BRAC UNIVERSITY</text>
<text x="60" y="236" font-family="'Instrument Serif',Georgia,serif" font-size="132" font-style="normal">himel</text>
<g font-family="'Geist',system-ui,sans-serif" font-size="27" font-weight="600">
<text class="t1" x="64" y="296">Full-stack: web, mobile and desktop<tspan class="caret">_</tspan></text>
<text class="t2" x="64" y="296">Computer-use agents and native apps<tspan class="caret">_</tspan></text>
<text class="t3" x="64" y="296">Open to tech roles in Bangladesh and remote<tspan class="caret">_</tspan></text>
</g>
<text class="mono" x="64" y="352" font-size="13">DHAKA, BANGLADESH · GRADUATING JANUARY 2027</text>
</svg>"""

def card(theme, name, summary, stack, tag, w=560, h=184):
    t = THEMES[theme]
    lines = wrap(summary, 62)[:3]
    ls = "".join(f'<tspan x="28" dy="{0 if i==0 else 20}">{html.escape(l)}</tspan>' for i, l in enumerate(lines))
    def dens(x, y): return max(0.0, (x - 0.80) / 0.2) * max(0.0, (0.5 - y) / 0.5) * 1.1
    d = dot_markup(dots(w, h, dens, pitch=8, size=5, bands=3, groups=3), bands=3, groups=3)
    css = FACES + CSS_BASE
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{html.escape(name)}: {html.escape(summary)}">
<style>{css}
text{{fill:{t['ink']}}} .mono{{font-family:'Geist Mono',ui-monospace,monospace;fill:{t['muted']}}} .dots{{fill:{t['dot']}}}
</style>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{t['card']}" stroke="{t['line']}"/>
<g class="dots">{d}</g>
<text x="28" y="44" font-family="'Geist',system-ui,sans-serif" font-size="20" font-weight="600">{html.escape(name)}</text>
<text class="mono" x="28" y="66" font-size="11" letter-spacing=".1em">{html.escape(tag.upper())}</text>
<text x="28" y="96" font-family="'Geist',system-ui,sans-serif" font-size="14" style="fill:{t['ink2']}">{ls}</text>
<text class="mono" x="28" y="{h-20}" font-size="11.5">{html.escape(stack)}</text>
</svg>"""

def wrap(s, n):
    out, cur = [], ""
    for wd in s.split():
        if len(cur) + len(wd) + 1 > n: out.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    return out + ([cur] if cur else [])

def divider(theme):
    t = THEMES[theme]; W, H = 1200, 24
    d = dot_markup(dots(W, H, lambda x, y: 0.55 if 0.3 < y < 0.8 else 0, pitch=8, size=4, bands=8, groups=4))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-hidden="true"><style>{CSS_BASE}.dots{{fill:{t['dot']}}}</style><g class="dots">{d}</g></svg>"""

PROJECTS = [
 ("meridius", "Meridius", "A proactive assistant for macOS: it keeps the context of your work and acts on it in a background virtual display. 90% task success on a 29-task suite I built.", "Swift · SwiftUI · Accessibility API · Gemini Live", "Solo project · 2026"),
 ("sentra", "Sentra", "Stops scam payments before the money leaves a mobile wallet: about 2.3 ms per check, with every reason explained in Bangla and English.", "Python · FastAPI · scikit-learn · NetworkX", "Open source · MIT"),
 ("lumina", "Lumina", "Real-time fake-news detection across 6 browsers through the macOS Accessibility API, with no extension. The app for my BRAC University thesis.", "Swift · SwiftUI · Vision · Accessibility API", "Thesis app"),
 ("scalify", "Scalify", "A 9-step autonomous pipeline that plans and runs launch campaigns from one GitHub repo and publishes to 10+ platforms.", "Electron · Node.js · WebSocket · Three.js", "Desktop agent"),
 ("fazr", "Fazr", "An iOS prayer schedule and productivity app with WidgetKit home-screen widgets and an offline-first scheduling system.", "Swift · SwiftUI · WidgetKit · SwiftData", "iOS app"),
 ("music", "MusicContextAI", "A multimodal GNN-BERT model for music: +50% Macro-F1 over 2D CNN baselines, zero-shot text-to-music retrieval.", "Python · PyTorch · Transformers · GraphSAGE", "Research"),
]

if __name__ == "__main__":
    for th in THEMES:
        open(f"{OUT}/hero-{th}.svg", "w").write(hero(th))
        open(f"{OUT}/divider-{th}.svg", "w").write(divider(th))
        for key, name, summ, stack, tag in PROJECTS:
            open(f"{OUT}/card-{key}-{th}.svg", "w").write(card(th, name, summ, stack, tag))
    print("assets written to", OUT)
