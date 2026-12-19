"""Draws the burger shop: every picture in assets/ except the contribution graph.
Font: Fredoka (SIL Open Font License), a small subset is embedded in each SVG."""
import base64, os, re, subprocess, urllib.parse
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
INK, RED, DRED, MUS, CREAM, PINK = "#3A1B0C", "#E8483A", "#B93226", "#FFC531", "#FFF4DC", "#FF8F9A"

def font(chars):
    u = "https://fonts.googleapis.com/css2?family=Fredoka:wght@600&text=" + urllib.parse.quote("".join(sorted(set(chars))))
    get = lambda x: subprocess.run(["curl", "-sSfL", "-A", "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130.0 Safari/537.36", x], check=True, capture_output=True).stdout
    return base64.b64encode(get(re.search(r"url\((\S+?)\)", get(u).decode())[1])).decode()

def save(name, w, h, label, body, css=""):
    text = "".join(re.findall(r">([^<>]+)<", body)).replace("&amp;", "&") + " "
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><style>
@font-face{{font-family:F;src:url(data:font/woff2;base64,{font(text)}) format("woff2")}}
text{{font-family:F,"Arial Rounded MT Bold","Segoe UI",sans-serif;font-weight:600;fill:{INK}}}.c{{text-anchor:middle}}.w{{fill:#fff}}
.eye{{animation:blink 4.5s infinite;transform-box:fill-box;transform-origin:center}}
.hop{{animation:hop 1.6s ease-in-out infinite}}.sway{{animation:sway 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}}
@keyframes blink{{0%,93%,100%{{transform:none}}96%{{transform:scaleY(.1)}}}}
@keyframes hop{{0%,60%,100%{{transform:none}}30%{{transform:translateY(-9px)}}}}
@keyframes sway{{0%,100%{{transform:rotate(-5deg)}}50%{{transform:rotate(5deg)}}}}
{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style><clipPath id="r"><rect width="{w}" height="{h}" rx="26"/></clipPath><g clip-path="url(#r)">{body}</g></svg>'''
    open(f"{OUT}/{name}.svg", "w").write(svg)

def face(x, y, s=1, ink=INK):
    e = lambda cx: f'<g class="eye"><circle cx="{cx}" cy="0" r="6.5" fill="{ink}"/><circle cx="{cx+2}" cy="-2.5" r="{2.4 if ink == INK else 3.6}" fill="{"#fff" if ink == INK else INK}"/></g>'
    return (f'<g transform="translate({x} {y}) scale({s})">{e(-19)}{e(19)}<path d="M-7 3Q-3.500 9 0 3Q3.500 9 7 3" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<ellipse cx="-31" cy="9" rx="7" ry="4.500" fill="{PINK}"/><ellipse cx="31" cy="9" rx="7" ry="4.500" fill="{PINK}"/></g>')
def at(x, y, body, s=1, cls="", delay=0):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="{cls}" style="animation-delay:{delay}s">{body}</g></g>'
seed = lambda *p: "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="#FFF4DC" transform="rotate({r} {x} {y})"/>' for x, y, r in p)

# ingredients, centred on x=0 and standing on y=0
BUN = '<path d="M-55 0Q-62 0-62-10Q-58-66 0-66T62-10Q62 0 55 0Z" fill="#EDA04C"/><path d="M-46-30Q-38-48-22-54" fill="none" stroke="#FFD9A0" stroke-width="6" stroke-linecap="round"/>' + seed((-4,-54,10),(18,-50,25),(36,-40,40))
LET = '<path d="M-64-24Q-64-40-50-40H50Q64-40 64-24V-12Q54 4 42-8Q30 6 18-8Q6 6-6-8Q-18 6-30-8Q-42 6-52-6Q-62 0-64-12Z" fill="#62BB4C"/><path d="M-64-24Q-64-40-50-40H50Q64-40 64-24Q60-32 50-32H-50Q-60-32-64-24Z" fill="#95DA78"/>'
CHE = '<path d="M-60-40H60V-16L46-12L34 2Q30 6 26 2L14-12H-34L-42-2Q-46 2-50-2L-60-14Z" fill="#FFB02E"/><path d="M-60-40H60V-33H-60Z" fill="#FFD27A"/>'
PAT = '<rect x="-62" y="-42" width="124" height="42" rx="20" fill="#5A2A12"/><rect x="-62" y="-42" width="124" height="35" rx="17" fill="#87451F"/>'
TOM = '<rect x="-58" y="-38" width="116" height="38" rx="18" fill="#B93226"/><rect x="-58" y="-38" width="116" height="31" rx="15" fill="#F05A4A"/>'
BOT = '<path d="M-58-40H58V-22Q58 0 36 0H-36Q-58 0-58-22Z" fill="#E08F3C"/><path d="M-58-40H58V-32H-58Z" fill="#FFD9A0"/>'
def mini(n, f=True):
    "a burger with the first n layers; the top one has the face"
    L = [(BOT, 0, -15), (PAT, -30, -24), (CHE, -54, -25), (LET, -76, -22), (BUN, -100, -26)][:n]
    return "".join(at(0, y, b) for b, y, _ in L) + (face(0, L[-1][1] + L[-1][2], .9, "#fff" if n == 2 else INK) if f else "")
FRY = "".join(f'<rect x="{x}" y="{y}" width="13" height="70" rx="3" fill="{c}"/>' for x, y, c in [(-38,-104,"#FFD257"),(-24,-118,"#FFC02E"),(-10,-108,"#FFD257"),(4,-122,"#FFC02E"),(18,-106,"#FFD257"),(30,-114,"#FFC02E")]) + '<path d="M-48-68Q0-48 48-68L38-6Q37 0 30 0H-30Q-37 0-38-6Z" fill="#E8483A"/>' + face(0, -32, .85)
CUP = '<path d="M8-96L18-134H34" fill="none" stroke="#E8483A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-36-86H36L28-6Q27 0 20 0H-20Q-27 0-28-6Z" fill="#8FD3E8"/><path d="M-34-66H34L30-24H-30Z" fill="#E4F7FC"/><rect x="-42" y="-98" width="84" height="14" rx="7" fill="#fff"/>' + face(0, -47, .75)
KET = '<path d="M-7-118H7L11-96H-11Z" fill="#B93226"/><path d="M-28-72Q-28-98 0-98T28-72V-10Q28 0 18 0H-18Q-28 0-28-10Z" fill="#E8483A"/><rect x="-28" y="-62" width="56" height="38" fill="#FFF4DC"/>' + face(0, -45, .66)
HEART = lambda x, y, s, d: at(x, y, f'<path d="M0 8C-16-4-10-16 0-8C10-16 16-4 0 8Z" fill="{RED}"/>', s, "hop", d)
awning = lambda w, n, h: "".join(f'<path d="M{i*w/n} 0H{(i+1)*w/n}V{h}A{w/n/2} {w/n/2} 0 0 1 {i*w/n} {h}Z" fill="{RED if i%2==0 else "#fff"}"/>' for i in range(n))
check = lambda w, y, s, c: "".join(f'<rect x="{i*s}" y="{y+(i%2)*s}" width="{s}" height="{s}" fill="{c}"/>' for i in range(w//s+1))

# 1. shop front
def layer(k, y, body, label, lx=0, col="w", dy=-14):
    return f'<g transform="translate(655 {y})"><g class="in" style="animation-delay:{k*.25:.2f}s"><g class="bob" style="--y:{-2*k}px;animation-delay:{2+k*.1:.1f}s"><g transform="scale(2.75 1.5)">{body}</g><text class="c {col}" x="0" y="{dy}" font-size="27">{label}</text></g></g></g>'
bigbun = '<path d="M-150 0Q-168 0-168-20C-164-112-92-152 0-152S164-112 168-20Q168 0 150 0Z" fill="#EDA04C"/><path d="M-134-62Q-120-100-84-120" fill="none" stroke="#FFD9A0" stroke-width="11" stroke-linecap="round"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="6" fill="#FFF4DC" transform="rotate({r} {x} {y})"/>' for x,y,r in [(-38,-128,-20),(10,-134,8),(58,-122,24),(98,-96,38),(-8,-108,12)]) + face(0, -70, 1.55)
front = (f'<rect width="880" height="640" fill="{MUS}"/><circle cx="655" cy="350" r="290" fill="#FFD666"/>'
  f'<rect y="560" width="880" height="80" fill="{RED}"/><ellipse cx="655" cy="572" rx="196" ry="15" fill="{DRED}"/>'
  '<text x="40" y="282" font-size="140">Cecil</text><text x="46" y="346" font-size="30">AI Engineer, Jakarta</text>'
  f'<path d="M70 384H376Q396 384 396 404V420L446 408L396 450V474Q396 494 376 494H70Q50 494 50 474V404Q50 384 70 384Z" fill="{CREAM}"/><text x="78" y="430" font-size="30">If I do it twice,</text><text x="78" y="468" font-size="30">I automate it!</text>'
  '<text class="w" x="46" y="610" font-size="30">Fresh AI, made to order</text>'
  + HEART(418, 190, 1.7, 0) + HEART(452, 236, 1.1, .5) + HEART(420, 330, 1.2, .9)
  + layer(0, 570, BOT, "DevOps", col="", dy=-18) + layer(1, 506, TOM, "Data", dy=-20) + layer(2, 446, PAT, "Back-end", dy=-25)
  + layer(3, 388, CHE, "Automation", col="", dy=-26) + layer(4, 334, LET, "AI", dy=-19)
  + f'<g transform="translate(655 270)"><g class="in" style="animation-delay:1.25s"><g class="bob" style="--y:-10px;animation-delay:2.5s">{bigbun}<text class="c" y="-14" font-size="27">Front-end</text></g></g></g>'
  + awning(880, 11, 48))
save("shop", 880, 640, "Cecil, AI Engineer, Jakarta", front,
  ".in{animation:drop .6s cubic-bezier(.3,1.35,.6,1) backwards}.bob{animation:bob 3.6s ease-in-out infinite}@keyframes drop{from{transform:translateY(-640px)}to{transform:none}}@keyframes bob{0%,100%{transform:none}50%{transform:translateY(var(--y))}}")

# 2. section signs
for name, t in [("sign-menu", "On the menu"), ("sign-kitchen", "In the kitchen"), ("sign-order", "Order here")]:
    save(name, 880, 110, t, f'<rect width="880" height="110" fill="{RED}"/>{check(880, 0, 11, "#fff")}{check(880, 88, 11, "#fff")}<text class="c w" x="440" y="70" font-size="42">{t}</text>'
         + at(250, 84, mini(5), .38, "hop") + at(630, 86, CUP, .5, "hop", .5))

# 3. menu cards
MENU = [("front-end", "Front-end", BUN, -24, INK, "#FFE3A8", ["TypeScript, React", "Next.js, Tailwind CSS", "Three.js"]),
 ("ai", "AI", LET, -22, INK, "#DDF3CF", ["Claude API, LLM agents", "Tool use, chatbots", "Prompt engineering"]),
 ("automation", "Automation", CHE, -24, INK, "#FFEBB5", ["Playwright, webhooks", "API integrations", "Scheduled reports"]),
 ("back-end", "Back-end", PAT, -26, "#fff", "#F0D6C0", ["Node.js, Fastify", "Express, Python", "Flask"]),
 ("data", "Data", TOM, -24, INK, "#FFD5CF", ["PostgreSQL, SQLite", "Redis, BullMQ", "pandas"]),
 ("devops", "DevOps", BOT, -18, INK, "#FBDDB5", ["Docker Compose", "Linux, Nginx", "PM2"])]
for i, (f, t, b, fy, ink, bg, ls) in enumerate(MENU):
    save("menu-" + f, 400, 170, t + ": " + ", ".join(ls), f'<rect width="400" height="170" fill="{bg}"/><ellipse cx="88" cy="122" rx="56" ry="7" fill="{INK}" opacity=".16"/>'
      + at(88, 120 if b is not BUN else 122, b + face(0, fy, .9, ink), 1.1, "hop", i * .25)
      + f'<text x="176" y="50" font-size="28">{t}</text>' + "".join(f'<text x="176" y="{82+n*26}" font-size="19">{l}</text>' for n, l in enumerate(ls)))

# 4. assembly line
steps = ["Plan", "Build", "Test", "Review", "Deploy"]
save("kitchen", 880, 330, "How I work: plan, build, test, review, deploy", f'<rect width="880" height="330" fill="#FFE3A8"/>'
  + "".join(at(96 + i*172, 226, mini(i+1), .92, "hop", i*.3) for i in range(5))
  + f'<rect y="224" width="880" height="30" fill="{INK}"/><path class="belt" d="M-40 239H920" stroke="#8A5A3C" stroke-width="6" stroke-dasharray="22 18" stroke-linecap="round"/><rect y="254" width="880" height="76" fill="{RED}"/>'
  + "".join(f'<text class="c w" x="{96+i*172}" y="304" font-size="32">{s}</text>' for i, s in enumerate(steps)),
  ".belt{animation:belt 1.2s linear infinite}@keyframes belt{to{transform:translateX(40px)}}")
for f, ls, b, bg in [("rule-human", ["AI suggests,", "a human approves"], CUP, "#D5EFF7"), ("rule-small", ["Small branches,", "tested first"], KET, "#FFD5CF")]:
    save(f, 400, 170, " ".join(ls), f'<rect width="400" height="170" fill="{bg}"/>' + at(76, 154, b, 1.02, "sway") + "".join(f'<text x="146" y="{80+n*36}" font-size="27">{l}</text>' for n, l in enumerate(ls)))

# 5. buttons and goodbye
for f, t, s, b, c, d in [("btn-website", "My website", "sparkinnovation.id", mini(5), MUS, "#D99A0E"), ("btn-linkedin", "LinkedIn", "Come say hi", FRY, "#8FD3E8", "#4FA3BD")]:
    save(f, 400, 130, t, f'<rect width="400" height="130" rx="26" fill="{d}"/><rect width="400" height="118" rx="26" fill="{c}"/>' + at(72, 102, b, .52 if f == "btn-website" else .68, "hop") + f'<text x="134" y="56" font-size="30">{t}</text><text x="134" y="86" font-size="20">{s}</text><path class="go" d="M346 44L362 60L346 76" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
      ".go{animation:go 1.2s ease-in-out infinite}@keyframes go{50%{transform:translateX(7px)}}")
save("bye", 880, 250, "Thanks for stopping by", f'<rect width="880" height="250" fill="#FFD5CF"/><rect y="206" width="880" height="44" fill="#fff"/>{check(880, 206, 22, RED)}<text class="c" x="440" y="54" font-size="36">Thanks for stopping by!</text>'
  + "".join(at(x, 212, b, s, "sway", -d) for x, b, s, d in [(130, CUP, .95, 0), (285, FRY, 1, .6), (440, mini(5), .78, 1.2), (595, KET, 1.05, .3), (750, FRY, 1, .9)]))
