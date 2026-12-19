"""Shared by cards.py and graph.py: colours, the Archivo font (SIL Open Font License) and the burger layers."""
import base64, re, subprocess, urllib.parse
RED, INK, PAPER = "#D63A1E", "#231512", "#F7F3EE"

def _font(spec, chars):
    get = lambda x: subprocess.run(["curl", "-sSfL", "-A", "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130.0 Safari/537.36", x], check=True, capture_output=True).stdout
    css = get(f"https://fonts.googleapis.com/css2?family={spec}&text=" + urllib.parse.quote("".join(sorted(set(chars))))).decode()
    return base64.b64encode(get(re.search(r"url\((\S+?)\)", css)[1])).decode()

def fonts(body):
    "embeds only the letters the picture uses; class h is the wide heading cut"
    pick = lambda head: "".join(t for a, t in re.findall(r"<text([^>]*)>([^<]+)", body) if ('class="h' in a) == head).replace("&amp;", "&") + " "
    return "".join(f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{_font(s, pick(h))}) format("woff2")}}' for n, s, h in
                   [("H", "Archivo:wdth,wght@125,800", True), ("B", "Archivo:wght@500", False)]) + \
        'text{font-family:B,"Helvetica Neue",Arial,sans-serif;font-weight:500}.h{font-family:H,"Helvetica Neue",Arial,sans-serif;font-weight:800}.c{text-anchor:middle}'

_g = lambda i, *s: f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in s) + "</linearGradient>"
DEFS = "<defs>" + _g("gB", (0, "#E9A257"), (.55, "#CF7A30"), (1, "#A9551C")) + _g("gU", (0, "#F6D9A8"), (.2, "#DB9448"), (1, "#B4621F")) + _g("gP", (0, "#6E3A20"), (.5, "#4B2413"), (1, "#2E140A")) + _g("gT", (0, "#EE6A4E"), (.35, "#C92E1C"), (1, "#8F1B10")) + _g("gL", (0, "#A9D46A"), (1, "#4D8B2C")) + _g("gC", (0, "#FFCE5C"), (1, "#F09A1A")) + "</defs>"
_seeds = [(-74,-74,-38),(-46,-90,-22),(-14,-82,10),(-30,-66,-12),(16,-98,4),(46,-84,24),(22,-66,14),(76,-68,40),(58,-54,30),(-62,-52,-30),(98,-44,52)]
_frill = lambda ds: "".join(f"q-13 {d} -26 0" for d in ds)
# 280 wide, centred on x=0, standing on y=0
TOP = '<path d="M-130 0Q-138-2-137-16C-132-78-78-108 0-108S132-78 137-16Q138-2 130 0Z" fill="url(#gB)"/><path d="M-118-34C-106-70-70-90-28-97C-64-82-92-62-104-32Q-112-22-118-34Z" fill="#fff" opacity=".22"/>' + "".join(f'<g transform="translate({x} {y}) rotate({r})"><ellipse cx="1" cy="1.800" rx="6" ry="3.600" fill="#8C4413" opacity=".55"/><ellipse rx="6" ry="3.500" fill="#FBE9C6"/></g>' for x, y, r in _seeds)
LETTUCE = f'<path d="M130-24V-14{_frill([24, 30, 22, 28, 32, 22, 28, 24, 30, 22])}V-24Z" fill="#3F7824"/><path d="M-143-18Q-140-32-120-31Q0-38 120-31Q140-32 143-18{_frill([20, 28, 18, 30, 22, 26, 18, 30, 20, 28, 20])}Z" fill="url(#gL)"/>'
CHEESE = '<path d="M-136-34H136V-24L92-19L58-1Q52 2 46-1L10-20H-50L-84-4Q-90-1-96-4L-136-24Z" fill="url(#gC)"/><path d="M-136-34H136V-31H-136Z" fill="#FFE39A"/>'
PATTY = '<path d="M-128-48Q-96-53-62-50T4-51T70-50T126-48Q140-42 139-25T126-2Q92 2 58 0T-8 1T-74 0T-127-2Q-139-8-139-25T-128-48Z" fill="url(#gP)"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.5}" fill="{c}" opacity=".6"/>' for x, y, r, c in [(-108,-30,9,"#8A4E2E"),(-72,-18,7,"#24100A"),(-44,-34,10,"#8A4E2E"),(-10,-16,8,"#24100A"),(18,-34,8,"#8A4E2E"),(52,-20,9,"#24100A"),(84,-34,10,"#8A4E2E"),(110,-17,6,"#24100A")])
TOMATO = '<rect x="-126" y="-24" width="124" height="22" rx="11" fill="url(#gT)"/><rect x="0" y="-24" width="126" height="22" rx="11" fill="url(#gT)"/><path d="M-114-19H-16M12-19H114" stroke="#FFB29C" stroke-width="2.500" stroke-linecap="round" opacity=".8"/>'
HEEL = '<path d="M-134-46H134V-24Q132 0 104 0H-104Q-132 0-134-24Z" fill="url(#gU)"/>'
# drawing order bottom to top, with the height each one sits at in a closed burger
STACK = [(HEEL, 0), (TOMATO, -44), (PATTY, -64), (CHEESE, -82), (LETTUCE, -106), (TOP, -126)]
at = lambda x, y, b, s=1: f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def burger(n=6): return "".join(at(0, y, b) for b, y in STACK[:n])
