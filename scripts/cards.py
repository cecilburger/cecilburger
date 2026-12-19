"""Draws the night kitchen: the shop banner, one animated station per project and the profile picture."""
import os
from kit import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
put = lambda n, s: open(f"{OUT}/{n}.svg", "w").write(s)
STEEL, STEEL2, EDGE, GOLD, GOLD2 = "#2a323d", "#1d242d", "#465160", "#e9a13b", "#b8701f"
at = lambda x, y, b, s=1: f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
an = lambda c, b, d=0: f'<g class="{c}" style="animation-delay:{d}s">{b}</g>'
R = lambda x, y, w, h, c, r=4, e="": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'

# things on the menu, standing on y=0 and centred on x=0
PATTY = R(-30, -15, 60, 15, "#5e2f1e", 7) + R(-30, -15, 60, 9, "#8f4e34", 4.5) + R(-20, -12, 12, 3, "#b56d4e", 1.5) + R(6, -11, 15, 3, "#b56d4e", 1.5)
NUG = f'<path d="M-17-3Q-22-13-12-18Q-3-24 8-20Q20-18 18-8Q17 1 6 0Q-10 3-17-3Z" fill="{GOLD}"/><path d="M-17-3Q-10 3 6 0Q17 1 18-8Q12-3 2-5Q-10-3-19-8Q-19-6-17-3Z" fill="{GOLD2}"/><circle cx="-5" cy="-13" r="1.800" fill="#ffd08a"/><circle cx="6" cy="-15" r="1.500" fill="#ffd08a"/>'
def sticks(xs, h=58): return "".join(f'<g transform="translate({x} 0) rotate({r})">{R(-4.5, -h-d, 9, h, CHEDDAR, 2)}{R(1.5, -h-d, 3, h, "#d9a93a", 1)}</g>' for x, d, r in xs)
FAN = [(-22,10,-9),(-11,20,-5),(0,14,0),(11,22,4),(22,12,9),(-16,4,-3),(6,6,2),(17,3,6)]
FRIES = sticks(FAN, 46) + f'<path d="M-31-40Q0-26 31-40L25-3Q24 0 21 0H-21Q-24 0-25-3Z" fill="{TOMATO}"/><path d="M8-30Q20-33 31-40L25-3Q24 0 21 0H6Z" fill="#d9574f"/>'
CUP = f'<path d="M6-66L13-94H24" fill="none" stroke="{TOMATO}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M-24-60H24L19-4Q18.500 0 15 0H-15Q-18.500 0-19-4Z" fill="{BLUE}"/><path d="M8-60H24L19-4Q18.500 0 15 0H6Z" fill="#5a9fd6"/>{R(-28,-67,56,9,FG,4)}'
BURGER = at(-50, -84, MARK_TOP + MARK_LOW)
box = lambda: f'<path d="M-46-34H46L39-3Q38 0 35 0H-35Q-38 0-39-3Z" fill="{TOMATO}"/><path d="M16-34H46L39-3Q38 0 35 0H14Z" fill="#d9574f"/>'
steam = lambda x, y, d: an("steam", f'<path d="M{x} {y}q-7-9 0-18t0-18" fill="none" stroke="{DIM}" stroke-width="3" stroke-linecap="round"/>', d)

CSS = """.flip{animation:flip 3.2s cubic-bezier(.35,0,.65,1) infinite;transform-box:fill-box;transform-origin:center}@keyframes flip{0%,18%{transform:none}28%{transform:translateY(-62px) rotate(170deg)}38%{transform:translateY(-84px) rotate(270deg)}48%{transform:translateY(-62px) rotate(370deg)}60%,100%{transform:rotate(540deg)}}
.spat{animation:spat 3.2s ease-in-out infinite;transform-box:fill-box;transform-origin:100% 0}@keyframes spat{0%,10%,40%,100%{transform:none}22%{transform:rotate(13deg) translateY(-9px)}}
.fire{animation:fire .5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}@keyframes fire{from{transform:scaleY(.65)}to{transform:scaleY(1.1)}}
.steam{animation:steam 2.6s ease-out infinite backwards}@keyframes steam{0%{opacity:0;transform:translateY(10px)}35%{opacity:.6}100%{opacity:0;transform:translateY(-16px)}}
.dip{animation:dip 4.5s ease-in-out infinite}@keyframes dip{0%,12%,88%,100%{transform:translateY(-36px)}28%,70%{transform:none}}
.bub{animation:bub 1.3s ease-in infinite backwards}@keyframes bub{0%{opacity:0;transform:translateY(22px)}40%{opacity:1}100%{opacity:0;transform:none}}
.fall{animation:fall 3.6s cubic-bezier(.5,0,.9,.6) infinite backwards}@keyframes fall{0%{transform:translateY(-130px) rotate(-120deg)}22%,100%{transform:none}}
.fill{animation:fill 5s linear infinite;transform-box:fill-box;transform-origin:50% 100%}@keyframes fill{0%,8%{transform:scaleY(0)}62%,100%{transform:none}}
.pour{animation:pour 5s steps(1) infinite}@keyframes pour{0%,6%{opacity:0}7%,61%{opacity:1}62%,100%{opacity:0}}
.print{animation:print 5s steps(9) infinite}@keyframes print{0%{transform:translateY(104px)}55%,100%{transform:none}}
.neon{animation:neon 5s infinite}@keyframes neon{0%,91%,94%,97%,100%{opacity:1}92.500%,95.500%{opacity:.45}}
.arrow{animation:arrow 1.4s ease-in-out infinite}@keyframes arrow{50%{transform:translateY(7px)}}
"""

def grill(n):
    "n patties wide; the second one gets flipped. Cooking surface is y=0"
    w = n * 78 + 16
    g = steam(-w/2+46, -26, 0) + steam(w/2-40, -26, 1.2)
    for i in range(n):
        x = -w/2 + 47 + i * 78
        g += at(x, 0, an("flip", PATTY) if i == 1 else PATTY)
    x = -w/2 + 47 + 78
    g += an("spat", f'<path d="M{x-24} 1H{x+22}L{x+66}-26" fill="none" stroke="#aab4c0" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/><path d="M{x+64}-25L{x+92}-42" stroke="{TOMATO}" stroke-width="9" stroke-linecap="round"/>')
    g += R(-w/2, 3, w, 11, EDGE, 3) + "".join(at(-w/2+26+i*(w-52)/(n*2), 40, an("fire", f'<path d="M0 0C-12-5-7-15 0-25C7-15 12-5 0 0Z" fill="{BUN}"/><path d="M0 0C-5-3-4-8 0-13C4-8 5-3 0 0Z" fill="{CHEDDAR}"/>', i*.13)) for i in range(n*2+1))
    return g

def station(name, title, line, art):
    b = (f'<clipPath id="k"><rect x="2" y="2" width="396" height="168" rx="11"/></clipPath><g clip-path="url(#k)"><rect width="400" height="170" fill="#11171f"/><path d="M0 43H400M0 86H400M0 129H400M50 0V43M150 0V43M250 0V43M350 0V43M100 43V86M200 43V86M300 43V86M50 86V129M150 86V129M250 86V129M350 86V129" stroke="#18202a" stroke-width="2"/>{art}</g>'
         f'<path d="M2 170H398" stroke="{LINE}" stroke-width="2"/><text class="b" x="22" y="204" style="font-size:21px">{title}</text><text x="22" y="230" style="font-size:15px;fill:{DIM}">{line}</text>')
    put("station-" + name, svg(400, 250, f"{title}: {line}", b, CSS))

station("grill", "AI CRM", "Every chat, hot off one grill", at(200, 128, grill(3)))
mesh = "".join(f'<path d="M{x} 70V126" stroke="#8793a1" stroke-width="1.500"/>' for x in range(138, 264, 11)) + "".join(f'<path d="M130 {y}H270" stroke="#8793a1" stroke-width="1.500"/>' for y in (84, 98, 112))
fry = an("dip", at(200, 122, sticks([(-54+i*9, [4, 15, 8, 20, 2, 13][i % 6], [-5, 3, -2, 5, 0, -4, 4][i % 7]) for i in range(13)], 46)) + mesh + f'<path d="M128 70H272L264 126H136Z" fill="none" stroke="#aab4c0" stroke-width="3.500"/><path d="M272 72L340 50" stroke="#aab4c0" stroke-width="5" stroke-linecap="round"/><path d="M326 54.500L352 46" stroke="{TOMATO}" stroke-width="10" stroke-linecap="round"/>')
station("fryer", "WhatsApp automation", "Repeat work goes in the fryer", steam(150, 60, .4) + steam(250, 58, 1.5) + fry + f'<path d="M98 96H302V170H98Z" fill="{GOLD}" opacity=".78"/>' + "".join(an("bub", f'<circle cx="{x}" cy="{104+(x%3)*7}" r="{3+x%3}" fill="#ffe2ad"/>', (x*7 % 13)/10) for x in range(114, 294, 14)) + R(88, 132, 224, 44, STEEL) + R(88, 90, 12, 60, EDGE, 3) + R(300, 90, 12, 60, EDGE, 3) + f'<circle cx="120" cy="152" r="6" fill="{LEAF}"/>' + R(250, 148, 42, 8, EDGE))
pile = [(-24, -20, 0), (22, -22, .5), (-1, -32, 1.0), (-28, -36, 1.5), (26, -38, 2.0), (0, -50, 2.5)]
station("nuggets", "Lead bot", "Bite-sized replies, real leads", at(200, 168, at(0, 0, "".join(at(x, y, an("fall", NUG, d*.9)) for x, y, d in pile), 1.35) + at(0, 0, box(), 1.7)) + at(330, 168, NUG, 1.2) + at(72, 168, NUG, 1.2))
station("soda", "Creator data", "Pours straight into dashboards", R(112, 12, 176, 46, STEEL, 8) + R(112, 12, 28, 158, STEEL2, 6) + f'<circle cx="232" cy="35" r="7" fill="{TOMATO}"/><circle cx="256" cy="35" r="7" fill="{LEAF}"/>' + R(188, 56, 24, 12, EDGE, 3)
  + an("pour", R(196, 68, 8, 92, BLUE, 2)) + '<clipPath id="cup"><path d="M168 88H232L225 164H175Z"/></clipPath><g clip-path="url(#cup)">' + an("fill", R(160, 100, 80, 66, BLUE, 0) + R(160, 100, 80, 6, "#cfe8ff", 0)) + "</g>" + f'<path d="M166 86L173.500 161Q174 166 179 166H221Q226 166 226.500 161L234 86" fill="none" stroke="{FG}" stroke-width="4" stroke-linecap="round"/>' + at(320, 168, CUP, .95))
paper = R(150, 18, 100, 124, FG, 2) + "".join(R(162, 32+i*14, w, 5, "#8b949e" if i else BG, 2) + R(226, 32+i*14, 12, 5, "#3fb950", 2) for i, w in enumerate([46, 38, 52, 30, 44, 36]))
station("printer", "Team KPIs", "Reports that print themselves", '<clipPath id="slot"><rect x="140" y="0" width="120" height="118"/></clipPath><g clip-path="url(#slot)">' + an("print", paper) + "</g>" + R(112, 114, 176, 62, STEEL, 8) + R(136, 114, 128, 8, BG, 3) + f'<circle cx="136" cy="146" r="6" fill="{LEAF}"/>' + R(220, 142, 48, 8, EDGE))
glow = lambda x, y, t, c, s, anchor="start": "".join(f'<text class="b" x="{x}" y="{y}" text-anchor="{anchor}" style="font-size:{s}px;fill:none;stroke:{c};stroke-width:{w}px;stroke-linejoin:round;opacity:{o}">{t}</text>' for w, o in [(s*.3, .07), (s*.18, .12), (s*.08, .25)]) + f'<text class="b" x="{x}" y="{y}" text-anchor="{anchor}" style="font-size:{s}px;fill:{c}">{t}</text>'
station("window", "Order window", "sparkinnovation.id", f'<rect x="76" y="26" width="138" height="62" rx="12" fill="{BG}" stroke="{TOMATO}" stroke-width="3"/>' + an("neon", glow(145, 70, "OPEN", TOMATO, 38, "middle")) + at(296, 160, BURGER, 1.05) + an("arrow", f'<path d="M296 22V50M284 40L296 52L308 40" fill="none" stroke="{LEAF}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>') + R(40, 160, 320, 12, EDGE, 3))

# banner
words = ["flipping burgers...", "frying the busywork...", "pouring the data...", "order up!"]
cyc = "".join(f'<text class="w" x="64" y="262" style="font-size:22px;animation-delay:{i*2.5}s;{"" if i == 0 else "opacity:0"}">{w}</text>' for i, w in enumerate(words))
aw = "".join(f'<path d="M{i*55} 0H{(i+1)*55}V30A27.500 22 0 0 1 {i*55} 30Z" fill="{BUN if i%2==0 else STEEL}"/>' for i in range(16))
tiles = "".join(f'<path d="M0 {y}H880" stroke="#151c25" stroke-width="2"/>' for y in range(90, 380, 48))
hero = (f'<clipPath id="k"><rect x="2" y="2" width="876" height="476" rx="11"/></clipPath><g clip-path="url(#k)"><rect width="880" height="480" fill="#0f151d"/>{tiles}'
  + an("neon", glow(36, 162, "cecilburger", BUN, 64)) + f'<text x="40" y="206" style="font-size:20px">AI Engineer + IT Project Manager</text><text class="b" x="40" y="262" style="font-size:22px;fill:{LEAF}">$</text>{cyc}'
  + steam(92, 290, .3) + at(92, 392, FRIES, 1.1) + at(188, 392, CUP, .98) + at(304, 392, "".join(at(x, y, NUG) for x, y, _ in pile[:5]), 1) + at(304, 392, box())
  + R(520, 352, 250, 60, STEEL2, 6) + at(645, 336, grill(3)) + at(817, 392, BURGER, .86)
  + R(0, 392, 880, 12, EDGE, 0) + R(0, 404, 880, 80, STEEL2, 0) + f'<text x="40" y="450" style="font-size:20px">If I do it twice, I automate it.</text><text x="840" y="450" text-anchor="end" style="font-size:20px;fill:{DIM}">Jakarta</text>' + aw + "</g>")
put("shop", svg(880, 480, "cecilburger. AI Engineer and IT Project Manager, Jakarta. If I do it twice, I automate it.", hero, CSS + ".w{animation:w 10s infinite backwards}@keyframes w{0%{opacity:0}2%,23%{opacity:1}25%,100%{opacity:0}}"))

# profile picture, kept inside the circle GitHub crops to
put("avatar", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="{BG}"/><g transform="translate(31 42) scale(1.38)">{MARK_TOP}{MARK_LOW}</g></svg>')
