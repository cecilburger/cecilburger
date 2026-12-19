"""Draws assets/contributions.svg: a burger eating the last year of contributions.
Uses the gh CLI, so it needs GH_TOKEN or a gh login."""
import json, os, subprocess, datetime as dt
from kit import *
USER = os.environ.get("PROFILE_USER", "cecilburger")
Q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}"
out = subprocess.run(["gh", "api", "graphql", "-f", "query=" + Q, "-f", "u=" + USER], check=True, capture_output=True, text=True).stdout
cal = json.loads(out)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks, total = cal["weeks"], cal["totalContributions"]
COL = dict(NONE="#1b2129", FIRST_QUARTILE="#5c3a1c", SECOND_QUARTILE="#99602b", THIRD_QUARTILE="#d98a45", FOURTH_QUARTILE="#ffc183")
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
        if last and i < len(weeks) - 2: months.append(f'<text x="{x}" y="98" style="font-size:14px;fill:{DIM}">{m:%b}</text>')
        last = m.month
MONTHS = [f'{dt.date(2000, n, 1):%b}' for n in range(1, 13)]
title = f'{total:,} contributions in the last year'
art = f'<text class="b" x="16" y="48" style="font-size:24px"><tspan fill="{BUN}">{total:,}</tspan> contributions in the last year</text>{"".join(months)}{"".join(base)}{"".join(food)}<g class="go"><g transform="translate(0 110) scale(1.35)"><g class="top">{MARK_TOP}</g><g class="bot">{MARK_LOW}</g></g></g>'
css = f""".go{{transform:translateX({START}px);animation:go {T}s linear infinite}}.top,.bot{{transform-origin:6px 41px;animation:top .5s ease-in-out infinite alternate}}.bot{{animation-name:bot}}
@keyframes go{{0%{{transform:translateX({START}px)}}{EAT}%,100%{{transform:translateX({END}px)}}}}@keyframes top{{to{{transform:rotate(-20deg)}}}}@keyframes bot{{to{{transform:rotate(14deg)}}}}""" + "".join(css)
svg = svg(880, 250, title, art, css)
open(os.path.join(os.path.dirname(__file__), "..", "assets", "contributions.svg"), "w").write(svg)
print(total, "contributions,", len(weeks), "weeks,", len(svg), "bytes")
