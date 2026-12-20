"""Draws the two link buttons at the bottom of the README."""
import os
from kit import *
def button(name, w, label, icon, fill, ink, edge):
    body = (f'<rect x="2" y="6" width="{w-4}" height="48" rx="16" fill="{edge}"/><rect x="2" y="2" width="{w-4}" height="46" rx="16" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
            f'<g transform="translate(20 14)" fill="none" stroke="{ink}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
            f'<text class="b" x="54" y="31.500" style="font-size:18px;fill:{ink}">{label}</text>')
    out = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="56" viewBox="0 0 {w} 56" role="img" aria-label="{label}"><style>{fonts(body)}</style>{body}</svg>'
    open(os.path.join(os.path.dirname(__file__), "..", "assets", f"button-{name}.svg"), "w").write(out)
GLOBE = '<circle cx="11" cy="11" r="10"/><ellipse cx="11" cy="11" rx="4.500" ry="10"/><path d="M1 11H21"/>'
IN = '<rect x="1" y="1" width="20" height="20" rx="5"/><path d="M6.500 10V16M6.500 6.200V6.300M11 16V10M11 13C11 9 16 9 16 13V16"/>'
button("site", 272, "sparkinnovation.id", GLOBE, BUN, BG, "#b96a22")
button("linkedin", 162, "LinkedIn", IN, BAR, FG, "#484f58")
