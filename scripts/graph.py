"""Draws assets/contributions.svg: a burger eating the last year of contributions.
Uses the gh CLI, so it needs GH_TOKEN or a gh login."""
import json, os, subprocess, datetime as dt
from kit import *
USER = os.environ.get("PROFILE_USER", "cecilburger")
Q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}"
out = subprocess.run(["gh", "api", "graphql", "-f", "query=" + Q, "-f", "u=" + USER], check=True, capture_output=True, text=True).stdout
cal = json.loads(out)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks, total = cal["weeks"], cal["totalContributions"]
COL = dict(NONE="#3A2823", FIRST_QUARTILE="#84301D", SECOND_QUARTILE="#C2402A", THIRD_QUARTILE="#F07A4B", FOURTH_QUARTILE="#FFC79A")
STEP, S, X0, Y0, T, EAT = 16, 13, 16, 112, 16, 80   # EAT: % of the loop spent eating
START, END = -150, 900
if not total: raise SystemExit("0 public contributions: is the Private contributions setting on? Graph left as it was.")
css, base, food, months = [], [], [], []
last = None
for i, w in enumerate(weeks):
    x = X0 + i * STEP
    hit = (x - 70 - START) / (END - START) * EAT     # when the mouth reaches this column
    css.append(f"@keyframes k{i}{{0%,{hit:.2f}%{{opacity:1}}{hit+.4:.2f}%,96%{{opacity:0}}100%{{opacity:1}}}}.k{i}{{animation:k{i} {T}s linear infinite}}")
    cells = ""
    for d in w["contributionDays"]:
        y = Y0 + d["weekday"] * STEP
        r = f'<rect x="{x}" y="{y}" width="{S}" height="{S}" rx="3" fill="%s"/>'
        base.append(r % COL["NONE"])
        if d["contributionCount"]:
            cells += r % COL[d["contributionLevel"]]
    if cells: food.append(f'<g class="k{i}">{cells}</g>')
    m = dt.date.fromisoformat(w["contributionDays"][0]["date"])
    if m.month != last:
        if last and i < len(weeks) - 2: months.append(f'<text x="{x}" y="100" font-size="15" fill="#C9B5AC">{m:%b}</text>')
        last = m.month
MONTHS = [f'{dt.date(2000, n, 1):%b}' for n in range(1, 13)]
title = f'{total:,} contributions in the last year'
half = lambda c, b: f'<g class="{c}">{b}</g>'
TOPH = at(0, 0, at(0, -44, LETTUCE) + at(0, -64, TOP))
BOTH = at(0, 0, at(0, 92, HEEL) + at(0, 48, TOMATO) + at(0, 28, PATTY) + at(0, 10, CHEESE))
art = f'<rect width="880" height="250" fill="{INK}"/><text class="h" x="16" y="52" font-size="30" fill="{PAPER}">{title}</text>{"".join(months)}{"".join(base)}{"".join(food)}<g transform="translate(65 168)"><g class="go"><g transform="scale(.46)">{half("bot", BOTH)}{half("top", TOPH)}</g></g></g>'
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 250" role="img" aria-label="{title}">{DEFS}<style>{fonts(art)}
.go{{transform:translateX({START}px);animation:go {T}s linear infinite}}
.top,.bot{{transform-origin:-130px 0;animation:top .55s ease-in-out infinite alternate}}.bot{{animation-name:bot}}
@keyframes go{{0%{{transform:translateX({START}px)}}{EAT}%,100%{{transform:translateX({END}px)}}}}
@keyframes top{{from{{transform:translateY(34px)}}to{{transform:rotate(-15deg)}}}}
@keyframes bot{{to{{transform:rotate(11deg)}}}}
{"".join(css)}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<clipPath id="c"><rect width="880" height="250" rx="14"/></clipPath><g clip-path="url(#c)">{art}</g></svg>'''
open(os.path.join(os.path.dirname(__file__), "..", "assets", "contributions.svg"), "w").write(svg)
print(total, "contributions,", len(weeks), "weeks,", len(svg), "bytes")
