"""Shared by cards.py and graph.py: the Fredoka font (SIL Open Font License) and the kawaii face."""
import base64, re, subprocess, urllib.parse
INK, PINK = "#3A1B0C", "#FF8F9A"

def font(chars):
    u = "https://fonts.googleapis.com/css2?family=Fredoka:wght@600&text=" + urllib.parse.quote("".join(sorted(set(chars))))
    get = lambda x: subprocess.run(["curl", "-sSfL", "-A", "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130.0 Safari/537.36", x], check=True, capture_output=True).stdout
    return base64.b64encode(get(re.search(r"url\((\S+?)\)", get(u).decode())[1])).decode()

def face(x, y, s=1, ink=INK):
    e = lambda cx: f'<g class="eye"><circle cx="{cx}" cy="0" r="6.5" fill="{ink}"/><circle cx="{cx+2}" cy="-2.5" r="{2.4 if ink == INK else 3.6}" fill="{"#fff" if ink == INK else INK}"/></g>'
    return (f'<g transform="translate({x} {y}) scale({s})">{e(-19)}{e(19)}<path d="M-7 3Q-3.500 9 0 3Q3.500 9 7 3" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<ellipse cx="-31" cy="9" rx="7" ry="4.500" fill="{PINK}"/><ellipse cx="31" cy="9" rx="7" ry="4.500" fill="{PINK}"/></g>')
