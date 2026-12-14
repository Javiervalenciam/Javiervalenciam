"""Refresh public repository totals, GitHub activity and Demolab streaks."""
import collections
import datetime as dt
import json
import os
import urllib.request
import xml.etree.ElementTree as ET

from svgkit import IRIS, MINT, MUTED, ROOT, ROSE, SKY, pane, text, write

USER = "Javiervalenciam"
CACHE = ROOT / "data" / "github-stats.json"
STREAK = f"https://streak-stats.demolab.com?user={USER}&locale=es"


def api(url, token, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def streaks():
    with urllib.request.urlopen(urllib.request.Request(STREAK, headers={"User-Agent": "Javiervalenciam-Profile/1.0"}), timeout=30) as response:
        root = ET.parse(response)
    fields = [node.text.strip() for node in root.iter("{http://www.w3.org/2000/svg}text")]
    if len(fields) != 9 or fields[3] != "Racha Actual" or fields[7] != "Racha Más Larga":
        raise ValueError("Demolab no devolvió el gráfico de rachas esperado")
    return {"total": int(fields[0].replace(",", "").replace(".", "")),
            "current": int(fields[5]), "longest": int(fields[6])}


def fetch(token):
    repos, page = [], 1
    while True:
        batch = api(f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}", token)
        repos.extend(r for r in batch if r["visibility"] == "public")
        if len(batch) < 100:
            break
        page += 1
    langs = collections.Counter()
    for r in repos:
        if not r["fork"]:
            langs.update(api(r["languages_url"], token))
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
        }
      }
    }"""
    result = api("https://api.github.com/graphql", token, {"query": query, "variables": {"login": USER}})
    if result.get("errors"):
        raise ValueError(result["errors"])
    cal = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [[d["date"], d["contributionCount"]] for w in cal["weeks"] for d in w["contributionDays"]]
    if not langs or len(days) < 365 or sum(c for _, c in days) != cal["totalContributions"]:
        raise ValueError("Datos incompletos de GitHub")
    return {
        "repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "homepages": sum(bool(r["homepage"]) and not r["fork"] for r in repos),
        "contributions": cal["totalContributions"],
        "languages": [[k, round(100 * v / langs.total(), 1)] for k, v in langs.most_common()],
        "streak": streaks(),
        "days": days,
    }


def stats(d):
    days = d["days"]
    active = sorted(c for _, c in days if c)
    cuts = [active[int(len(active)*f)] for f in (.25, .5, .75)] if active else []
    colors = ["#203253", "#477dc0", "#42a9d6", "#44d3c7", MINT]
    body = text(24, 43, f'{d["contributions"]} contribuciones', 27, weight=700)
    body += text(616, 43, f"{len(active)} días activos", 22, MINT, anchor="end")
    start = dt.date.fromisoformat(days[0][0])
    for i, (_, count) in enumerate(days):
        week, day = divmod(i + (start.weekday()+1)%7, 7)
        level = 1 + sum(count > k for k in cuts) if count else 0
        body += f'<rect x="{24+week*11}" y="{68+day*11}" width="9" height="9" rx="2" fill="{colors[level]}"/>'
    body += text(24, 179, f'{days[0][0]}  —  {days[-1][0]}', 19, MUTED)
    body += text(439, 179, "Menos", 18, MUTED)
    for i, color in enumerate(colors):
        body += f'<rect x="{500+14*i}" y="168" width="11" height="11" rx="3" fill="{color}"/>'
    body += text(578, 179, "Más", 18, MUTED)
    write("github-stats.svg", 640, 203, "Calendario de contribuciones de GitHub", body)

    body = text(20, 36, "Repositorios públicos", 20, weight=700)
    for i, (key, label) in enumerate([("repos", "Repositorios"), ("stars", "Estrellas"), ("homepages", "Con sitio web")]):
        x = 65 + 117*i
        body += text(x, 78, d[key], 28, MINT, 700, "middle") + text(x, 101, label, 15, MUTED, anchor="middle")
    body += pane(10, 121, 346, 111)
    body += text(22, 149, "Historial de contribuciones", 18, weight=700)
    for i, (key, label) in enumerate([("total", "Total"), ("current", "Racha actual"), ("longest", "Racha récord")]):
        x = 65 + 117*i
        body += text(x, 188, d["streak"][key], 26, SKY, 700, "middle") + text(x, 214, label, 15, MUTED, anchor="middle")
    write("metrics.svg", 366, 244, "Estadísticas y rachas en días", body, SKY)

    body = text(20, 36, f'Lenguajes · {len(d["languages"])} en total', 20, weight=700)
    rows = d["languages"][:5]
    if len(d["languages"]) > 5:
        rows.append(["Otros", max(0, 100-sum(p for _, p in rows))])
    for i, (name, pct) in enumerate(rows):
        y = 71 + 30*i
        color = [MINT, SKY, IRIS, ROSE, "#fff1ab", MUTED][i]
        body += text(20, y, name, 16) + text(346, y, f"{pct:.1f}%", 16, color, anchor="end")
        body += f'<rect x="144" y="{y-10}" width="137" height="8" rx="4" fill="#405277"/>'
        body += f'<rect x="144" y="{y-10}" width="{pct*1.37:.2f}" height="8" rx="4" fill="{color}"/>'
    write("languages.svg", 366, 244, "Distribución por bytes de código", body, IRIS)


if __name__ == "__main__":
    token = os.environ.get("GH_TOKEN")
    if token:
        data = fetch(token)
        CACHE.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    else:
        data = json.loads(CACHE.read_text(encoding="utf-8"))
    stats(data)
