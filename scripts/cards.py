"""Draws the terminal banner, the pipeline and the profile picture."""
import os, sys
from itertools import cycle
from kit import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
put = lambda n, s: open(f"{OUT}/{n}.svg", "w").write(s)

# burger printed with the names of the tools; one (left, right) span per row, 44 columns
LAYERS = [(BUN, "typescript react next.js tailwind three.js ", [(13,31),(8,36),(5,39),(3,41),(2,42),(1,43),(1,43)]),
 (LEAF, "claude-api llm-agents tool-use chatbots prompts ", [(0,44),(0,44)]),
 (CHEDDAR, "playwright webhooks api reports ", [(1,43),(6,15)]),
 (BEEF, "node.js fastify express python flask ", [(1,43),(0,44),(1,43)]),
 (TOMATO, "postgresql sqlite redis bullmq pandas ", [(2,42)]),
 (BUN, "docker-compose linux nginx pm2 ", [(1,43),(1,43),(3,41)])]
CW, art, y, n = 8.6, "", 112, 0
for col, words, rows in LAYERS:
    it = cycle(words.replace(" ", "·"))
    for a, b in rows:
        spans = [(a, b)] if (a, b) != (6, 15) else [(6, 15), (27, 35)]
        for p, q in spans:
            t = "".join(next(it) for _ in range(q - p))
            art += f'<text class="p b" x="{30+p*CW:.1f}" y="{y}" textLength="{(q-p)*CW:.1f}" style="font-size:14.3px;fill:{col};animation-delay:{1.1+n*.06:.2f}s">{t}</text>'
        y += 15.5; n += 1
    y += 4
info = [("role", "AI Engineer"), ("also", "IT Project Manager"), ("based", "Jakarta, GMT+7"), ("code", "TypeScript, Python, SQL"), ("builds", "AI CRMs, chatbots, scrapers"), ("", "and automatic reports"), ("rule", "if I do it twice,"), ("", "I automate it")]
X = 454
right = f'<g class="p" style="animation-delay:1.3s"><text class="b" x="{X}" y="122" style="font-size:32px;fill:{BUN}">cecil</text><path d="M{X} 142H850" stroke="{LINE}" stroke-width="1.500"/></g>'
for i, (k, v) in enumerate(info):
    right += f'<g class="p" style="animation-delay:{1.5+i*.12:.2f}s"><text x="{X}" y="{174+i*28}" style="fill:{BLUE}">{k}</text><text x="{X+86}" y="{174+i*28}">{v}</text></g>'
cmd = "./cecilburger --whoami"
top = f'<text class="b" x="30" y="76" style="fill:{LEAF}">$</text><svg x="54" y="54" width="{len(cmd)*11.4+6:.0f}" height="32"><g class="type"><text x="0" y="22">{cmd}</text></g></svg>'
H = int(y) + 50
end = f'<g class="p" style="animation-delay:2.6s"><text class="b" x="30" y="{H-24}" style="fill:{LEAF}">$</text><rect class="cur" x="54" y="{H-40}" width="11" height="21" fill="{FG}"/></g>'
put("terminal", svg(880, H, "cecil: AI Engineer and IT Project Manager in Jakarta. Rule: if I do it twice, I automate it.", window(880, "cecil@jakarta: ~") + top + art + right + end,
  f".p{{animation:p .25s ease-out backwards}}.type text{{clip-path:inset(0 0 0 0);animation:t .9s steps({len(cmd)}) backwards}}.cur{{animation:c 1.1s steps(1) infinite}}@keyframes p{{from{{opacity:0}}}}@keyframes t{{from{{clip-path:inset(0 100% 0 0)}}}}@keyframes c{{50%{{opacity:0}}}}"))

# pipeline
steps, W = ["plan", "build", "test", "review", "deploy"], 148
b = f'<path d="M100 62H780" stroke="{LINE}" stroke-width="2"/><path class="run" d="M100 62H780" stroke="{LEAF}" stroke-width="2" pathLength="100" stroke-dasharray="100"/>'
for i, s in enumerate(steps):
    x = 24 + i * 171
    b += f'<rect x="{x}" y="34" width="{W}" height="56" rx="8" fill="{BAR}" stroke="{LINE}" stroke-width="1.500"/><g class="ok" style="animation-delay:{.3+i*.45:.2f}s"><circle cx="{x+26}" cy="62" r="9" fill="{LEAF}"/><path d="M{x+21.5} 62.500L{x+25} 66L{x+31} 58.500" fill="none" stroke="{BG}" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"/></g><text x="{x+46}" y="69" style="font-size:21px">{s}</text>'
put("pipeline", svg(880, 124, "How I work: plan, build, test, review, deploy", b, ".run{animation:r 2.2s linear backwards}.ok{animation:o .2s backwards}@keyframes r{from{stroke-dashoffset:100}}@keyframes o{from{opacity:0}}"))

# profile picture, kept inside the circle GitHub crops to
put("avatar", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="{BG}"/><g transform="translate(31 42) scale(1.38)">{MARK_TOP}{MARK_LOW}</g></svg>')
