#!/usr/bin/env python3
"""Animated 'computer use' demo for the profile README: observe -> plan -> act -> verify.
Same design as the rest of the profile (dither dots, Geist, hairlines). Pure SVG + CSS, no scripts.
Run: python3 scripts/build_demo.py   (reuses the helpers in build_assets.py)"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_assets import FACES, SERIF, THEMES, dots, dot_markup, OUT

T = 14.0
def p(t): return f"{t / T * 100:.2f}%"

def fade(name, t_in, t_out, f=0.3):
    return (f"@keyframes {name}{{0%{{opacity:0}}{p(t_in)}{{opacity:0}}{p(t_in+f)}{{opacity:1}}"
            f"{p(t_out)}{{opacity:1}}{p(t_out+f)}{{opacity:0}}100%{{opacity:0}}}}"
            f".{name}{{animation:{name} {T}s infinite}}")

def build(theme):
    t = THEMES[theme]
    W, H = 1200, 600
    css = [FACES, SERIF]
    css.append(f"""
text{{fill:{t['ink']};font-family:'Geist',system-ui,sans-serif}}
.mono{{font-family:'Geist Mono',ui-monospace,monospace;fill:{t['muted']};letter-spacing:.12em}}
.mut{{fill:{t['muted']}}} .dots{{fill:{t['dot']}}} .p{{animation:pulse 4.8s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.caret{{animation:blink 1s steps(1,end) infinite}} @keyframes blink{{50%{{opacity:0}}}}
""")
    # visibility windows
    css += [fade("axA", 0.4, 4.2), fade("axB", 0.8, 4.2), fade("axC", 1.2, 4.2),
            fade("c1", 0.3, 2.8), fade("c2", 2.8, 4.4), fade("c3", 4.4, 7.2), fade("c4", 7.2, 8.8),
            fade("c5", 8.8, 11.4), fade("c6", 11.4, 13.6), fade("done", 11.4, 13.6),
            fade("row", 8.9, 13.6, 0.4), fade("ok", 9.4, 13.6), fade("s1", 0.3, 2.8, 0.2), fade("s2", 2.8, 4.4, 0.2),
            fade("s3", 4.4, 8.8, 0.2), fade("s4", 8.8, 11.4, 0.2), fade("plan", 3.0, 4.4)]
    # cursor path
    stops = [(0, 150, 470, 0), (4.2, 150, 470, 0), (4.5, 150, 470, 1), (5.0, 330, 196, 1), (7.4, 330, 196, 1),
             (8.0, 612, 462, 1), (11.2, 612, 462, 1), (11.6, 612, 462, 0), (14, 150, 470, 0)]
    css.append("@keyframes cur{" + "".join(f"{p(a)}{{transform:translate({x}px,{y}px);opacity:{o}}}" for a, x, y, o in stops) + "}")
    css.append(f".cur{{animation:cur {T}s infinite ease-in-out}}")
    # click ripples
    for nm, t0 in (("r1", 5.0), ("r2", 8.0)):
        css.append(f"@keyframes {nm}{{0%{{opacity:0;transform:scale(.2)}}{p(t0)}{{opacity:0;transform:scale(.2)}}{p(t0+.05)}{{opacity:.9;transform:scale(.3)}}"
                   f"{p(t0+.6)}{{opacity:0;transform:scale(1.5)}}100%{{opacity:0;transform:scale(1.5)}}}}.{nm}{{animation:{nm} {T}s infinite;transform-box:fill-box;transform-origin:center}}")
    # typing reveal (cover shrinks right to left)
    css.append(f"@keyframes typ{{0%,{p(5.4)}{{transform:scaleX(1)}}{p(7.0)}{{transform:scaleX(0)}}{p(13.6)}{{transform:scaleX(0)}}{p(13.9)}{{transform:scaleX(1)}}100%{{transform:scaleX(1)}}}}"
               f".typ{{animation:typ {T}s infinite steps(13,end);transform-box:fill-box;transform-origin:right}}")
    # title field focus + save press
    css.append(f"@keyframes foc{{0%,{p(4.9)}{{opacity:0}}{p(5.1)}{{opacity:1}}{p(8.0)}{{opacity:1}}{p(8.2)}{{opacity:0}}100%{{opacity:0}}}}.foc{{animation:foc {T}s infinite}}")
    css.append(f"@keyframes press{{0%,{p(7.95)}{{transform:scale(1)}}{p(8.1)}{{transform:scale(.94)}}{p(8.4)}{{transform:scale(1)}}100%{{transform:scale(1)}}}}.press{{animation:press {T}s infinite;transform-box:fill-box;transform-origin:center}}")
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}.typ{transform:scaleX(0)}.cur,.axA,.axB,.axC,.plan{opacity:0}.c1,.c2,.c3,.c4,.c5,.s1,.s2,.s3,.s4,.foc{opacity:0}}")

    # ---- decorative dither
    def dens_head(x, y): return max(0.0, (x - 0.72) / 0.28) * (1 - y) * 0.9
    head = dot_markup(dots(W, 80, dens_head, pitch=8, size=5, bands=6, groups=4), bands=6, groups=4).replace('class="in" style="', 'class="in" style="opacity:1;animation:none;')
    # ---- layout
    ax, ay, aw, ah = 48, 100, 652, 400     # app window
    px, py, pw, ph = 730, 100, 422, 400    # panel
    stages = [("s1", "01", "Observe", "Read the screen through the Accessibility API"),
              ("s2", "02", "Plan", "Split the task into small steps"),
              ("s3", "03", "Act", "Click and type like a person would"),
              ("s4", "04", "Verify", "Check the live screen before the next step")]
    rows = ""
    for i, (cls, n, ti, de) in enumerate(stages):
        y = py + 56 + i * 66
        rows += (f'<rect class="{cls}" x="{px+14}" y="{y}" width="{pw-28}" height="56" rx="8" fill="{t["tag"]}" stroke="{t["line"]}"/>'
                 f'<text class="mono" x="{px+30}" y="{y+23}" font-size="11">{n}</text>'
                 f'<text x="{px+66}" y="{y+24}" font-size="18" font-weight="600">{ti}</text>'
                 f'<text class="mut" x="{px+66}" y="{y+43}" font-size="13">{html.escape(de)}</text>')
    caps = [("c1", "Reading the screen through the Accessibility API"), ("c2", "Plan: click Title, type, click Save, check"),
            ("c3", "Click the Title field, then type the title"), ("c4", "Click Save"),
            ("c5", "Check the live screen: is the note in the list?"), ("c6", "Yes. Task complete")]
    capsvg = "".join(f'<text class="{c}" x="{px+60}" y="{py+ph-24}" font-size="14" font-weight="600">{html.escape(s)}</text>' for c, s in caps)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Animated illustration of a computer-use agent: it observes the screen, plans, clicks and types, then verifies the result.">
<style>{''.join(css)}</style>
<rect width="{W}" height="{H}" rx="14" fill="{t['bg']}"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="13.5" fill="none" stroke="{t['line']}"/>
<g class="dots">{head}</g>
<text class="mono" x="48" y="38" font-size="12">COMPUTER USE · LIVE</text>
<text x="46" y="78" font-family="'Instrument Serif',Georgia,serif" font-size="40" style="font-family:'Instrument Serif',Georgia,serif">An agent that uses the computer like you do</text>

<!-- app window -->
<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="10" fill="{t['card']}" stroke="{t['line']}"/>
<line x1="{ax}" y1="{ay+32}" x2="{ax+aw}" y2="{ay+32}" stroke="{t['line']}"/>
<g fill="{t['muted']}"><rect x="{ax+14}" y="{ay+12}" width="8" height="8"/><rect x="{ax+28}" y="{ay+12}" width="8" height="8" opacity=".6"/><rect x="{ax+42}" y="{ay+12}" width="8" height="8" opacity=".3"/></g>
<text class="mono" x="{ax+66}" y="{ay+21}" font-size="11">NOTES · BACKGROUND VIRTUAL DISPLAY</text>
<line x1="{ax+182}" y1="{ay+32}" x2="{ax+182}" y2="{ay+ah}" stroke="{t['line']}"/>
<text class="mono" x="{ax+16}" y="{ay+60}" font-size="10.5">ALL NOTES</text>
<text x="{ax+16}" y="{ay+92}" font-size="14">Meeting notes</text>
<text x="{ax+16}" y="{ay+124}" font-size="14">Ideas</text>
<g class="row"><rect x="{ax+8}" y="{ay+136}" width="166" height="28" rx="6" fill="{t['tag']}" stroke="{t['ink']}" stroke-opacity=".5"/><text x="{ax+16}" y="{ay+155}" font-size="14" font-weight="600">Weekly report</text></g>
<text class="mono" x="{ax+206}" y="{ay+60}" font-size="10.5">TITLE</text>
<rect x="{ax+206}" y="{ay+70}" width="410" height="40" rx="6" fill="{t['bg']}" stroke="{t['line']}"/>
<g><text x="{ax+220}" y="{ay+96}" font-size="17" font-weight="600">Weekly report</text><rect class="typ" x="{ax+214}" y="{ay+76}" width="200" height="28" fill="{t['bg']}"/></g>
<rect class="foc" x="{ax+206}" y="{ay+70}" width="410" height="40" rx="6" fill="none" stroke="{t['ink']}" stroke-width="1.5"/>
<text class="mono" x="{ax+206}" y="{ay+142}" font-size="10.5">NOTE</text>
<g fill="{t['line']}"><rect x="{ax+206}" y="{ay+156}" width="410" height="8" rx="2"/><rect x="{ax+206}" y="{ay+178}" width="360" height="8" rx="2"/><rect x="{ax+206}" y="{ay+200}" width="390" height="8" rx="2"/><rect x="{ax+206}" y="{ay+222}" width="250" height="8" rx="2"/></g>
<g class="press"><rect x="{ax+516}" y="{ay+332}" width="100" height="36" rx="8" fill="{t['ink']}"/><text x="{ax+566}" y="{ay+355}" font-size="15" font-weight="600" text-anchor="middle" style="fill:{t['bg']}">Save</text></g>
<g class="ok"><circle cx="{ax+160}" cy="{ay+150}" r="9" fill="{t['ink']}"/><path d="M{ax+155.5} {ay+150.5}l3 3 6-6.5" fill="none" stroke="{t['bg']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>

<!-- accessibility outlines (what the agent sees) -->
<g fill="none" stroke="{t['ink']}" stroke-width="1.5" stroke-dasharray="5 4">
<g class="axA"><rect x="{ax+6}" y="{ay+74}" width="170" height="104" rx="6"/></g>
<g class="axB"><rect x="{ax+202}" y="{ay+66}" width="418" height="48" rx="8"/></g>
<g class="axC"><rect x="{ax+510}" y="{ay+326}" width="112" height="48" rx="10"/></g></g>
<g class="mono" font-size="10.5">
<g class="axA"><text x="{ax+14}" y="{ay+194}">AXList · notes</text></g>
<g class="axB"><text x="{ax+616}" y="{ay+62}" text-anchor="end" style="fill:{t['ink']}">AXTextField · Title</text></g>
<g class="axC"><text x="{ax+510}" y="{ay+392}" style="fill:{t['ink']}">AXButton · Save</text></g></g>

<!-- cursor + clicks -->
<circle class="r1" cx="330" cy="196" r="22" fill="none" stroke="{t['ink']}" stroke-width="2"/>
<circle class="r2" cx="612" cy="462" r="22" fill="none" stroke="{t['ink']}" stroke-width="2"/>
<g class="cur"><path d="M0 0L0 17L4.6 13L7.6 20.4L10.4 19.2L7.4 12L13 12Z" fill="{t['ink']}" stroke="{t['bg']}" stroke-width="1.5" stroke-linejoin="round"/></g>

<!-- panel -->
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{t['card']}" stroke="{t['line']}"/>
<text class="mono" x="{px+18}" y="{py+28}" font-size="11">TASK</text>
<text x="{px+62}" y="{py+29}" font-size="14" font-weight="600">Save a note called “Weekly report”</text>
{rows}
<line x1="{px+14}" y1="{py+ph-52}" x2="{px+pw-14}" y2="{py+ph-52}" stroke="{t['line']}"/>
<text class="mono" x="{px+18}" y="{py+ph-24}" font-size="11">NOW</text>
{capsvg}

<text class="mono" x="48" y="534" font-size="11.5">THE SAME LOOP RUNS INSIDE MERIDIUS: IT CHECKS THE LIVE SCREEN BEFORE EVERY STEP.</text>
<text class="mono" x="48" y="556" font-size="11.5">IT WORKS IN A BACKGROUND VIRTUAL DISPLAY, SO YOUR OWN SCREEN IS NEVER TAKEN OVER.</text>
<text class="mono" x="48" y="578" font-size="11.5" style="opacity:.7">AN ILLUSTRATION OF THE LOOP, NOT A RECORDING.</text>
</svg>"""
    return svg

if __name__ == "__main__":
    for th in THEMES:
        open(os.path.join(OUT, f"demo-{th}.svg"), "w").write(build(th))
    print("demo written")
