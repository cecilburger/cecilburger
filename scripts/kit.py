"""Shared by cards.py and graph.py: colours, JetBrains Mono (SIL Open Font License) and the code burger mark."""
import base64, re, subprocess, urllib.parse
BG, BAR, LINE, FG, DIM = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
BUN, LEAF, CHEDDAR, BEEF, TOMATO, BLUE = "#ffa657", "#7ee787", "#f2cc60", "#c9785a", "#ff7b72", "#79c0ff"

def _font(spec, chars):
    get = lambda x: subprocess.run(["curl", "-sSfL", "-A", "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130.0 Safari/537.36", x], check=True, capture_output=True).stdout
    css = get(f"https://fonts.googleapis.com/css2?family={spec}&text=" + urllib.parse.quote("".join(sorted(set(chars))))).decode()
    return base64.b64encode(get(re.search(r"url\((\S+?)\)", css)[1])).decode()
def fonts(body):
    "embeds only the characters the picture uses; class d is the wide display face (Archivo, also OFL)"
    plain = lambda found: "".join(found).replace("&gt;", ">").replace("&amp;", "&") + " "
    t, d = plain(re.findall(r">([^<]+)<", body)), plain(re.findall(r'class="d"[^>]*>([^<]+)<', body))
    face = lambda n, w, spec, c: f'@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{_font(spec, c)}) format("woff2")}}'
    return "".join(face("M", w, f"JetBrains+Mono:wght@{w}", t) for w in (400, 700)) + (face("D", 800, "Archivo:wdth,wght@125,800", d) if d.strip() else "") + \
        f'text{{font-family:M,ui-monospace,Menlo,Consolas,monospace;font-size:19px;fill:{FG};white-space:pre}}.b{{font-weight:700}}.d{{font-family:D,"Arial Black",Arial,sans-serif;font-weight:800}}'
def svg(w, h, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><style>{fonts(body)}{css}'
            f'@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="1.500"/>{body}</svg>')
def window(w, title):
    return (f'<path d="M1 40V13A12 12 0 0 1 13 1H{w-13}A12 12 0 0 1 {w-1} 13V40Z" fill="{BAR}" stroke="{LINE}" stroke-width="1.500"/>'
            + "".join(f'<circle cx="{22+i*20}" cy="20.500" r="5.500" fill="{LINE}"/>' for i in range(3)) + f'<text x="{w/2}" y="26" text-anchor="middle" style="font-size:15px;fill:{DIM}">{title}</text>')
# the mark, in a 100 x 84 box: a burger whose fillings are lines of code
_bar = lambda x, y, w, h, c: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c}"/>'
MARK_TOP = f'<path d="M6 36C6 12 25 0 50 0S94 12 94 36Q94 39 91 39H9Q6 39 6 36Z" fill="{BUN}"/><path d="M33 13L44 21.500L33 30M50 30H66" fill="none" stroke="{BG}" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"/>'
MARK_LOW = _bar(2, 43, 62, 6, LEAF) + _bar(68, 43, 30, 6, LEAF) + _bar(6, 53, 24, 6, CHEDDAR) + _bar(34, 53, 60, 6, TOMATO) + f'<path d="M6 66Q6 63 9 63H91Q94 63 94 66V70Q94 84 80 84H20Q6 84 6 70Z" fill="{BUN}"/>'
