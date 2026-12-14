"""Generate the cover and linked project panels."""
from svgkit import IRIS, MINT, MUTED, ROSE, SKY, pane, text, write


def cover():
    # Case file and due date from Pension Desk.
    body = """<defs>
    <linearGradient id="file" x2="1" y2="1">
      <stop stop-color="#00e6c9"/><stop offset=".5" stop-color="#087ddf"/><stop offset="1" stop-color="#634edf"/>
    </linearGradient>
    <filter id="shadow" x="-50%" y="-50%" width="200%" height="220%">
      <feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#003785" flood-opacity=".32"/>
    </filter></defs>
    <g transform="rotate(-12 477 147)" filter="url(#shadow)">
      <path d="M384 214V78Q384 58 404 58H450L471 81H549Q569 81 569 101V214Z" fill="url(#file)" stroke="url(#rim)" stroke-width="3"/>
      <rect x="403" y="92" width="150" height="113" rx="12" fill="#d1fbff" fill-opacity=".66" stroke="white"/>
      <path d="M424 111H490M424 126H529M424 141H498" stroke="#0861a6" stroke-width="6" stroke-opacity=".62" stroke-linecap="round"/>
      <path d="M383 134H572Q587 134 584 149L572 220Q570 235 555 235H401Q386 235 384 220L370 149Q367 134 383 134Z" fill="#44d9f4" fill-opacity=".55" stroke="url(#rim)" stroke-width="3"/>
      <path d="M374 140H577L379 177Z" fill="white" opacity=".28"/>
    </g>
    <g transform="rotate(9 533 203)" filter="url(#shadow)">
      <rect x="469" y="141" width="127" height="119" rx="24" fill="url(#file)" fill-opacity=".69"/>
    """
    body += pane(469, 141, 127, 119, 24)
    body += """<path d="M471 176H594M500 133V154M565 133V154" stroke="white" stroke-width="5" stroke-linecap="round"/>
    <path d="M507 213L525 230L558 194" fill="none" stroke="white" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
    </g>"""
    body += pane(26, 26, 157, 34)
    body += text(105, 49, "COLOMBIA", 15, MINT, 650, "middle", 2.4)
    body += text(23, 133, "Javier", 83, weight=450, tracking=-4)
    body += text(23, 208, "Valencia", 84, weight=700, tracking=-4)
    body += text(30, 255, "Administración ambiental", 23, MUTED)
    body += text(30, 284, "y análisis de datos", 23, MUTED)
    write("hero.svg", 640, 316, "Javier Valencia · Colombia", body)


PROJECTS = [
    ("indemnizaciones", "AppIndemnizaciones", MINT, "M4 21V12M12 21V6M20 21V2",
     "Calcula la indemnización sustitutiva", "de vejez con el IPC y certificados CETIL.", ["Python", "Dash", "pandas"]),
    ("pension", "Pension Desk", SKY, "M2 6Q2 4 4 4H9L12 7H22V20H2ZM3 10H21",
     "Organiza casos pensionales por prioridad", "y calcula plazos en días hábiles.", ["TypeScript", "React", "Vite"]),
    ("snapvault", "SnapVault", IRIS, "M12 2V16M6 10L12 16L18 10M3 16V21H21V16",
     "Descarga videos de redes sociales", "desde el escritorio de Windows 11.", ["Rust", "Tauri", "Svelte"]),
    ("calendar", "mono·calendar", ROSE, "M3 5H21V21H3ZM3 10H21M8 2V7M16 2V7M8 15H11",
     "Muestra tu agenda de Google Calendar", "y envía recordatorios en Windows.", ["Rust", "Tauri", "React"]),
]


def project(slug, title, color, icon, first, second, tags):
    body = pane(19, 19, 44, 44, 14)
    body += (f'<g fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
             f'<path transform="translate(29 29)" d="{icon}"/><path d="M327 49L341 35M327 35H341V49"/></g>')
    body += text(75, 49, title, 21, weight=650, tracking=-0.8)
    body += text(20, 92, first, 16, MUTED) + text(20, 115, second, 16, MUTED)
    x = 19
    for tag in tags:
        width = 24 + len(tag)*9
        body += pane(x, 139, width, 30, 15) + text(x+width/2, 159, tag, 14, color, 600, "middle", 0.25)
        x += width + 8
    write(f"card-{slug}.svg", 366, 190, f"{title} · {first} {second}", body, color)


if __name__ == "__main__":
    cover()
    for item in PROJECTS:
        project(*item)
    for slug, label, accent in [("web", "Sitio personal", MINT), ("x", "@Javiervamo", SKY)]:
        body = text(17, 31, label, 16, weight=700)
        body += f'<path d="M142 29L153 18M142 18H153V29" fill="none" stroke="{accent}" stroke-width="2"/>'
        write(f"btn-{slug}.svg", 172, 50, label, body, accent)
