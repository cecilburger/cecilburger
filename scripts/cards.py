"""Draws every picture in assets/ except the contribution graph."""
import os
from kit import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
def save(name, w, h, label, body, css="", r=14, top=0):
    open(f"{OUT}/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top} {w} {h-top}" role="img" aria-label="{label}">{DEFS}<style>{fonts(body)}{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><clipPath id="r"><rect y="{top}" width="{w}" height="{h-top}" rx="{r}"/></clipPath><g clip-path="url(#r)">{body}</g></svg>')

# hero: the closed burger opens into an exploded view
names = ["DevOps", "Data", "Back-end", "Automation", "AI", "Front-end"]
ys, mid = [500, 428, 384, 308, 254, 196], [-23, -13, -25, -28, -18, -44]
hero = f'<rect width="880" height="560" fill="{RED}"/><ellipse cx="580" cy="504" rx="150" ry="11" fill="{INK}" opacity=".35"/>'
for i, ((b, off), y) in enumerate(zip(STACK, ys)):
    hero += f'<g transform="translate(580 {y})"><g class="o" style="--d:{430+off-y}px">{b}</g></g>'
for n, y, m in zip(names, ys, mid):
    hero += f'<g class="l"><path d="M724 {y+m}H752" stroke="{PAPER}" stroke-width="2"/><text x="760" y="{y+m+7}" font-size="21" fill="{PAPER}">{n}</text></g>'
hero += f'<text class="h" x="40" y="262" font-size="118" letter-spacing="-5" fill="{PAPER}">Cecil</text><text x="46" y="316" font-size="29" fill="{PAPER}">AI Engineer, Jakarta</text><text x="46" y="466" font-size="25" fill="{PAPER}">If I do it twice,</text><text x="46" y="498" font-size="25" fill="{PAPER}">I automate it.</text>'
save("hero", 880, 560, "Cecil, AI Engineer, Jakarta. If I do it twice, I automate it.", hero,
     ".o{animation:o 1.1s cubic-bezier(.2,.8,.2,1) .5s backwards}.l{animation:l .5s ease-out 1.4s backwards}@keyframes o{from{transform:translateY(var(--d))}}@keyframes l{from{opacity:0}}")

# one card per layer, with a close crop of that layer running across the top
MENU = [("front-end", "Front-end", TOP, 78, ["TypeScript, React, Next.js", "Tailwind CSS, Three.js"]), ("ai", "AI", LETTUCE, 48, ["Claude API, LLM agents, tool use", "Chatbots, prompt engineering"]),
 ("automation", "Automation", CHEESE, 53, ["Playwright, webhooks", "API integrations, scheduled reports"]), ("back-end", "Back-end", PATTY, 70, ["Node.js, Fastify, Express", "Python, Flask"]),
 ("data", "Data", TOMATO, 46, ["PostgreSQL, SQLite, Redis", "BullMQ, pandas"]), ("devops", "DevOps", HEEL, 64, ["Docker Compose, Linux", "Nginx, PM2"])]
for f, t, b, y, ls in MENU:
    save("layer-" + f, 400, 190, t + ": " + ", ".join(ls), f'<rect width="400" height="190" fill="{PAPER}"/>' + at(200, y, b, 2.3 if b is TOMATO else 1.62)
         + f'<text class="h" x="24" y="122" font-size="25" fill="{INK}">{t}</text>' + "".join(f'<text x="24" y="{148+n*23}" font-size="17.500" fill="#5B4640">{l}</text>' for n, l in enumerate(ls)))

steps = ["Plan", "Build", "Test", "Review", "Deploy"]; take = [1, 3, 4, 5, 6]
save("process", 880, 270, "How I work: plan, build, test, review, deploy", f'<rect width="880" height="270" fill="{PAPER}"/><path d="M0 196H880V270H0Z" fill="{INK}"/>'
     + "".join(at(96 + i*172, 196, burger(take[i]), .5) + f'<text class="h c" x="{96+i*172}" y="242" font-size="24" fill="{PAPER}">{s}</text>' for i, s in enumerate(steps)), top=40)
for f, t, s, bg in [("btn-website", "Website", "sparkinnovation.id", RED), ("btn-linkedin", "LinkedIn", "Get in touch", INK)]:
    save(f, 400, 92, f"{t}: {s}", f'<rect width="400" height="92" fill="{bg}"/><text class="h" x="24" y="43" font-size="24" fill="{PAPER}">{t}</text><text x="24" y="69" font-size="18" fill="{PAPER}">{s}</text><path d="M344 46H372M361 35L372 46L361 57" fill="none" stroke="{PAPER}" stroke-width="3"/>')
