"""Draws the restaurant cutaway (one floor per project) and the profile picture."""
import os
from kit import *
import stats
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
FAN = [(-16,10,-9),(-9,20,-4),(0,14,0),(9,22,4),(16,12,9),(-12,4,-4),(5,6,2),(13,3,5)]
FRIES = sticks(FAN, 46) + f'<path d="M-31-40Q0-26 31-40L25-3Q24 0 21 0H-21Q-24 0-25-3Z" fill="{TOMATO}"/><path d="M8-30Q20-33 31-40L25-3Q24 0 21 0H6Z" fill="#d9574f"/>'
CUP = f'<path d="M6-66L13-94H24" fill="none" stroke="{TOMATO}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M-24-60H24L19-4Q18.500 0 15 0H-15Q-18.500 0-19-4Z" fill="{BLUE}"/><path d="M8-60H24L19-4Q18.500 0 15 0H6Z" fill="#5a9fd6"/>{R(-28,-67,56,9,FG,4)}'
BURGER = at(-50, -84, MARK_TOP + MARK_LOW)
box = lambda: f'<path d="M-46-34H46L39-3Q38 0 35 0H-35Q-38 0-39-3Z" fill="{TOMATO}"/><path d="M16-34H46L39-3Q38 0 35 0H14Z" fill="#d9574f"/>'
steam = lambda x, y, d: an("steam", f'<path d="M{x} {y}q-7-9 0-18t0-18" fill="none" stroke="{DIM}" stroke-width="3" stroke-linecap="round"/>', d)


W, SKY, TICK = 880, 400, 46
HEIGHTS = dict(cv=742, crm=410, chat=552, fry=520, leads=500, soda=440, kpi=610, stack=384, street=184)
TOPY, _y = {}, SKY + TICK
for _n, _h in HEIGHTS.items(): TOPY[_n] = _y; _y += _h
H, ASM, ST = _y, HEIGHTS['stack'], HEIGHTS['street']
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
msg = "If I do it twice, I automate it.  +  data scraping  +  system automation  +  AI CRMs  +  lead bots  +  WhatsApp bots  +  creator dashboards  +  KPI reports  +  "
mw = len(msg) * 12
K("tick", 34, f"to{{transform:translateX(-{mw}px)}}")
ticker = f'<g transform="translate(0 {SKY})">{R(0, 0, W, TICK, "#05080c", 0)}<g class="tick">{"".join(f"""<text x="{20+i*mw}" y="30" textLength="{mw}" style="font-size:20px;fill:{BUN}">{msg}</text>""" for i in range(2))}</g></g>'

# ---- projects: each one has its own layout, colours and kind of movement
D = lambda x, y, t, s, c=FG, a="start": f'<text class="d" x="{x}" y="{y}" text-anchor="{a}" style="font-size:{s}px;fill:{c}">{t}</text>'
def section(name, bg, art): return f'<g transform="translate(0 {TOPY[name]})"><rect width="{W}" height="{HEIGHTS[name]+1}" fill="{bg}"/><clipPath id="c-{name}"><rect width="{W}" height="{HEIGHTS[name]+1}"/></clipPath><g clip-path="url(#c-{name})">{art}</g></g>'
def para(x, y, ls, c=FG, s=18, gap=27, a="start"): return "".join(T(x, y+i*gap, l, s, c, 0, a) for i, l in enumerate(ls))
PINK, DARK = "#f778ba", "#1a1410"

# the chef's CV: every job is an order ticket hanging from the kitchen rail
K("sway", 5, "0%,100%{transform:rotate(-.7deg)}50%{transform:rotate(.7deg)}", "ease-in-out", "transform-box:fill-box;transform-origin:50% 0")
K("hop", 1.8, "0%,55%,100%{transform:none}75%{transform:translateY(-12px)}", "ease-in-out")
INK2 = "#59636e"
def ticket(x, y, w, h, c, art, d):
    n = w // 14
    edge = "".join(f"l{-w/n/2:.2f} {8 if q%2==0 else -8}" for q in range(n*2))
    return an("sway", f'<path d="M{x} {y}H{x+w}V{y+h}{edge}Z" fill="#fff8e7"/>' + R(x, y, w, 9, c, 0) + art + R(x+w/2-15, y-14, 30, 24, "#aab4c0", 4), d)
rail = lambda y: R(0, y, W, 13, "#7f8b99", 0) + R(0, y, W, 4, "#c9d1d9", 0)
b = "".join(f'<path d="M0 {q*44}H880" stroke="#fff" stroke-width="2" opacity=".06"/>' for q in range(1, 17)) + "".join(f'<path d="M{q*88+(44 if r%2 else 0)} {r*44}v44" stroke="#fff" stroke-width="2" opacity=".06"/>' for r in range(17) for q in range(10))
b += D(28, 66, "The chef's CV", 46, "#fff") + T(30, 100, "Ceciliana Takeshi, Jakarta", 20, CHEDDAR, 1)
hat = '<path d="M-24 0V-20C-44-22-40-48-20-44C-14-60 14-60 20-44C40-48 44-22 24-20V0Z" fill="#fff"/><path d="M-24-7H24" stroke="#cfd6de" stroke-width="3"/>'
b += an("hop", at(780, 122, BURGER + at(0, -80, hat), .82))
b += rail(134) + rail(396)
for k, (x, c, role, when, ls) in enumerate([
    (28, BUN, "AI Engineer", "Mar 2026 - now", ["Builds custom AI for 100+ brands", "Made a system that brings in 15x", "more deals than working by hand", "Runs an AI CRM on 9 Docker services"]),
    (452, BLUE, "IT Project Manager", "Jun 2026 - now", ["Leads the dev team on AI,", "e-commerce and CRM projects", "Manages kakakyummy.com", "and sparkinnovation.id"])]):
    b += ticket(x, 150, 400, 208, c, D(x+20, 196, role, 24, DARK) + T(x+20, 222, "MCN Asia", 17, "#b5382a", 1) + T(x+380, 222, when, 16, INK2, 0, "end")
      + f'<path d="M{x+20} 236H{x+380}" stroke="{DARK}" stroke-width="2" stroke-dasharray="7 6"/>' + para(x+20, 264, ls, DARK, 16, 25)
      + an("blink", f'<circle cx="{x+376}" cy="188" r="7" fill="#1f8f5f"/>'), -k*2.1)
for k, (c, role, org, when, ls) in enumerate([
    (LEAF, ["IT Project", "Coordinator"], "QAIC", "May - Dec 2025", ["Kept AI projects", "on schedule"]),
    (PINK, ["IT", "Instructor"], "Algorithmics", "Jan 2024 - Mar 2026", ["Made complex tech", "easy to follow"]),
    (CHEDDAR, ["IT Solutions", "Consultant"], "HYPERZONE", "Sep 2023 - Sep 2024", ["Turned client needs", "into IT solutions"]),
    (TOMATO, ["Assistant", "Lecturer"], "Tarumanagara Univ.", "Aug - Dec 2023", ["Taught and helped", "with five courses"])]):
    x = 28 + k*209
    b += ticket(x, 412, 197, 172, c, para(x+13, 446, role, DARK, 18, 22).replace('font-size:18px', 'font-weight:700;font-size:18px') + T(x+13, 494, org, 15, "#b5382a", 1) + T(x+13, 515, when, 14, INK2) + para(x+13, 543, ls, DARK, 14, 20), -k*1.3-.6)
b += R(0, 612, W, 130, "#5e2f1e", 0) + R(0, 612, W, 8, "#8f4e34", 0)
def plaque(x, w, head, ls): return R(x, 634, w, 92, "#fff8e7", 6, f'stroke="{GOLD}" stroke-width="5"') + T(x+16, 662, head, 16, "#b5382a", 1) + para(x+16, 686, ls, DARK, 14, 22)
b += plaque(28, 330, "Bachelor's Degree", ["Informatics Engineering", "Tarumanagara Univ., 2021 - 2025"]) + plaque(374, 286, "Accounting major", ["Pluit Raya Vocational", "High School, 2018 - 2021"]) + plaque(676, 176, "Native in", ["English", "Indonesian"])
cv = section("cv", "#0f5560", b)

# AI CRM: a kitchen order board, tickets slide from column to column
C = 12
K("card", C, "0%{opacity:0;transform:translateY(-24px)}3%,28%{opacity:1;transform:none}34%,61%{transform:translateX(282px)}67%,94%{opacity:1;transform:translateX(564px)}98%,100%{opacity:0;transform:translateX(620px)}", "ease-in-out")
K("s1", C, "0%,30%{opacity:1}32%,97%{opacity:0}100%{opacity:1}"); K("s2", C, "0%,32%{opacity:0}35%,62%{opacity:1}64%,100%{opacity:0}"); K("s3", C, "0%,65%{opacity:0}68%,100%{opacity:1}")
K("pflip", C, "0%,36%{transform:none}40%{transform:translateY(-20px) rotate(270deg)}44%,48%{transform:rotate(540deg)}52%{transform:translateY(-20px) rotate(810deg)}56%,100%{transform:rotate(1080deg)}", "linear", BOX)
b = D(28, 56, "AI CRM", 40, BUN) + para(300, 36, ["Every WhatsApp, Instagram and Facebook chat in", "one place, with an AI assistant for the team."], FG, 18, 26)
for i, (n, c) in enumerate([("New orders", BLUE), ("On the grill", BUN), ("Served", LEAF)]):
    x = 24 + i*282
    b += R(x, 84, 268, 306, "#0b0f15", 14, f'stroke="{LINE}" stroke-width="2"') + f'<circle cx="{x+24}" cy="110" r="6" fill="{c}"/>' + T(x+40, 116, n, 18, FG, 1)
b += "".join(flame(330+i*27, 388, i*.17 % .9) for i in range(9))
for i, (n, c, q) in enumerate([("WhatsApp", LEAF, "Is this in stock?"), ("Instagram", PINK, "How much is it?"), ("Facebook", BLUE, "Do you ship here?")]):
    y, d = 132 + i*78, -i*4
    k = R(36, y, 244, 66, BAR, 10, f'stroke="{c}" stroke-width="2"') + T(50, y+26, n, 16, c, 1) + an("pflip", at(236, y+32, PATTY, 1), d)
    b += an("card", k + an("s1", T(50, y+51, q, 15), d) + an("s2", T(50, y+51, "AI drafts a reply", 15, BUN), d) + an("s3", T(50, y+51, "replied", 15, LEAF, 1), d), d)
crm = section("crm", "#171d27", b)

# WhatsApp bots: a giant phone with a conversation that plays out
Q, GREEN = 13, "#0d4a38"
def msg_in(n, t): K(n, Q, f"0%,{t}%{{opacity:0;transform:translateY(22px) scale(.9)}}{t+3}%,95%{{opacity:1;transform:none}}99%,100%{{opacity:0}}", "ease-out")
for n, t in [("m1", 4), ("m2", 20), ("m3", 40), ("m4", 58), ("m5", 74)]: msg_in(n, t)
K("typ", 1, "0%,100%{transform:none}40%{transform:translateY(-7px)}", "ease-in-out")
K("typing", Q, "0%,9%{opacity:0}10%,19%{opacity:1}20%,30%{opacity:0}31%,39%{opacity:1}40%,100%{opacity:0}", "steps(1)")
K("shake", 3.4, "0%,70%,100%{transform:none}76%{transform:rotate(-7deg)}82%{transform:rotate(6deg)}88%{transform:rotate(-4deg)}", "ease-in-out", "transform-box:fill-box;transform-origin:50% 100%")
doodle = "".join(f'<g transform="translate({(i*131) % 900} {(i*83) % 552}) rotate({i*37 % 360}) scale(.5)" opacity=".13">{[FRIES, CUP, NUG, BURGER][i%4]}</g>' for i in range(26) if not ((i*131) % 900 < 300 and 40 < (i*83) % 552 < 400))
def bub(n, x, y, w, ls, me):
    c = "#1f8f5f" if me else "#25303b"
    return f'<g class="{n}">{R(x, y, w, 18+len(ls)*22, c, 18)}' + "".join(T(x+14, y+25+k*22, l, 16) for k, l in enumerate(ls)) + "</g>"
b = doodle + D(30, 92, "WhatsApp", 37) + D(30, 136, "bots", 37) + para(30, 186, ["Handle chats", "without a person", "waiting by the", "phone. They use", "Google Calendar", "and Sheets too."])
b += R(302, 26, 324, 500, "#05080c", 46, f'stroke="{EDGE}" stroke-width="2"') + '<clipPath id="scr"><rect x="314" y="38" width="300" height="476" rx="35"/></clipPath><g clip-path="url(#scr)">' + R(314, 38, 300, 476, BG, 0) + R(314, 38, 300, 68, "#17362c", 0) + "</g>" + R(328, 468, 226, 34, "#25303b", 17) + T(346, 490, "Message", 15, DIM) + '<circle cx="581" cy="485" r="17" fill="#1f8f5f"/><path d="M574 477L591 485L574 493L577 485Z" fill="#fff"/>' + f'<circle cx="348" cy="74" r="18" fill="{BG}"/>' + at(348, 85, BURGER, .28) + T(378, 72, "cecilburger bot", 16, FG, 1) + T(378, 92, "online", 13, LEAF)
b += bub("m1", 330, 118, 206, ["Can we meet Friday?"], 0) + bub("m2", 384, 170, 214, ["Let me check the", "calendar..."], 1) + bub("m3", 374, 244, 224, ["2 pm is free, so I", "booked it for you."], 1) + bub("m4", 330, 318, 190, ["Wow, that's fast"], 0) + bub("m5", 384, 370, 214, ["Fresh from the", "fryer!"], 1)
b += an("typing", R(528, 437, 70, 26, "#1f8f5f", 13) + "".join(an("typ", f'<circle cx="{546+k*17}" cy="450" r="4.500" fill="{FG}"/>', k*.15) for k in range(3)))
cal = R(660, 46, 186, 168, FG, 12) + R(660, 46, 186, 36, TOMATO, 12) + R(660, 66, 186, 16, TOMATO, 0) + T(753, 71, "Calendar", 17, "#fff", 1, "middle") + "".join(R(674+c*33, 94+r*28, 25, 20, "#cfd6de", 4) for r in range(4) for c in range(5)) + f'<g class="m3">{R(674+4*33, 94+28, 25, 20, "#1f8f5f", 4)}<path d="M{680+4*33} 132l5 5l9-10" fill="none" stroke="#fff" stroke-width="3"/></g>'
b += cal + an("shake", at(753, 526, FRIES, 2.8))
chat = section("chat", GREEN, b)

# automation: manual jobs are lowered into the fryer and come up as running systems
F, OIL = 8, "#f0a22e"
K("dip", F, "0%,20%{transform:none}30%,56%{transform:translateY(112px)}66%,100%{transform:none}", "ease-in-out")
K("raw", F, "0%{opacity:0}4%,43%{opacity:1}44%,100%{opacity:0}"); K("done", F, "0%,43%{opacity:0}44%,95%{opacity:1}99%,100%{opacity:0}")
K("ding", F, "0%,64%{opacity:0}67%,95%{opacity:1}98%,100%{opacity:0}")
K("boil", 1.5, "0%{opacity:0;transform:translateY(44px)}30%{opacity:.9}100%{opacity:0;transform:translateY(-4px)}", "ease-in")
K("up", 4, "0%{transform:scaleY(.2)}60%,100%{transform:scaleY(1)}", "ease-out", "transform-box:fill-box;transform-origin:50% 100%")
K("down", 4, "0%{transform:scaleY(1)}60%,100%{transform:scaleY(.2)}", "ease-out", "transform-box:fill-box;transform-origin:50% 100%")
b = D(28, 70, "Automation", 48, "#fff") + para(30, 106, ["Slow manual work goes in.", "A system that runs itself comes out."], "#e2d6ff", 19, 27)
for x, n, c, k, hs in [(590, "speed", LEAF, "up", [22, 34, 48, 64]), (728, "cost", TOMATO, "down", [64, 60, 62, 58])]:
    b += R(x, 24, 126, 114, "#1c1038", 14) + "".join(an(k, R(x+17+q*24, 96-h, 18, h, c, 3), q*.12) for q, h in enumerate(hs)) + T(x+52, 124, n, 17, "#fff", 1, "middle") + f'<path d="{f"M{x+92} 124V111M{x+86} 117L{x+92} 111L{x+98} 117" if k=="up" else f"M{x+88} 111V124M{x+82} 118L{x+88} 124L{x+94} 118"}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
b += '<clipPath id="rail"><rect y="158" width="880" height="300"/></clipPath>' + R(0, 154, W, 10, "#7d6bb0", 0)
for i, (raw, done, n, ls) in enumerate([(["copy, paste,", "repeat"], "scraper", "Data scraping", ["Collects data from websites", "and apps all by itself."]), (["same clicks", "every day"], "autopilot", "System automation", ["Runs the apps, files and", "reports nobody wants to do."]), (["a full", "manual job"], "system", "Jobs into systems", ["Rebuilds a person's daily", "routine as working software."])]):
    x, d = 158 + i*282, -i*2.7
    mesh = f'<path d="M{x-78} 196L{x-70} 262H{x+70}L{x+78} 196' + "".join(f'M{x-58+q*19.300:.0f} 236V262' for q in range(7)) + f'M{x-73} 237H{x+73}M{x-71} 250H{x+71}" fill="none" stroke="#c9d1d9" stroke-width="3" stroke-linejoin="round"/>'
    paper = R(x-62, 178, 124, 66, FG, 5) + "".join(T(x, 202+q*21, l, 15, DARK, 0, "middle") for q, l in enumerate(raw))
    gold = R(x-62, 178, 124, 66, GOLD, 16, f'stroke="{GOLD2}" stroke-width="4"') + T(x, 203, done, 18, DARK, 1, "middle") + f'<path d="M{x-9} 218l6 6l12-13" fill="none" stroke="{DARK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    b += '<g clip-path="url(#rail)">' + an("dip", f'<path d="M{x-78} 196V40M{x+78} 196V40" stroke="#c9d1d9" stroke-width="3"/>' + an("raw", paper, d) + an("done", gold, d) + mesh, d) + "</g>"
    b += R(x-128, 282, 256, 126, STEEL, 14) + R(x-112, 292, 224, 88, OIL, 8) + R(x-112, 292, 224, 8, "#ffd27a", 4)
    b += "".join(an("boil", f'<circle cx="{x-98+q*28}" cy="{306+q*13%24}" r="{4+q%3*2.500}" fill="#ffe2a3"/>', -(q*.37 % 1.5)) for q in range(8))
    b += R(x-134, 276, 268, 14, "#aab4c0", 6) + "".join(f'<circle cx="{x-100+q*22}" cy="395" r="5" fill="{[LEAF, CHEDDAR, TOMATO][q]}"/>' for q in range(3)) + an("ding", T(x+112, 400, "done!", 16, LEAF, 1, "end"), d)
    b += D(x, 444, n, 20, CHEDDAR, "middle") + para(x, 472, ls, "#fff", 15, 22, "middle")
fry = section("fry", "#3b2475", b)

# lead bot: a bright nugget drop, messages bounce down to a bin
N = 5.6
pegs = [(x, y) for r, y in enumerate((150, 205, 260, 315)) for x in range(430 + (r % 2)*35, 850, 70)]
bins = {470: 0, 640: 1, 810: 0}
def drop_path(n, x0, end):
    xs = [x0 + (end-x0)*k/4 + (14 if k % 2 else -14) * (0 < k < 4) for k in range(5)]
    ys = [96, 136, 191, 246, 301]; f = [f"0%{{opacity:0;transform:translate({x0}px,70px)}}5%{{opacity:1}}"]
    for k in range(1, 5):
        t = 5 + k*15
        f.append(f"{t}%{{transform:translate({xs[k]:.0f}px,{ys[k]}px) rotate({k*70}deg)}}" + f"{t+6}%{{transform:translate({(xs[k]+(xs[k+1] if k<4 else end))/2:.0f}px,{ys[k]-15}px) rotate({k*70+35}deg)}}")
    K(n, N, "".join(f) + f"82%{{opacity:1;transform:translate({end}px,400px) rotate(360deg)}}86%,100%{{opacity:0;transform:translate({end}px,420px) rotate(360deg)}}")
b = "".join(f'<path d="M{x} 0L{x+170} 0L{x-330} 500H{x-500}Z" fill="#fff" opacity=".13"/>' for x in range(0, 1400, 340))
b += R(396, 62, 464, 420, "#e0aa2f", 22) + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{DARK}"/><circle cx="{x-2}" cy="{y-2}" r="2.500" fill="#fff"/>' for x, y in pegs)
for k, (x0, end, d) in enumerate([(480, 640, 0), (630, 470, 1.1), (780, 640, 2.2), (630, 640, 3.3), (480, 810, 4.4)]):
    drop_path(f"n{k}", x0, end); b += f'<g class="n{k}" style="animation-delay:{d-N}s">{at(0, 9, NUG, 1.1)}</g>'
for x, n, c in [(480, "DM", BLUE), (630, "comment", LEAF), (780, "story", PINK)]: b += R(x-50, 18, 100, 62, DARK, 10) + R(x-58, 70, 116, 16, DARK, 6) + T(x, 52, n, 17, c, 1, "middle")
for x, w, n, c in [(470, 110, "skip", "#8a6a1d"), (640, 190, "real leads", TOMATO), (810, 84, "skip", "#8a6a1d")]: b += f'<path d="M{x-w/2} 404H{x+w/2}L{x+w/2-10} 482H{x-w/2+10}Z" fill="{c}"/>' + T(x, 452, n, 20, "#fff", 1, "middle")
b += D(30, 290, "Lead", 72, DARK) + D(30, 356, "bot", 72, DARK) + para(32, 398, ["Answers DMs, comments and", "story replies, then picks", "out the real leads."], DARK) + at(150, 196, "".join(at(x, y, NUG) for x, y in [(-22, -24), (18, -26), (0, -34)]) + box(), 1.75)
leads = section("leads", "#f2c14e", b)

# creator data: a full-width sea of soda, finished files float on it like ice
K("w1", 5, "to{transform:translateX(-220px)}"); K("w2", 8, "from{transform:translateX(-220px)}to{transform:none}")
K("bob", 3.2, "0%,100%{transform:translateY(-6px) rotate(-5deg)}50%{transform:translateY(8px) rotate(5deg)}", "ease-in-out", BOX)
K("rise", 6, "0%{opacity:0;transform:translateY(150px)}15%{opacity:1}85%{opacity:1}100%{opacity:0;transform:translateY(0) scale(1.15)}", "ease-in")
K("drip", 4, "0%,100%{transform:scaleY(.8)}50%{transform:scaleY(1.15)}", "ease-in-out", "transform-box:fill-box;transform-origin:50% 0")
wave = lambda y, a: f"M-10 {y}" + "".join(f"q55 {-a} 110 0t110 0" for _ in range(6)) + "V460H-10Z"
drips = "".join(an("drip", f'<path d="M{x-w} -2H{x+w}V{h}A{w} {w} 0 0 1 {x-w} {h}Z" fill="#f2c14e"/>', x*.013 % 4 - 4) for x, w, h in [(40, 22, 34), (96, 15, 12), (150, 26, 58), (214, 16, 20), (640, 17, 24), (700, 26, 64), (762, 15, 16), (816, 22, 40), (866, 16, 14)])
b = drips + D(440, 78, "Creator data", 50, FG, "middle") + para(440, 116, ["Gathers creator and affiliate data,", "then turns it into things people can use."], "#cfe8ff", 18, 27, "middle")
b += f'<g class="w2"><path d="{wave(232, 34)}" fill="#1f6feb"/></g>'
for k, (x, n, c) in enumerate([(120, "dashboard", LEAF), (332, "Excel", CHEDDAR), (544, "PDF", TOMATO), (756, "slides", BUN)]):
    b += an("bob", f'<rect x="{x-66}" y="186" width="132" height="84" rx="16" fill="#e4f7ff" opacity=".94"/><path d="M{x-52} 200H{x+20}" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' + "".join(R(x-44+q*24, 244-h, 15, h, c, 3) for q, h in enumerate([14, 24, 18, 32])) + T(x, 262, n, 15, BG, 1, "middle"), -k*.8)
b += f'<g class="w1"><path d="{wave(268, 30)}" fill="{BLUE}" opacity=".82"/></g>' + "".join(an("rise", f'<circle cx="{(x*61+30) % 880}" cy="{292+x*17 % 60}" r="{4+x%4*3}" fill="none" stroke="#fff" stroke-width="2.500" opacity=".75"/>', x*.43 % 6 - 6) for x in range(22))
for k, (x, n) in enumerate([(150, "profiles"), (440, "posts"), (720, "affiliates")]): b += an("rise", f'<circle cx="{x}" cy="340" r="50" fill="{BG}" opacity=".85"/><circle cx="{x-18}" cy="318" r="7" fill="#fff" opacity=".6"/>' + T(x, 346, n, 15, FG, 1, "middle"), -k*2)
soda = section("soda", "#0a2647", b)

# team KPIs: a huge receipt prints down the page and gets stamped
Z = 9
K("feed", Z, "0%{transform:translateY(-570px)}52%,94%{transform:none}100%{transform:translateY(-570px)}", "steps(26)")
K("stamp", Z, "0%,60%{opacity:0;transform:scale(2.600) rotate(0deg)}64%{opacity:1;transform:scale(.92) rotate(-14deg)}67%,91%{opacity:1;transform:rotate(-14deg)}93%,100%{opacity:0;transform:rotate(-14deg)}", "ease-in", BOX)
rows = [("commits", "counted"), ("activity", "collected"), ("report", "written"), ("page", "published"), ("chasing people", "none")]
zig = "".join(f"l-11 {12 if q%2==0 else -12}" for q in range(34))
rc = f'<path d="M463 0H837V552{zig}V0Z" fill="{FG}"/>' + D(650, 74, "cecilburger", 30, DARK, "middle") + T(650, 102, "team report", 17, "#59636e", 0, "middle") + f'<path d="M486 122H814M486 318H814" stroke="{DARK}" stroke-width="2" stroke-dasharray="7 6"/>'
asof, nums = stats.live()
rc += D(486, 350, "Cecil's shifts", 20, "#b5382a") + T(814, 350, asof, 16, "#59636e", 0, "end") + "".join(T(486, 382+q*30, l, 18, DARK) + T(814, 382+q*30, v, 18, "#b5382a", 1, "end") for q, (l, v) in enumerate(nums)) + f'<path d="M486 490H814" stroke="{DARK}" stroke-width="2" stroke-dasharray="7 6"/>'
rc += "".join(T(486, 156+q*34, l, 18, DARK) + T(814, 156+q*34, v, 18, DARK, 1, "end") for q, (l, v) in enumerate(rows)) + "".join(R(500+q*9.8, 500, [3, 6, 4, 7, 2][q*7 % 5], 24, DARK, 0) for q in range(31)) + T(650, 543, "no one had to ask", 16, "#59636e", 0, "middle")
b = "".join(f'<circle cx="{(q*97+20) % 880}" cy="{(q*61+30) % 610}" r="26" fill="#fff" opacity=".05"/>' for q in range(44))
b += f'<clipPath id="rc"><rect x="440" y="20" width="430" height="590"/></clipPath><g clip-path="url(#rc)"><g class="feed">{rc}{an("stamp", R(571, 203, 158, 54, "none", 8, f"""stroke="{TOMATO}" stroke-width="5" """) + D(650, 238, "ORDER UP", 23, TOMATO, "middle"))}</g></g>' + R(436, 0, 428, 26, DARK, 0) + R(452, 14, 396, 8, "#000", 4)
b += D(32, 120, "Team", 78, "#fff") + D(32, 194, "KPIs", 78, "#fff") + para(34, 248, ["Watches what the dev team", "ships, writes it up and", "publishes the report."], "#fff", 20, 30) + at(124, 580, CUP, 1.7) + at(300, 580, BURGER, 1.7)
kpi = section("kpi", "#b5382a", b)

# ---- assembly line: every burger moves one station per beat and gets one more layer
B, GAP, X0 = 3, 142, 85
K("move", B, f"0%,62%{{transform:none}}92%,100%{{transform:translateX({GAP}px)}}", "ease-in-out")
K("drop", B, "0%,8%{transform:translateY(-104px)}30%{transform:none}36%{transform:translateY(-6px)}42%,100%{transform:none}", "ease-in")
K("claw", B, "0%,8%{transform:none}16%{transform:translateY(16px)}30%,100%{transform:none}", "ease-in-out")
K("roll", B, f"0%,62%{{transform:none}}92%,100%{{transform:translateX({GAP}px)}}", "ease-in-out")
LAY = [(f'<path d="M-46-16H46V-8Q46 0 34 0H-34Q-46 0-46-8Z" fill="{BUN}"/>', 0), (R(-44, -8, 42, 8, TOMATO) + R(2, -8, 42, 8, TOMATO), -17), (R(-47, -14, 94, 14, "#5e2f1e", 7) + R(-47, -14, 94, 8, "#8f4e34", 4), -26),
  (f'<path d="M-46-7H46V-2L26 0L14 10L2 0H-24L-34 7L-46-2Z" fill="{CHEDDAR}"/>', -41), (f'<path d="M-50-8H50V-2' + "q-5 10-10 0" * 10 + f'Z" fill="{LEAF}"/>', -48), (at(-47, -37, MARK_TOP, .94), -57)]
INFO = [("DevOps", BUN, ["Docker", "Linux, Nginx", "PM2"]), ("Data", TOMATO, ["PostgreSQL", "SQLite, Redis", "BullMQ"]), ("Back-end", "#d98a6a", ["Node.js", "Fastify", "Python, Flask"]), ("Automation", CHEDDAR, ["Playwright", "webhooks", "reports"]), ("AI", LEAF, ["Claude API", "LLM agents", "chatbots"]), ("Front-end", BUN, ["TypeScript", "React, Next.js", "Three.js"])]
a = R(0, 0, W, ASM, "#f6ead2", 0) + "".join(R(q*40, 0 if q % 2 else 14, 40, 14, DARK, 0) for q in range(22)) + D(440, 74, "The stack, built fresh", 34, DARK, "middle") + R(0, 92, W, 10, EDGE, 0)
for i, (n, c, ls) in enumerate(INFO):
    x = X0 + i * GAP
    a += an("claw", f'<path d="M{x} 102V122M{x-20} 134V124H{x+20}V134" fill="none" stroke="{EDGE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
mv = "".join(at(X0+i*GAP, 262, "".join(at(0, y, l) for l, y in LAY[:i]) + at(0, LAY[i][1], an("drop", LAY[i][0]))) for i in range(6))
a += f'<clipPath id="as"><rect y="102" width="{W}" height="186"/></clipPath><g clip-path="url(#as)"><g class="move">{mv}</g>{R(0, 262, W, 22, STEEL, 0)}<path class="roll" d="M{-GAP*2} 273H1000" stroke="{DIM}" stroke-width="5" stroke-dasharray="20 15.500" stroke-linecap="round"/></g>'
for i, (n, c, ls) in enumerate(INFO):
    x = X0 + i * GAP
    a += R(x-60, 294, 120, 25, c, 8) + T(x, 312, n, 16, DARK, 1, "middle") + "".join(T(x, 337+k*18, l, 14, DARK, 0, "middle") for k, l in enumerate(ls))
asm = f'<g transform="translate(0 {TOPY["stack"]})">{a}</g>'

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
street = f'<g transform="translate(0 {TOPY['street']})">{s}</g>'

body = f'<clipPath id="all"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12"/></clipPath><g clip-path="url(#all)">{sky}{cv}{crm}{chat}{fry}{leads}{soda}{kpi}{asm}{street}{ticker}</g>'
put("restaurant", svg(W, H, "cecilburger, an animated burger shop tour through my projects", body, "".join(css)))

# profile picture, kept inside the circle GitHub crops to
put("avatar", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="{BG}"/><g transform="translate(31 42) scale(1.38)">{MARK_TOP}{MARK_LOW}</g></svg>')
