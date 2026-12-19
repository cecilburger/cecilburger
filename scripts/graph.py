"""Draws assets/contributions.svg: a burger eating the last year of contributions.
Uses the gh CLI, so it needs GH_TOKEN or a gh login."""
import json, os, subprocess, datetime as dt
USER = os.environ.get("PROFILE_USER", "cecilburger")
Q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}"
out = subprocess.run(["gh", "api", "graphql", "-f", "query=" + Q, "-f", "u=" + USER], check=True, capture_output=True, text=True).stdout
cal = json.loads(out)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks, total = cal["weeks"], cal["totalContributions"]
COL = dict(NONE="#472A1A", FIRST_QUARTILE="#8A4D18", SECOND_QUARTILE="#C8741F", THIRD_QUARTILE="#F7A233", FOURTH_QUARTILE="#FFDD75")
STEP, S, X0, Y0, T, EAT = 16, 13, 16, 112, 16, 80   # EAT: % of the loop spent eating
START, END = -150, 900
if not total: raise SystemExit("0 public contributions: is the Private contributions setting on? Graph left as it was.")
css, base, food, months = [], [], [], []
last = None
for i, w in enumerate(weeks):
    x = X0 + i * STEP
    at = (x - 70 - START) / (END - START) * EAT     # when the mouth reaches this column
    css.append(f"@keyframes k{i}{{0%,{at:.2f}%{{opacity:1}}{at+.4:.2f}%,96%{{opacity:0}}100%{{opacity:1}}}}.k{i}{{animation:k{i} {T}s linear infinite}}")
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
        if last and i < len(weeks) - 2: months.append(f'<text class="m" x="{x}" y="100">{m:%b}</text>')
        last = m.month
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 250" role="img" aria-label="{total:,} contributions in the last year, being eaten by a burger">
<style>
text{{font-family:"Avenir Next","Segoe UI",Ubuntu,Helvetica,Arial,sans-serif;fill:#FFF0CF}}
.h{{font-size:30px;font-weight:800}}.m{{font-size:15px;font-weight:500;fill:#D9B48A}}
.go{{transform:translateX({START}px);animation:go {T}s linear infinite}}
.top{{transform-origin:12px 70px;animation:top .5s ease-in-out infinite alternate}}
.bot{{transform-origin:12px 70px;animation:bot .5s ease-in-out infinite alternate}}
@keyframes go{{0%{{transform:translateX({START}px)}}{EAT}%,100%{{transform:translateX({END}px)}}}}
@keyframes top{{from{{transform:rotate(0)}}to{{transform:rotate(-24deg)}}}}
@keyframes bot{{from{{transform:rotate(0)}}to{{transform:rotate(16deg)}}}}
{"".join(css)}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<clipPath id="c"><rect width="880" height="250" rx="24"/></clipPath>
<g clip-path="url(#c)"><rect width="880" height="250" fill="#2B1408"/>
<text class="h" x="16" y="50">{total:,} contributions, one hungry burger</text>
{"".join(months)}{"".join(base)}{"".join(food)}
<g transform="translate(0 98)"><g class="go">
<g class="bot"><rect x="4" y="72" width="122" height="20" rx="10" fill="#6B3216"/><rect x="8" y="90" width="114" height="10" rx="5" fill="#E4412B"/><path d="M8 100H122V108Q122 130 100 130H30Q8 130 8 108Z" fill="#E08A36"/></g>
<g class="top"><path d="M8 56Q8 4 65 4T122 56Z" fill="#E9953F"/><path d="M22 40Q28 20 46 14" fill="none" stroke="#FFD9A0" stroke-width="5" stroke-linecap="round"/><g fill="#FFF0CF"><ellipse cx="60" cy="16" rx="5" ry="3"/><ellipse cx="50" cy="32" rx="5" ry="3"/><ellipse cx="76" cy="20" rx="5" ry="3"/></g><circle cx="92" cy="36" r="8" fill="#fff"/><circle cx="95" cy="37" r="4" fill="#2B1408"/><path d="M2 56H128V64Q118 74 107 65Q97 74 86 65Q76 74 65 65Q54 74 44 65Q33 74 23 65Q12 74 2 64Z" fill="#4FA83D"/></g>
</g></g></g></svg>'''
open(os.path.join(os.path.dirname(__file__), "..", "assets", "contributions.svg"), "w").write(svg)
print(total, "contributions,", len(weeks), "weeks,", len(svg), "bytes")
