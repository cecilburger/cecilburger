"""Draws the restaurant cutaway (one floor per project) and the profile picture."""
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


W, SKY, TICK, FH, ASM, ST = 880, 400, 46, 280, 370, 184
F0 = SKY + TICK; GROUND = F0 + 5 * FH; STREET = GROUND + ASM; H = STREET + ST
T = lambda x, y, t, size=17, c=FG, b=0, a="start": f'<text {"class=b " if 0 else ""}x="{x}" y="{y}" text-anchor="{a}" style="font-size:{size}px;fill:{c}{";font-weight:700" if b else ""}">{t}</text>'
css = []
def K(name, dur, frames, ease="linear", extra=""):
    css.append(f".{name}{{animation:{name} {dur}s {ease} infinite backwards;{extra}}}@keyframes {name}{{{frames}}}")
BOX = "transform-box:fill-box;transform-origin:center"
glow = lambda x, y, t, c, s, a="start": "".join(f'<text x="{x}" y="{y}" text-anchor="{a}" style="font-size:{s}px;font-weight:700;fill:none;stroke:{c};stroke-width:{w}px;stroke-linejoin:round;opacity:{o}">{t}</text>' for w, o in [(s*.3, .07), (s*.18, .12), (s*.08, .25)]) + T(x, y, t, s, c, 1, a)
def tag(x, y, t, c, ink=BG):
    w = len(t) * 8.4 + 18
    return f'<g transform="translate({x} {y})">{R(-w/2, -24, w, 24, c, 7)}<path d="M-6-1H6L0 6Z" fill="{c}"/>{T(0, -7, t, 14, ink, 1, "middle")}</g>'
K("steam", 2.6, "0%{opacity:0;transform:translateY(10px)}35%{opacity:.6}100%{opacity:0;transform:translateY(-16px)}", "ease-out")
K("fire", .9, "0%,100%{transform:scaleY(.65)}50%{transform:scaleY(1.1)}", "ease-in-out", "transform-box:fill-box;transform-origin:50% 100%")
K("neon", 5, "0%,91%,94%,97%,100%{opacity:1}92.500%,95.500%{opacity:.45}")
K("blink", 1.6, "0%,49%{opacity:1}50%,100%{opacity:.15}", "steps(1)")
flame = lambda x, y, d: at(x, y, an("fire", f'<path d="M0 0C-12-5-7-15 0-25C7-15 12-5 0 0Z" fill="{BUN}"/><path d="M0 0C-5-3-4-8 0-13C4-8 5-3 0 0Z" fill="{CHEDDAR}"/>', d))

# ---- roof
K("tw", 3, "0%,100%{opacity:.25}50%{opacity:1}", "ease-in-out")
K("drone", 16, "0%{transform:translate(-120px,40px)}30%{transform:translate(250px,0)}55%{transform:translate(520px,34px)}100%{transform:translate(1000px,-20px)}", "ease-in-out")
K("rotor", .24, "0%,100%{transform:scaleX(1)}50%{transform:scaleX(.25)}", "linear", BOX)
K("word", 10, "0%{opacity:0}2%,23%{opacity:1}25%,100%{opacity:0}")
stars = "".join(an("tw", f'<circle cx="{(i*197+60) % 870}" cy="{(i*83+20) % 190}" r="{1+i%3*.6}" fill="{FG}"/>', i*.31 % 3) for i in range(34))
hs = [70, 110, 60, 140, 95, 75, 120, 88, 150, 66, 104, 130, 72, 116, 90]
city = "".join(R(i*60-8, 356-h, 52, h+50, "#141d2b", 0) + "".join(f'<rect x="{i*60+2+c*14}" y="{366-h+r*18}" width="6" height="8" fill="{CHEDDAR}" opacity="{.5 if (i*5+c*3+r*7)%4==0 else .07}"/>' for c in range(3) for r in range(int(h/18))) for i, h in enumerate(hs))
monas = f'<path d="M700 356L704 190H712L716 356ZM684 206H732L722 218H694Z" fill="#22304a"/><path d="M708 166C698 180 702 190 708 190S718 180 708 166Z" fill="{CHEDDAR}"/>'
words = ["flipping burgers...", "frying the busywork...", "pouring the data...", "order up!"]
drone = an("drone", at(0, 34, R(-22, -6, 44, 12, "#aab4c0", 6) + f'<path d="M-40-10H40M-32-10V-2M32-10V-2" stroke="#aab4c0" stroke-width="3"/>' + "".join(an("rotor", R(x-20, -17, 40, 4, FG, 2)) for x in (-34, 34)) + f'<path d="M0 6V22" stroke="{DIM}" stroke-width="2"/>' + at(0, 66, BURGER, .52) + an("blink", f'<circle cx="18" cy="0" r="3" fill="{TOMATO}"/>')))
sky = (f'<rect width="{W}" height="{SKY}" fill="#0b1220"/><circle cx="790" cy="74" r="32" fill="#ffe9c2"/><circle cx="778" cy="66" r="29" fill="#0b1220"/>{stars}{monas}{city}'
  + "".join(f'<path d="M{x} 218V400" stroke="{EDGE}" stroke-width="6"/>' for x in (70, 250, 430)) + f'<path d="M70 240L250 330M250 240L430 330" stroke="{STEEL}" stroke-width="4"/>'
  + R(26, 128, 560, 116, BG, 14, f'stroke="{BUN}" stroke-width="3"') + an("neon", glow(306, 210, "cecilburger", BUN, 76, "middle"))
  + R(26, 262, 560, 88, BAR, 10, f'stroke="{LINE}" stroke-width="2"') + T(46, 298, "AI Engineer + IT Project Manager", 22, FG, 1) + T(46, 332, "$", 21, LEAF, 1)
  + "".join(f'<text class="word" x="68" y="332" style="font-size:21px;animation-delay:{i*2.5}s{"" if not i else ";opacity:0"}">{w}</text>' for i, w in enumerate(words))
  + R(0, 374, W, 26, STEEL, 0) + R(640, 320, 70, 56, STEEL2, 4) + "".join(R(650, 330+i*11, 50, 5, EDGE, 2) for i in range(4)) + steam(668, 312, .2) + steam(690, 312, 1.4) + drone)
msg = "If I do it twice, I automate it.  +  AI CRMs  +  lead bots  +  WhatsApp automation  +  creator dashboards  +  KPI reports  +  "
mw = len(msg) * 12
K("tick", 26, f"to{{transform:translateX(-{mw}px)}}")
ticker = f'<g transform="translate(0 {SKY})">{R(0, 0, W, TICK, "#05080c", 0)}<g class="tick">{"".join(f"""<text x="{20+i*mw}" y="30" textLength="{mw}" style="font-size:20px;fill:{BUN}">{msg}</text>""" for i in range(2))}</g></g>'

# ---- floors: text on the left, the project at work on the right (430 wide, standing on y=0)
def floor(i, wall, lamp, title, lines, tech, art):
    y = F0 + i * FH
    tile = "".join(f'<path d="M0 {t}H790" stroke="#fff" stroke-opacity=".035" stroke-width="2"/>' for t in range(34, 268, 39))
    return (f'<g transform="translate(0 {y})"><rect width="{W}" height="{FH}" fill="{wall}"/>{tile}<path d="M565 0V22" stroke="{EDGE}" stroke-width="3"/><path d="M540 36Q565 8 590 36Z" fill="{lamp}"/><path d="M540 36H590L740 268H390Z" fill="{lamp}" opacity=".07"/>'
      + R(22, 34, 318, 208, BG, 12, f'stroke="{LINE}" stroke-width="2"') + R(22, 34, 318, 6, lamp, 3) + T(40, 78, title, 25, lamp, 1) + "".join(T(40, 112+n*27, l, 17) for n, l in enumerate(lines)) + T(40, 222, tech, 15, DIM)
      + at(355, 268, art) + R(0, 268, W, 12, EDGE, 0) + "</g>")

# AI CRM: a chat lands on each patty, it is flipped and answered
bez = "cubic-bezier(.4,0,.6,1)"
K("chat", 6, "0%{opacity:0;transform:translateY(-70px)}4%{opacity:1}12%,16%{opacity:1;transform:none}20%,100%{opacity:0;transform:translateY(6px) scale(.8)}", "ease-in")
K("flip", 6, "0%,20%{transform:none}27%{transform:translateY(-66px) rotate(190deg)}31%{transform:translateY(-76px) rotate(270deg)}35%{transform:translateY(-66px) rotate(350deg)}42%,100%{transform:rotate(540deg)}", "linear", BOX)
K("done", 6, "0%,43%{opacity:0;transform:translateY(16px)}48%,62%{opacity:1;transform:none}72%,100%{opacity:0;transform:translateY(-26px)}", "ease-out")
K("spat", 6, "0%,15%{transform:none}20%{transform:translateY(-16px)}25%{transform:none}33.300%,48%{transform:translateX(120px)}53.300%{transform:translate(120px,-16px)}58%{transform:translateX(120px)}66.600%,82%{transform:translateX(240px)}86.600%{transform:translate(240px,-16px)}91%{transform:translateX(240px)}100%{transform:none}", "ease-in-out")
g = R(22, -62, 386, 62, STEEL2, 6) + "".join(flame(44+i*38, -20, i*.17 % .9) for i in range(10)) + R(16, -80, 398, 14, EDGE, 4)
for i, (n, c) in enumerate([("WhatsApp", LEAF), ("Instagram", "#f778ba"), ("Facebook", BLUE)]):
    x = 86 + i * 120
    g += steam(x-30, -112, i*.8) + at(x, -82, an("flip", at(0, 0, PATTY, 1.35), i*2)) + at(x, -122, an("chat", tag(0, 0, n, c), i*2)) + at(x, -150, an("done", tag(0, 0, "replied", LEAF), i*2))
g += an("spat", f'<path d="M54-81H112L152-112" fill="none" stroke="#aab4c0" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M150-110L176-130" stroke="{TOMATO}" stroke-width="11" stroke-linecap="round"/>')
f1 = floor(0, "#1c1714", BUN, "AI CRM", ["Puts WhatsApp, Instagram", "and Facebook chats in one", "place, with an AI assistant", "to help the team."], "TypeScript, Redis, Claude API", g)

# WhatsApp automation: chores drop in the basket, get fried and come out done
K("dip", 6, "0%,30%{transform:none}40%,74%{transform:translateY(46px)}84%,100%{transform:none}", "ease-in-out")
for i in range(3): K(f"job{i}", 6, f"0%,{2+i*8}%{{opacity:0;transform:translateY(-90px)}}{4+i*8}%{{opacity:1}}{12+i*8}%{{opacity:1;transform:none}}{15+i*8}%,100%{{opacity:0;transform:translateY(20px)}}", "ease-in")
K("pop", 6, "0%,80%{transform:scale(0)}87%{transform:scale(1.15)}91%,98%{transform:none}100%{transform:scale(0)}", "ease-out", "transform-box:fill-box;transform-origin:50% 100%")
K("bub", 1.3, "0%{opacity:0;transform:translateY(24px)}40%{opacity:1}100%{opacity:0;transform:none}", "ease-in")
mesh = "".join(f'<path d="M{x}-148V-92" stroke="#8793a1" stroke-width="1.500"/>' for x in range(58, 232, 13)) + "".join(f'<path d="M48 {y}H240" stroke="#8793a1" stroke-width="1.500"/>' for y in (-134, -120, -106))
basket = an("dip", at(144, -94, sticks([(-78+i*12, [4, 15, 8, 20, 2, 13][i % 6], [-5, 3, -2, 5, 0, -4, 4][i % 7]) for i in range(14)], 48)) + mesh + f'<path d="M46-148H242L232-90H56Z" fill="none" stroke="#aab4c0" stroke-width="4"/><path d="M242-146L306-170" stroke="#aab4c0" stroke-width="6" stroke-linecap="round"/><path d="M296-166L322-176" stroke="{TOMATO}" stroke-width="12" stroke-linecap="round"/>')
fr = steam(80, -150, .4) + steam(210, -150, 1.5) + basket + "".join(at(x, -164, f'<g class="job{i}">{tag(0, 0, n, c)}</g>') for i, (x, n, c) in enumerate([(80, "reply", LEAF), (144, "sheets", CHEDDAR), (212, "calendar", BLUE)]))
fr += f'<path d="M16-84H272V0H16Z" fill="{GOLD}" opacity=".8"/>' + "".join(an("bub", f'<circle cx="{x}" cy="{-74+(x%3)*7}" r="{3+x%4}" fill="#ffe2ad"/>', (x*7 % 13)/10) for x in range(32, 262, 13)) + R(4, -46, 280, 46, STEEL) + R(4, -92, 14, 60, EDGE, 3) + R(270, -92, 14, 60, EDGE, 3) + an("blink", f'<circle cx="34" cy="-22" r="7" fill="{LEAF}"/>') + R(200, -27, 60, 10, EDGE)
fr += at(356, 0, an("pop", at(0, 0, FRIES, 1.5) + tag(0, -104, "done", LEAF)))
f2 = floor(1, "#1a1a12", CHEDDAR, "WhatsApp bots", ["Handle chats by themselves", "and plug into Google", "Workspace, so nobody does", "the same job twice."], "Automation, Google APIs", fr)

# lead bot: messages ride the belt, get scanned and sorted
K("good", 8, "0%{opacity:0;transform:none}4%{opacity:1}38%,44%{transform:translateX(176px)}72%{transform:translateX(330px)}80%{opacity:1;transform:translate(352px,62px)}84%,100%{opacity:0;transform:translate(352px,78px)}")
K("bad", 8, "0%{opacity:0;transform:none}4%{opacity:1}38%,44%{transform:translateX(176px)}53%{transform:translateX(228px)}61%{opacity:1;transform:translate(234px,74px)}65%,100%{opacity:0;transform:translate(234px,90px)}")
K("yes", 8, "0%,39%{opacity:0}40%,58%{opacity:1}60%,100%{opacity:0}")
K("scan", 2, "0%,100%{transform:translateY(0)}50%{transform:translateY(50px)}", "ease-in-out")
K("belt", .9, "to{transform:translateX(28px)}")
nu = '<clipPath id="bl"><rect x="0" y="-112" width="222" height="12"/><rect x="250" y="-112" width="90" height="12"/></clipPath>'
nu += R(0, -112, 222, 12, EDGE, 6) + R(250, -112, 90, 12, EDGE, 6) + f'<g clip-path="url(#bl)"><path class="belt" d="M-28-106H420" stroke="{DIM}" stroke-width="3" stroke-dasharray="14 14"/></g>' + "".join(R(x, -100, 8, 100, STEEL, 0) for x in (24, 130))
nu += f'<path d="M158-100V-192Q158-204 170-204H222Q234-204 234-192V-100" fill="none" stroke="{STEEL}" stroke-width="14"/><path d="M158-100V-192Q158-204 170-204H222Q234-204 234-192V-100" fill="none" stroke="{EDGE}" stroke-width="3"/>' + an("scan", f'<path d="M166-172H226" stroke="{LEAF}" stroke-width="3" opacity=".8"/>')
for i, (k, n, c) in enumerate([("good", "DM", BLUE), ("bad", "comment", DIM), ("good", "story", "#f778ba"), ("good", "comment", LEAF)]):
    nu += f'<g class="{k}" style="animation-delay:{i*2-8}s">{at(20, -114, NUG, 1.25)}{tag(20, -146, n, c)}</g>'
    nu += an("yes", tag(196, -214, "lead!" if k == "good" else "skip", LEAF if k == "good" else TOMATO), i*2-8)
nu += f'<path d="M222-38H290L282 0H230Z" fill="{STEEL}"/>' + T(256, -13, "skip", 15, DIM, 1, "middle") + at(372, 0, "".join(at(x, y, NUG) for x, y in [(-22, -24), (18, -26), (0, -34)]) + box(), 1.2) + T(368, -14, "leads", 16, BG, 1, "middle")
f3 = floor(2, "#1d1512", BUN, "Lead bot", ["Answers DMs, comments and", "story replies on Instagram", "and Facebook, then sorts", "out who is a real lead."], "Node.js, SQLite, Claude API", nu)

# creator data: data runs down the pipe and fills cups like a bar chart
P = 8; lv = [.45, .7, .58, .92]
K("flow", .8, "to{stroke-dashoffset:-32}")
K("head", P, "0%,18%{transform:none}25%,43%{transform:translateX(88px)}50%,68%{transform:translateX(176px)}75%,93%{transform:translateX(264px)}100%{transform:none}", "ease-in-out")
so = f'<path d="M-6-236H404" stroke="{STEEL}" stroke-width="18"/><path class="flow" d="M-6-236H404" stroke="{BLUE}" stroke-width="7" stroke-dasharray="4 12 10 6" stroke-linecap="round"/>'
so += an("head", R(48, -232, 50, 52, STEEL, 8) + R(62, -182, 22, 14, EDGE, 3) + an("blink", f'<circle cx="73" cy="-206" r="5" fill="{LEAF}"/>'))
for i, l in enumerate(lv):
    x, a = 73 + i*88, i*25
    K(f"st{i}", P, (f"0%,{a+2}%{{opacity:0}}" if i else "0%,2%{opacity:0}") + f"{a+2.1}%,{a+17}%{{opacity:1}}{a+17.1}%,100%{{opacity:0}}", "steps(1)")
    K(f"fi{i}", P, f"0%,{a+3}%{{transform:scaleY(0)}}{a+17}%,98%{{transform:none}}100%{{transform:scaleY(0)}}", "linear", "transform-box:fill-box;transform-origin:50% 100%")
    so += f'<g class="st{i}">{R(x-4, -168, 8, 160, BLUE, 2)}</g><clipPath id="u{i}"><path d="M{x-32}-128H{x+32}L{x+26}-3H{x-26}Z"/></clipPath><g clip-path="url(#u{i})"><g class="fi{i}">{R(x-34, -3-122*l, 68, 122*l, [BLUE, LEAF, CHEDDAR, TOMATO][i], 0)}{R(x-34, -3-122*l, 68, 6, "#fff", 0, 'opacity=".6"')}</g></g><path d="M{x-34}-130L{x-27}-6Q{x-26}-2 {x-22}-2H{x+22}Q{x+26}-2 {x+27}-6L{x+34}-130" fill="none" stroke="{FG}" stroke-width="4" stroke-linecap="round"/>'
f4 = floor(3, "#111a26", BLUE, "Creator data", ["Collects creator and", "affiliate data, then pours", "it into dashboards plus", "Excel, PDF and slides."], "Python, Playwright, Flask", so)

# team KPIs: activity leaves the laptops and prints as a report
K("type", 2.4, "0%{transform:scaleX(0)}70%,100%{transform:none}", "steps(8)", "transform-box:fill-box;transform-origin:0 50%")
K("wire", 1, "to{stroke-dashoffset:-30}")
K("print", 7, "0%{transform:translateY(176px)}60%,92%{transform:none;opacity:1}100%{transform:translateY(-14px);opacity:0}", "steps(16)")
pr = ""
for j, y in enumerate((-122, 0)):
    pr += f'<path class="wire" d="M128 {y-34}H196V-40H236" fill="none" stroke="{[LEAF, BLUE][j]}" stroke-width="4" stroke-dasharray="8 22" stroke-linecap="round"/>' + R(20, y-84, 112, 72, STEEL, 7) + R(27, y-77, 98, 58, BG, 3) + R(8, y-12, 136, 12, EDGE, 5)
    pr += "".join(an("type", R(35+(n % 2)*10, y-68+n*13, [52, 66, 38, 56][(n+j) % 4], 5, [LEAF, BLUE, CHEDDAR, TOMATO][(n+j) % 4], 2), n*.35+j*.5) for n in range(4))
pr += R(0, -122, 152, 8, STEEL, 2)
pp = R(252, -250, 130, 190, FG, 3) + T(264, -226, "team report", 15, BG, 1) + "".join(R(264, -212+n*20, w, 11, [LEAF, BLUE, CHEDDAR, TOMATO, BUN][n], 2) for n, w in enumerate([92, 64, 78, 46, 84])) + "".join(R(264, -106+n*11, w, 4, "#9aa4b0", 2) for n, w in enumerate([100, 84, 94]))
pr += '<clipPath id="sl"><rect x="240" y="-256" width="154" height="190"/></clipPath><g clip-path="url(#sl)"><g class="print">' + pp + "</g></g>" + R(228, -72, 178, 72, STEEL, 9) + R(244, -72, 146, 9, BG, 3) + an("blink", f'<circle cx="252" cy="-32" r="7" fill="{LEAF}"/>') + R(320, -38, 64, 12, EDGE)
f5 = floor(4, "#1b1419", TOMATO, "Team KPIs", ["Collects the dev team's", "activity, writes the", "reports and publishes them", "without anyone asking."], "Python, SQLite, Nginx", pr)

# ---- assembly line: every burger moves one station per beat and gets one more layer
B, GAP, X0 = 3, 128, 74
K("move", B, f"0%,62%{{transform:none}}92%,100%{{transform:translateX({GAP}px)}}", "ease-in-out")
K("drop", B, "0%,8%{transform:translateY(-104px)}30%{transform:none}36%{transform:translateY(-6px)}42%,100%{transform:none}", "ease-in")
K("claw", B, "0%,8%{transform:none}16%{transform:translateY(16px)}30%,100%{transform:none}", "ease-in-out")
K("roll", B, f"0%,62%{{transform:none}}92%,100%{{transform:translateX({GAP}px)}}", "ease-in-out")
LAY = [(f'<path d="M-46-16H46V-8Q46 0 34 0H-34Q-46 0-46-8Z" fill="{BUN}"/>', 0), (R(-44, -8, 42, 8, TOMATO) + R(2, -8, 42, 8, TOMATO), -17), (R(-47, -14, 94, 14, "#5e2f1e", 7) + R(-47, -14, 94, 8, "#8f4e34", 4), -26),
  (f'<path d="M-46-7H46V-2L26 0L14 10L2 0H-24L-34 7L-46-2Z" fill="{CHEDDAR}"/>', -41), (f'<path d="M-50-8H50V-2' + "q-5 10-10 0" * 10 + f'Z" fill="{LEAF}"/>', -48), (at(-47, -37, MARK_TOP, .94), -57)]
INFO = [("DevOps", BUN, ["Docker", "Linux, Nginx", "PM2"]), ("Data", TOMATO, ["PostgreSQL", "SQLite, Redis", "BullMQ"]), ("Back-end", "#d98a6a", ["Node.js", "Fastify", "Python, Flask"]), ("Automation", CHEDDAR, ["Playwright", "webhooks", "reports"]), ("AI", LEAF, ["Claude API", "LLM agents", "chatbots"]), ("Front-end", BUN, ["TypeScript", "React, Next.js", "Three.js"])]
a = R(0, 0, W, ASM, "#141a22", 0) + T(24, 36, "The stack, built fresh", 23, FG, 1) + R(0, 52, 790, 10, STEEL, 0)
for i, (n, c, ls) in enumerate(INFO):
    x = X0 + i * GAP
    a += an("claw", f'<path d="M{x} 62V82M{x-20} 94V84H{x+20}V94" fill="none" stroke="#aab4c0" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
mv = "".join(at(X0+i*GAP, 226, "".join(at(0, y, l) for l, y in LAY[:i]) + at(0, LAY[i][1], an("drop", LAY[i][0]))) for i in range(6))
a += f'<clipPath id="as"><rect y="62" width="790" height="200"/></clipPath><g clip-path="url(#as)"><g class="move">{mv}</g>{R(0, 226, 790, 22, EDGE, 0)}<path class="roll" d="M{-GAP*2} 237H900" stroke="{BG}" stroke-width="5" stroke-dasharray="20 12" stroke-linecap="round"/></g>'
a += "".join(T(X0+i*GAP, 276, n, 18, c, 1, "middle") + "".join(T(X0+i*GAP, 299+k*20, l, 14, FG, 0, "middle") for k, l in enumerate(ls)) for i, (n, c, ls) in enumerate(INFO)) + R(0, 358, W, 12, EDGE, 0)
asm = f'<g transform="translate(0 {GROUND})">{a}</g>'

# ---- food lift through every floor
stops = [0, 280, 560, 840, 1120, 1440]
K("lift", 22, "".join(f"{i*9}%,{i*9+5}%{{transform:translateY({s}px)}}" for i, s in enumerate(stops)) + "".join(f"{54+(i+1)*9-9}%,{54+(i+1)*9-4}%{{transform:translateY({s}px)}}" for i, s in enumerate(stops[::-1][1:])) + "100%{transform:none}", "ease-in-out")
lift = f'<clipPath id="lf"><rect x="796" y="{F0}" width="68" height="{STREET-F0-12}"/></clipPath>{R(790, F0, 80, STREET-F0-12, "#080c12", 0)}<path d="M793 {F0}V{STREET-12}M867 {F0}V{STREET-12}" stroke="{EDGE}" stroke-width="6"/><g clip-path="url(#lf)"><g class="lift"><path d="M830 {F0-1500}V{F0+150}" stroke="{DIM}" stroke-width="3"/>{R(798, F0+150, 64, 110, STEEL, 6)}{R(804, F0+158, 52, 94, "#ffe2ad", 4)}{at(830, F0+250, BURGER, .46)}</g></g>'

# ---- street
K("scoot", 9, "0%{transform:translateX(-160px)}100%{transform:translateX(1040px)}")
K("car", 13, "0%{transform:translateX(1060px)}60%,100%{transform:translateX(-260px)}")
K("wheel", .6, "to{transform:rotate(360deg)}", "linear", BOX)
wheel = lambda x: an("wheel", f'<circle cx="{x}" cy="-12" r="12" fill="{BG}" stroke="#aab4c0" stroke-width="4"/><path d="M{x-8}-12H{x+8}" stroke="#aab4c0" stroke-width="2"/>')
scooter = f'<path d="M96-26L230-44V0Z" fill="{CHEDDAR}" opacity=".16"/><path d="M4-20H66L80-64H92" fill="none" stroke="{TOMATO}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>' + R(-4, -44, 46, 22, TOMATO, 8) + R(-16, -92, 56, 46, BUN, 6) + T(12, -62, "&gt;_", 22, BG, 1, "middle") + wheel(10) + wheel(84)
car = f'<path d="M0-20L-150-44V6Z" fill="{FG}" opacity=".1"/>' + R(0, -40, 150, 30, BLUE, 10) + f'<path d="M28-40L48-66H106L128-40Z" fill="#5a9fd6"/><path d="M40-42L54-60H74V-42ZM80-42V-60H102L116-42Z" fill="{BG}"/>' + wheel(34) + wheel(118)
s = R(0, 0, W, ST, "#0b1220", 0) + R(0, 0, W, 70, "#171e28", 0) + "".join(f'<path d="M{i*40} 0H{(i+1)*40}V14A20 14 0 0 1 {i*40} 14Z" fill="{BUN if i%2==0 else STEEL}"/>' for i in range(22))
s += R(36, 36, 112, 40, BG, 9, f'stroke="{TOMATO}" stroke-width="3"') + an("neon", glow(92, 65, "OPEN", TOMATO, 26, "middle")) + T(172, 63, "Order at sparkinnovation.id", 20, FG, 1) + T(850, 63, "Jakarta, GMT+7", 18, DIM, 0, "end")
s += R(0, 82, W, 12, EDGE, 0) + R(0, 94, W, 90, "#10151c", 0) + f'<path d="M0 138H880" stroke="{CHEDDAR}" stroke-width="4" stroke-dasharray="34 26" opacity=".5"/>' + an("car", at(0, 130, car, .9)) + an("scoot", at(0, 176, scooter))
street = f'<g transform="translate(0 {STREET})">{s}</g>'

body = f'<clipPath id="all"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12"/></clipPath><g clip-path="url(#all)">{sky}{f1}{f2}{f3}{f4}{f5}{asm}{lift}{street}{ticker}</g>'
put("restaurant", svg(W, H, "cecilburger, a restaurant where every floor is one of my projects", body, "".join(css)))

# profile picture, kept inside the circle GitHub crops to
put("avatar", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="{BG}"/><g transform="translate(31 42) scale(1.38)">{MARK_TOP}{MARK_LOW}</g></svg>')
