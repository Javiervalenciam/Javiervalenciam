"""SVG primitives shared by the profile and the scheduled GitHub charts."""
from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MINT, SKY, IRIS, ROSE = "#87ffdf", "#83d6ff", "#c7baff", "#ffbfb7"
WHITE, MUTED = "#f8fcff", "#c9dcf4"


def text(x, y, value, size, color=WHITE, weight=400, anchor="start", tracking=0):
    face = "Space Grotesk" if weight >= 600 else "Manrope"
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{face}, Arial, sans-serif" letter-spacing="{tracking}" font-weight="{weight}" '
            f'font-size="{size}" text-anchor="{anchor}">{escape(str(value))}</text>')


def pane(x, y, w, h, r=16):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#glass)" stroke="url(#rim)" stroke-width="1.6"/>'
            f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="{r-2}" fill="none" stroke="url(#edge)"/>')


def write(name, w, h, title, body, accent=MINT):
    inks = {WHITE: "#0c203c", MUTED: "#203855", MINT: "#00574e", SKY: "#004b80", IRIS: "#482392", ROSE: "#82243b", "#fff1ab": "#724400"}
    light = "".join(f'[fill="{c}"]{{fill:{ink}}}[stroke="{c}"]{{stroke:{ink}}}' for c, ink in inks.items())
    fonts = ""
    for family in ("Space Grotesk", "Manrope"):
        if family in body:
            path = ROOT / "fonts" / (family.lower().replace(" ", "-") + ".woff2")
            data = b64encode(path.read_bytes()).decode()
            fonts += f"@font-face{{font-family:'{family}';font-weight:300 800;src:url(data:font/woff2;base64,{data}) format('woff2')}}"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<title>{escape(title)}</title>
<style>
{fonts}
.base {{fill:#071325;fill-opacity:.74}}
@media (prefers-color-scheme:light) {{
.base {{fill:#edf7ff;fill-opacity:.79}}
{light}
[fill="#203253"],[fill="#405277"] {{fill:#c1d6e9}}
[fill="#477dc0"] {{fill:#76c7ce}}
[fill="#42a9d6"] {{fill:#36a2b0}}
[fill="#44d3c7"] {{fill:#077e82}}
}}
</style>
<defs>
 <radialGradient id="light">
  <stop stop-color="{accent}" stop-opacity=".6"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/>
 </radialGradient>
 <linearGradient id="glass" x2=".38" y2="1">
  <stop stop-color="white" stop-opacity=".4"/><stop offset=".09" stop-color="{accent}" stop-opacity=".12"/>
  <stop offset=".42" stop-color="#b6dcff" stop-opacity=".06"/><stop offset=".8" stop-color="#77a9ef" stop-opacity=".13"/>
  <stop offset="1" stop-color="white" stop-opacity=".18"/>
 </linearGradient>
 <linearGradient id="rim" x2=".64" y2="1">
  <stop stop-color="white"/><stop offset=".14" stop-color="{accent}"/>
  <stop offset=".39" stop-color="#49789d" stop-opacity=".26"/>
  <stop offset=".61" stop-color="white" stop-opacity=".93"/>
  <stop offset=".74" stop-color="#668cb8" stop-opacity=".36"/><stop offset="1" stop-color="{accent}"/>
 </linearGradient>
 <linearGradient id="edge" x2=".12" y2="1">
  <stop stop-color="white"/><stop offset=".28" stop-color="#699ac4" stop-opacity=".2"/>
  <stop offset=".87" stop-color="#4b7cac" stop-opacity=".25"/><stop offset="1" stop-color="white" stop-opacity=".9"/>
 </linearGradient>
 <clipPath id="frame"><rect width="{w}" height="{h}" rx="23"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect class="base" width="100%" height="100%"/>
<ellipse cx="96%" cy="12%" rx="35%" ry="75%" fill="url(#light)"/>
<ellipse cx="8%" cy="109%" rx="50%" ry="48%" fill="url(#light)" opacity=".55"/>
<path d="M0 0H{w}Q{w*.68} {h*.04} 0 {h*.55}Z" fill="white" opacity=".07"/>
{pane(1, 1, w-2, h-2, 22)}
{body}
</g></svg>
"""
    (ROOT / "assets" / name).write_text(svg, encoding="utf-8", newline="\n")
